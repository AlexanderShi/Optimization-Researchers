"""Export the committed MILP teams and their guests as sibling Codex skills.

Run: python scripts/export_milp_skills.py path/to/a-new-archive.zip
Add --developer-only for the developer team with its guest.
Only reads Git HEAD. Does not change any installed skill or configuration.
"""
import argparse
import io
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import tarfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check_links import CODE_SPAN_RE, prose_lines

ROOT = Path(__file__).resolve().parent.parent
TEAMS = ("product/milp-team", "product/milp-developer-team")
# Additional research notes permitted by the members' source instructions.
OPEN_NOTES = {
    "ambros-m-gleixner": {"04", "06"},
    "marco-e-lubbecke": {"02", "04"},
    "matteo-fischetti": {"04", "05", "06"},
    "tobias-achterberg": {"06", "07"},
    "edward-rothberg": {"00", "04", "05"},
    "gerald-gamrath": {"00", "04"},
}
# Coverage reports also use bare file names and member-relative paths.
# Leave URLs, same-page anchors and absolute paths alone.
LINK = re.compile(r"\[([^\]\n]+)\]\(((?![a-zA-Z][a-zA-Z0-9+.-]*:|#|/)[^()\s]+)\)")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def runtime_path(name, member):
    parts = PurePosixPath(name).parts
    if any(p in {"private", "txt", "talks"} for p in parts):
        return False
    if name in {"SKILL.md", "layout.json", "agents/openai.yaml"}:
        return True
    if name.startswith("scripts/"):
        return name.endswith(".py")
    if name.startswith("assets/"):
        return name.endswith((".csv", ".json")) or (member == "milp-solver-developer" and name == "assets/cycle.lp")
    if not name.startswith("references/") or not name.endswith((".md", ".json")):
        return False
    if name.startswith("references/research/"):
        if parts[2] == "cards":
            return member in {"michael-perregaard", "timo-berthold"}
        prefix = parts[2].split("-")[0]
        if prefix not in {"08", "09"}:
            return prefix in OPEN_NOTES.get(member, {f"{i:02d}" for i in range(8)})
    return True


def codex_metadata(text, slug):
    header, body = text.removeprefix("---\n").split("\n---\n", 1)
    fields = []
    lines = []
    for line in header.splitlines():
        if line.startswith(("type:", "researched:")):
            key, value = line.split(":", 1)
            fields.append("  " + key + ": " + json.dumps(value.strip()))
        else:
            lines.append(line)
    if "name: " + slug not in lines:
        raise ValueError(f"skill name mismatch for {slug}")
    if fields:
        lines.extend(["metadata:", *fields])
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def rebase(text, source, target, destinations):
    def rewrite(match):
        label, raw = match.groups()
        if not visible[match.start(2):match.end(2)].strip():
            return match.group(0)
        path, marker, anchor = raw.partition("#")
        key = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
        if key in destinations:
            new = posixpath.relpath(destinations[key], posixpath.dirname(target))
            return f"[{label}]({new}{marker}{anchor})"
        for file, place in destinations.items():     # a link to a folder that is in the bundle
            rest = file.removeprefix(key + "/")
            if rest != file and place.endswith("/" + rest):
                return f"[{label}]({posixpath.relpath(place[:-len(rest) - 1], posixpath.dirname(target))}/)"
        # Material outside this runtime bundle is identified as a repository reference.
        return f"{label} (in repository `{key}{marker}{anchor}`)"

    # Do not rewrite examples or the byte-for-byte source excerpts in a ledger.
    lines = []
    prose = prose_lines(text)
    for index, raw in enumerate(text.splitlines(keepends=True)):
        visible = CODE_SPAN_RE.sub(lambda m: " " * len(m[0]), prose[index])
        lines.append(LINK.sub(rewrite, raw) if visible else raw)
    return "".join(lines)


def bundle(developer_only=False):
    revision = git("rev-parse", "HEAD").decode().strip()
    selected = {"product/milp-developer-team/milp-solver-developer"}
    for team in TEAMS:
        if developer_only and team != "product/milp-developer-team":
            continue
        cfg = json.loads(git("show", revision + ":" + team + "/team.json"))
        selected.add(team + "/" + cfg["roundtable"])
        selected.update(team + "/" + m["slug"] for m in cfg["members"])
        selected.update("product/" + m["home"] + "/" + m["slug"] for m in cfg.get("guests", []))
    archive = git("archive", "--format=tar", revision, "--", *sorted(selected))
    destinations, contents = {}, {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as source:
        for item in source:
            if not item.isfile():
                continue
            product, team, slug, name = item.name.split("/", 3)
            if "/".join((product, team, slug)) not in selected or not runtime_path(name, slug):
                continue
            target = slug + "/" + name
            if target in contents or ".." in PurePosixPath(target).parts:
                raise ValueError(f"unexpected package path {target}")
            destinations[item.name] = target
            contents[target] = source.extractfile(item).read()
    for folder in selected:
        if folder + "/SKILL.md" not in destinations:
            raise ValueError(f"{folder} is missing SKILL.md")
    for original, target in destinations.items():
        if target.endswith(".md"):
            text = contents[target].decode("utf-8-sig").replace("\r\n", "\n")
            if target.endswith("/SKILL.md"):
                text = codex_metadata(text, target.split("/")[0])
            contents[target] = rebase(text, original, target, destinations).encode("utf-8")
    return revision, contents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--developer-only", action="store_true",
                        help="include the engineering skill, developer roundtable, members and guest")
    args = parser.parse_args()
    if args.archive.suffix.lower() != ".zip" or args.archive.exists():
        parser.error("choose a new .zip file")
    revision, files = bundle(args.developer_only)
    with ZipFile(args.archive, "x", compression=ZIP_DEFLATED) as package:
        package.comment = revision.encode("ascii")
        for name in sorted(files):
            # Stable metadata permits byte-for-byte comparison between two exports.
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, files[name], compress_type=ZIP_DEFLATED)
    count = sum(name.endswith("/SKILL.md") for name in files)
    print(f"Exported {count} skills ({len(files)} files) from {revision} to {args.archive}")


if __name__ == "__main__":
    main()
