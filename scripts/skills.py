#!/usr/bin/env python3
"""Find usable skills or export a flat bundle from the current checkout."""

import argparse
import json
import posixpath
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from check_triggers import ROOT, description, trigger_phrases


def catalog(root):
    """The roster may include future members. Only actual entry points are usable."""
    skills = {}
    for pattern in ("teams/*/SKILL.md", "product/*/*/SKILL.md"):
        for path in sorted(root.glob(pattern)):
            name = path.parent.name
            text = path.read_text(encoding="utf-8")
            header = text.split("\n---", 1)[0]
            if not re.search(rf"^name: +{re.escape(name)} *$", header, re.M) or not description(text):
                raise ValueError(f"Invalid name or description in {path}")
            if name in skills:
                raise ValueError(f"Duplicate skill {name}: {skills[name]} and {path}")
            skills[name] = path
    return skills


def search(skills, words):
    def pattern(word):
        # LP, NLP, MILP and MINLP are distinct fields. Chinese terms can occur
        # inside longer phrases without whitespace.
        escaped = re.escape(word)
        if word.upper() in {"LP", "NLP", "MIP", "MILP", "MINLP", "DFO"}:
            escaped = rf"(?<![a-z]){escaped}(?![a-z])"
        return re.compile(escaped, re.I)

    terms = [pattern(word) for word in words]
    for name, path in skills.items():
        desc = description(path.read_text(encoding="utf-8"))
        summary = re.split(r"Triggers:|触发词?：", desc, maxsplit=1)[0].strip()
        # Exclusions often name another skill. Do not match those as expertise.
        team = path.parent.parent.name
        if team == "nonlinear-team":
            team += " NLP"
        index = " ".join([name, team, summary, *trigger_phrases(desc)])
        if all(term.search(index) for term in terms):
            yield name, summary


def resolve(root, skills, names):
    teams = {p.parent.name: json.loads(p.read_bytes()) for p in (root / "product").glob("*/team.json")}
    selected, pending = set(), set()

    def include(name):
        if name in selected:
            return
        if name not in skills:
            raise ValueError(f"No skill named {name}. Run skills.py to list available names.")
        selected.add(name)
        path = skills[name]
        team = path.parent.parent.name
        if team not in teams:
            return
        config = teams[team]
        if name == config.get("lead"):
            include(config["roundtable"])
            for corpus in (root / "teams").glob("*/SKILL.md"):
                include(corpus.parent.name)
        elif name == config["roundtable"]:
            for member in config["members"]:
                slug = member["slug"]
                if not (path.parent.parent / slug / "SKILL.md").is_file():
                    pending.add(slug)
                else:
                    include(slug)
            for guest in config.get("guests", []):
                include(guest["slug"])
            for delegation in config.get("guest_teams", []):
                include(teams[delegation]["roundtable"])

    for name in skills if list(names) == ["all"] else names:
        include(name)
    return sorted(selected), sorted(pending)


def portable_header(text):
    # Keep team-kit fields in the source. Portable SKILL.md uses string metadata.
    header, body = text.split("\n---\n", 1)
    header = re.sub(r"^type: (.+)$", r"metadata:\n  type: \1", header, flags=re.M)
    header = re.sub(r'^researched: (.+)$', r'  researched: "\1"', header, flags=re.M)
    return header + "\n---\n" + body


def rebase(text, source, dest, selected, coverage):
    """Map repository links to the flat bundle, preserving anchors and labels."""
    def link(match):
        label, raw = match.groups()
        path, _, anchor = raw.partition("#")
        if not path or ":" in path:
            return match.group()
        full = posixpath.normpath(posixpath.join(source.parent.as_posix(), path))
        parts = full.split("/")
        if re.fullmatch(r"product/[a-z0-9-]+/DEEP-READING\.md", full):
            local = dest.parts[0] + "/references/" + parts[-2] + "-coverage.md"
            coverage[full] = local
        elif len(parts) >= 3 and parts[0] == "product" and parts[2] in selected:
            local = "/".join(parts[2:])
        elif len(parts) >= 2 and parts[0] == "teams" and parts[1] in selected:
            local = "/".join(parts[1:])
        else:
            # Optional handoffs and maintainer docs remain identifiable in the checkout.
            return f"{label} (repo: {full})"
        new = posixpath.relpath(local, dest.parent.as_posix())
        if path.endswith("/"):
            new += "/"
        return f"[{label}]({new}{'#' + anchor if anchor else ''})"

    return re.sub(r"\[([^\]\n]+)\]\(([^)\n ]+)\)", link, text)


