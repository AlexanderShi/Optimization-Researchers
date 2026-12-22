#!/usr/bin/env python3
"""Find usable skills, export a flat bundle from the current checkout, or install complete copies on this machine."""

import argparse
from contextlib import contextmanager
from datetime import datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata
import uuid

from check_links import ATX_RE, prose_lines, slugify
from check_triggers import ROOT, description, norm, trigger_phrases
from export_milp_skills import TEAMS, codex_metadata, rebase, runtime_path


SEALED = {"holdout.md", "FIDELITY.md", "10-claim-audit.md", ".gitkeep"}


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


def fold(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold())
                   if not unicodedata.combining(c))


def search(skills, words):
    def pattern(word):
        # LP, NLP, MILP and MINLP are distinct fields. Chinese terms can occur
        # inside longer phrases without whitespace.
        escaped = re.escape(fold(word))
        if word.upper() in {"LP", "NLP", "MIP", "MILP", "MINLP", "DFO"}:
            escaped = rf"(?<![a-z]){escaped}(?![a-z])"
        return re.compile(escaped, re.I)

    terms = [pattern(word) for word in words]
    query = norm(" ".join(words))
    exact, topics = [], []
    for name, path in skills.items():
        desc = description(path.read_text(encoding="utf-8"))
        summary = re.split(r"Triggers:|触发词?：", desc, maxsplit=1)[0].strip()
        # Exclusions often name another skill. Do not match those as expertise.
        team = path.parent.parent.name
        if team == "nonlinear-team":
            team += " NLP"
        aliases = trigger_phrases(desc)
        if query == name or query in {norm(alias) for alias in aliases}:
            exact.append((name, summary))
        index = " ".join([name, team, summary, *aliases])
        variants = index.casefold().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue"}))
        searchable = fold(index + " " + variants)
        if all(term.search(searchable) for term in terms):
            topics.append((name, summary))
    return exact or topics