def export(root, skills, selected, out):
    if out.exists() or out.is_symlink():
        raise ValueError(f"Choose a new output directory. Already exists: {out}")
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "product", "teams"], cwd=root
    ).decode("utf-8").split("\0")
    tracked = {root / f for f in files if f}
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        bundle = Path(tmp) / "skills"
        for name in selected:
            skill = skills[name]
            folder = skill.parent
            target = bundle / name
            target.mkdir(parents=True)
            if skill not in tracked:
                raise ValueError(f"Untracked skill: {skill}")
            if folder.parent == root / "teams":
                shutil.copyfile(skill, target / "SKILL.md")
                continue
            coverage = {}
            text = portable_header(skill.read_text(encoding="utf-8"))
            text = rebase(text, skill.relative_to(root), Path(name) / skill.name, selected, coverage)
            (target / "SKILL.md").write_text(text, encoding="utf-8")
            # One team's report can cite another team's coverage.
            copied = set()
            while coverage:
                src, dst = coverage.popitem()
                if src in copied:
                    continue
                copied.add(src)
                if root / src not in tracked:
                    raise ValueError(f"Untracked coverage report: {src}")
                report = (root / src).read_text(encoding="utf-8")
                report = rebase(report, Path(src), Path(dst), selected, coverage)
                (bundle / dst).parent.mkdir(parents=True, exist_ok=True)
                (bundle / dst).write_text(report, encoding="utf-8")
            sources = {p for p in tracked if p.is_relative_to(folder / "references")}
            layout = folder / "layout.json"
            if layout.exists():
                sources.add(layout)
                # A fresh migration may be in the working tree before git add.
                for part in json.loads(layout.read_bytes())["parts"]:
                    path = part["file"]
                    if not re.fullmatch(r"references/[a-z0-9-]+\.md", path):
                        raise ValueError(f"Invalid layout part: {path}")
                    sources.add(folder / path)
            for source in sources:
                rel = source.relative_to(folder)
                if source.name in {"holdout.md", "FIDELITY.md"} or "private" in rel.parts:
                    continue
                if not source.resolve().is_relative_to(folder.resolve()):
                    raise ValueError(f"Source outside skill: {source}")
                dest = target / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                if source.name == ".gitkeep":
                    continue
                if "domains" in rel.parts and source.suffix == ".md":
                    text = rebase(source.read_text(encoding="utf-8"), source.relative_to(root),
                                  dest.relative_to(bundle), selected, {})
                    dest.write_text(text, encoding="utf-8")
                else:
                    shutil.copyfile(source, dest)
        bundle.rename(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("words", nargs="*", help="Match all words in names, topics or triggers")
    parser.add_argument("--pack", nargs="+", metavar="NAME", help="Preview one or more skill bundles, or all")
    parser.add_argument("--out", type=Path, help="Export the preview to a new directory")
    args = parser.parse_args()
    if (args.out and not args.pack) or (args.pack and args.words):
        parser.error("Use search words alone, or --pack NAME... [--out NEW_DIRECTORY]")
    try:
        skills = catalog(ROOT)
        if not args.pack:
            results = list(search(skills, args.words))
            for name, summary in results:
                print(f"{name}  {skills[name].relative_to(ROOT).as_posix()}\n  {summary}")
            print(f"{len(results)} skills")
            return int(not results)
        selected, pending = resolve(ROOT, skills, args.pack)
        print(f"{len(selected)} skills: {', '.join(selected)}")
        if pending:
            print(f"No SKILL.md, omitted: {', '.join(pending)}", file=sys.stderr)
        if args.out:
            export(ROOT, skills, selected, args.out.absolute())
            print(f"Exported to {args.out}")
        return 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())