def read_section(path, query):
    """List sections or return the original text through the next same/higher heading."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    headings = []
    for i, line in enumerate(prose_lines(text)):
        match = ATX_RE.match(line)
        if match and match[2]:
            headings.append((i, len(match[1]), match[2]))
    if not query:
        return "\n".join(f"{i+1:4}  {'  ' * (depth-2)}{title}"
                         for i, depth, title in headings if depth in (2, 3))
    key = slugify(query.lstrip("#"))
    if not key:
        raise ValueError("Choose a heading or its Markdown anchor.")
    hits = [h for h in headings if slugify(h[2]) == key]
    if not hits:
        hits = [h for h in headings if slugify(h[2]).startswith(key + "-")]
    if len(hits) != 1:
        choices = ", ".join(f"L{i+1} {title}" for i, _, title in hits[:6])
        raise ValueError(f"{query!r} matches {len(hits)} sections. "
                         + (choices or "Omit the heading to see the outline."))
    start, level, _ = hits[0]
    stop = next((i for i, depth, _ in headings if i > start and depth <= level), len(lines))
    return "".join(lines[start:stop]).rstrip()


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
                slug, home = guest["slug"], guest["home"]
                if skills.get(slug) != root / "product" / home / slug / "SKILL.md":
                    raise ValueError(f"Missing guest {slug} from {home}")
                include(slug)
            for delegation in config.get("guest_teams", []):
                include(teams[delegation]["roundtable"])

    for name in skills if tuple(names) == ("all",) else names:
        include(name)
    return sorted(selected), sorted(pending)


def package_files(root, skills, selected, complete=False):
    """Plan the flat tree before rewriting any links. Read only tracked runtime files.

    A bundle to pass on follows the evidence policy. A complete one, for the machine of whoever works with this repository,
    keeps every card, note and transcript and leaves out only the test material that nobody using a skill may have at hand.
    """
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "product", "teams"], cwd=root
    ).decode("utf-8").split("\0")
    destinations = {}
    folders = {skills[name].parent.relative_to(root).as_posix() for name in selected}
    for source in files:
        if not source:
            continue
        if source.startswith("teams/"):
            if source.endswith("/SKILL.md") and source.rsplit("/", 1)[0] in folders:
                destinations[source] = source.removeprefix("teams/")
            continue
        parts = source.split("/", 3)
        if len(parts) != 4 or "/".join(parts[:3]) not in folders:
            continue
        _, team, name, rel = parts
        if complete:
            if parts[3].rsplit("/", 1)[-1] in SEALED or "private" in rel.split("/"):
                continue
        elif f"product/{team}" in TEAMS or not rel.startswith("references/"):
            # Same scripts, fixtures and open evidence policy as the MILP ZIP.
            if not runtime_path(rel, name):
                continue
        elif (not rel.endswith((".md", ".json")) or "private" in rel.split("/")
              or rel.endswith(("/holdout.md", "/FIDELITY.md", "/10-claim-audit.md"))):
            continue
        destinations[source] = f"{name}/{rel}"
    for name in selected:
        skill = skills[name]
        if skill.relative_to(root).as_posix() not in destinations:
            raise ValueError(f"Untracked skill: {skill}")
        layout = skill.parent / "layout.json"
        if layout.exists():
            for rel in ["layout.json", *(part["file"] for part in json.loads(layout.read_bytes())["parts"])]:
                if (skill.parent / rel).relative_to(root).as_posix() not in destinations:
                    raise ValueError(f"Missing tracked part for {name}: {rel}")
        report = skill.parent.parent / "DEEP-READING.md"
        if name.endswith("-roundtable") and report.relative_to(root).as_posix() in files:
            destinations[report.relative_to(root).as_posix()] = f"{name}/references/coverage.md"
    return destinations


def contents(root, src, dst, destinations):
    """A file as it stands in the flat tree, with its links pointing there."""
    source = root / src
    if source.resolve() != source:
        raise ValueError(f"Expected a regular checkout file: {source}")
    if src.startswith("teams/") or source.suffix != ".md":
        return source.read_bytes()
    text = source.read_text(encoding="utf-8-sig")
    if source.name == "SKILL.md":
        text = codex_metadata(text, source.parent.name)
    return rebase(text, src, dst, destinations).encode("utf-8")


@contextmanager
def staging(parent):
    """A new folder with the access rights of its parent. tempfile makes a private one, and on Windows a renamed folder keeps that."""
    folder = parent / f".skills-{uuid.uuid4().hex}"
    folder.mkdir()
    try:
        yield folder
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def export(root, skills, selected, out, beside=(), complete=False):
    """Write the selected skills to a new folder. Links to the skills named in beside, which are there already, stay links."""
    if out.exists() or out.is_symlink():
        raise ValueError(f"Choose a new output directory. Already exists: {out}")
    destinations = package_files(root, skills, {*selected, *beside}, complete)
    out.parent.mkdir(parents=True, exist_ok=True)
    with staging(out.parent) as tmp:
        bundle = tmp / "skills"
        for src, dst in destinations.items():
            if dst.split("/", 1)[0] in selected:
                target = bundle / dst
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(contents(root, src, dst, destinations))
        bundle.rename(out)


def tree(folder):
    """The files below a folder, without regard to line endings."""
    return {p.relative_to(folder).as_posix(): p.read_bytes().replace(b"\r\n", b"\n") for p in folder.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def installed(skills, home):
    return [name for name in skills if (home / name / "SKILL.md").is_file()]


def outdated(root, skills, home):
    """Installed skills that are not what installing them now would give."""
    there = installed(skills, home)
    destinations, behind = package_files(root, skills, there, complete=True), set()
    for src, dst in destinations.items():
        name, copy = dst.split("/", 1)[0], home / dst
        if name in behind:
            continue
        if not (root / src).is_file():      # deleted here, not committed yet
            behind.add(name)
            continue
        same = copy.is_file() and copy.read_bytes().replace(b"\r\n", b"\n")
        source = (root / src).read_bytes().replace(b"\r\n", b"\n")
        # Only a file with links, or a SKILL.md, is changed by installing: compare the others as they are.
        changes = b"](" in source or dst.endswith("/SKILL.md")
        if same != (contents(root, src, dst, destinations).replace(b"\r\n", b"\n") if changes else source):
            behind.add(name)
    # A file that has left the repository, or sealed material in an older copy.
    behind |= {name for name in there if {f"{name}/{rel}" for rel in tree(home / name)} - set(destinations.values())}
    return sorted(behind)


def install(root, skills, selected, home, replaced):
    """Put complete copies into a skills folder. An older copy is moved to `replaced`, on the same drive, and never deleted.
    Each folder changes by renaming alone: one that is in use stays as it was. Returns the names written, those already up to
    date, files that only an older copy had, and what could not be replaced."""
    home.mkdir(parents=True, exist_ok=True)
    written, current, only_old, failed = [], [], [], []
    with staging(home.parent) as tmp:
        fresh = tmp / "skills"
        export(root, skills, selected, fresh, installed(skills, home), complete=True)
        for name in selected:
            old, new = home / name, fresh / name
            if old.resolve() != home.resolve() / name:
                failed.append(f"{name}: a link to {old.resolve()}, install there")
                continue
            before = tree(old) if old.exists() else {}
            if before == tree(new):
                current.append(name)
                continue
            try:
                if before:
                    replaced.mkdir(parents=True, exist_ok=True)
                    old.rename(replaced / name)
                try:
                    new.rename(old)
                except BaseException:
                    if before:
                        (replaced / name).rename(old)
                    raise
            except OSError as error:
                failed.append(f"{name}: {error}")
                continue
            written.append(name)
            only_old += [f"{name}/{rel}" for rel in sorted(before.keys() - tree(old).keys())
                         if rel.rsplit("/", 1)[-1] not in SEALED and "private" not in rel.split("/")]
    return written, current, only_old, failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("words", nargs="*", help="Match all words in names, topics or triggers")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--read", nargs="+", metavar="NAME", help="Show a skill outline or read NAME HEADING")
    mode.add_argument("--pack", nargs="+", metavar="NAME", help="Preview one or more skill bundles, or all")
    mode.add_argument("--install", nargs="+", metavar="NAME", help="Install complete copies of one or more skills, or all, on this machine")
    parser.add_argument("--out", type=Path, help="Export the preview to a new directory")
    parser.add_argument("--to", type=Path, default=Path.home() / ".claude" / "skills", help="Skills folder for --install (default ~/.claude/skills)")
    args = parser.parse_args()
    if (args.out and not args.pack) or ((args.pack or args.read or args.install) and args.words):
        parser.error("Choose search words, --read NAME [HEADING], --pack NAME... [--out NEW_DIRECTORY], or --install NAME... [--to DIRECTORY]")
    try:
        skills = catalog(ROOT)
        if args.read:
            name, *heading = args.read
            if name not in skills:
                parser.error(f"No skill named {name}. Use the skill name shown by search.")
            print(read_section(skills[name], " ".join(heading)))
            return 0
        if args.install:
            selected, pending = resolve(ROOT, skills, args.install)
            replaced = args.to.absolute().parent / "skills-replaced" / datetime.now().strftime("%Y-%m-%d-%H%M%S")
            written, current, only_old, failed = install(ROOT, skills, selected, args.to.absolute(), replaced)
            print(f"{len(written)} installed in {args.to}, {len(current)} already up to date")
            if replaced.exists() and any(replaced.iterdir()):
                print(f"The copies they replace are in {replaced}")
            if only_old:
                print(f"{len(only_old)} files stood only in an older copy: {', '.join(only_old[:8])}{' …' if len(only_old) > 8 else ''}")
            dirty = subprocess.check_output(["git", "status", "--porcelain", "-uno", "--", "product", "teams/*/SKILL.md"], cwd=ROOT).splitlines()
            if dirty:
                print(f"Note: {len(dirty)} uncommitted changes in the checkout count as its text", file=sys.stderr)
            for line in failed:
                print(f"Not replaced: {line}", file=sys.stderr)
            return int(bool(failed))
        if not args.pack:
            results = list(search(skills, args.words))
            for name, summary in results:
                print(f"{name}  {skills[name].relative_to(ROOT).as_posix()}\n  {summary}")
            print("1 skill" if len(results) == 1 else f"{len(results)} skills")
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
