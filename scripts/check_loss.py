#!/usr/bin/env python3
"""List what an edit removed from a skill, and fail unless every removal carries a reason.

A skill grows round after round. When a file is near its limit an editor is tempted to shorten what is already there,
and the other gates let that pass: they check quotations, card ids and page numbers, not ordinary sentences. This one
compares the whole folder before and after the edit, so text that moved to another file of the same skill is not a loss
and text that vanished is always listed.

    python3 scripts/check_loss.py product/<team>/<member>                      # against git HEAD
    python3 scripts/check_loss.py product/<team>/<member> --base main          # against any commit
    python3 scripts/check_loss.py product/<team>/<member> --before <folder>    # against a saved copy of the folder
    python3 scripts/check_loss.py product/<team>                               # the team's own pages and every skill in it
    python3 scripts/check_loss.py <path> --stub changes.json                   # write the declarations to fill in
    python3 scripts/check_loss.py <path> --declared changes.json               # check them

Text is compared sentence by sentence (headings, list items, table rows and code lines count as one unit each).
Formatting, link targets, list numbers and line wrapping are ignored. Each unit that changed is sorted into one of:

    removed    nothing like it was added                                                          declare
    weakened   a rewritten sentence lost a number, a source key, a quotation, a code name or a
               qualifier (not, only, unless, at least, inferred, 不, 仅, 除非 …)                    declare
    demoted    it left the files a reader is routed to and survives only under references/research/  declare
    renumbered same sentence, other numbers                                                       declare
    reworded   rewritten, nothing of the above lost                                               counted
    deduped    one copy fewer, another remains in the files a reader is routed to                 counted

A declaration is one object in a JSON list: {"id": "<from the report>", "reason": …, "evidence": …}. One reason that
covers several units, such as a refreshed coverage table, can be given once with "ids": [...]. Reasons:
    wrong        the source contradicts it                          evidence: card and page, or file:line
    superseded   newer evidence or a newer count replaces it        evidence: card and page, file:line, or the command
    duplicate    the skill says it elsewhere                        evidence: file whose text still says it (verified)
    moved        it now lives outside this folder                   evidence: file that holds it now (verified)
    sealed       it gave away sealed test material                  evidence: what was sealed, without quoting it
    user         the user asked for the removal                     evidence: the user's words
Length is not a reason. Make room instead: skill_layout.py ensure --member <member>.

Left out: holdout.md, FIDELITY.md, private/, downloaded texts, the generated card index (07) and generated blocks.
Exit codes: 0 nothing undeclared, 1 undeclared or invalid, 2 the comparison could not be made.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from hashlib import sha1
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import unicodedata

REPO = Path(__file__).resolve().parent.parent
REASONS = ("wrong", "superseded", "duplicate", "moved", "sealed", "user")
DECLARE = ("removed", "weakened", "demoted", "renumbered")
CONTAINED = 0.6      # share of a sentence's words that must survive for it to count as rewritten
SAME = 0.85          # share of its words other than numbers that must survive for it to count as renumbered

SKIP_NAMES = {"holdout.md", "fidelity.md", "07-paper-cards.md", "index.md"}
SKIP_PARTS = {"private", "txt", "talks", "__pycache__", ".claude", ".agents"}
GENERATED = re.compile(r"^<!-- (answer-standard|reading-note):begin\b.*?^<!-- \1:end -->[ \t]*$", re.M | re.S)
FRONT = re.compile(r"\A\ufeff?---[ \t]*\n(.*?)\n(?:---|\.\.\.)[ \t]*(?:\n|\Z)", re.S)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+")
RULE = re.compile(r"^\s*(?:[-*_]\s*){3,}$|^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
LINK = re.compile(r"!?\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)")
LINK_DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*\S+.*$")
ANCHOR = re.compile(r"</?a\b[^>]*>", re.I)
# A period ends a sentence when a space and a capital, digit, quote, bracket or CJK character follow, except after the
# abbreviations that precede page numbers and names in these files.
STOP = re.compile(
    r"(?<=[。！？；])|(?<=[.!?;])(?<!\bpp\.)(?<!\bp\.)(?<!\be\.g\.)(?<!\bi\.e\.)(?<!\bcf\.)(?<!\bvs\.)(?<!\bal\.)"
    r"(?<!\bch\.)(?<!\bsec\.)(?<!\bFig\.)(?<!\bfig\.)(?<!\bNo\.)(?<!\bno\.)(?<!\bvol\.)(?<!\bEq\.)(?<!\bSt\.)(?<!\bDr\.)"
    r"(?<!\b[A-Z]\.)\**\s+(?=[\"“「(\[*`A-Z0-9\u3400-\u9fff])")
WORD = re.compile(r"[a-z][a-z0-9'’_-]*|\d+(?:[.,:]\d+)*%?|[\u3400-\u9fff]", re.I)
NUMBER = re.compile(r"(?<![\w.])[-−]?\d+(?:[.,:]\d+)*(?:\s?%|×)?")
KEY = re.compile(r"(?<![A-Za-z0-9])[A-Z]{1,5}\d{2,4}(?![0-9])")
QUOTE = re.compile(r"“([^“”]{12,})”|「([^「」]{6,})」|\"([^\"]{12,})\"")
CODE = re.compile(r"`([^`\n]+)`")
QUALIFIER = re.compile(
    r"\b(?:not|no|never|none|only|unless|except|without|cannot|until|at least|at most|if and only if|unverified|inferred|"
    r"derived|provided that|n't)\b|n't\b|不|仅|只|除非|未|无|非|至少|至多|除外|尚|推断|推导", re.I)


@dataclass
class Unit:
    text: str                       # the unit as written, for the report
    where: str                      # file:line
    block: int                      # the paragraph, item, row or code block it came from
    key: str = ""
    words: Counter = field(default_factory=Counter)

    @property
    def routed(self) -> bool:
        """Research notes and the ledger are storage: a reader gets there only by following a pointer."""
        return not self.where.startswith(("references/research/", "references/sources/"))

    @property
    def id(self) -> str:
        return sha1(self.key.encode("utf-8")).hexdigest()[:10]


def plain(text: str) -> str:
    """The words a reader sees: no emphasis, link targets, anchors or repeated spaces."""
    text = unicodedata.normalize("NFC", text)
    previous = None
    while previous != text:
        previous, text = text, LINK.sub(r"\1", text)
    text = ANCHOR.sub("", text)
    text = re.sub(r"\*+|(?<!\w)_+|_+(?!\w)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def comparison_key(text: str) -> str:
    text = plain(text).replace("`", "").casefold()
    text = text.replace("’", "'").replace("‘", "'").replace("−", "-")
    return re.sub(r"^[\s|:.;,，。；：、·-]+|[\s|:.;,，。；：、·-]+$", "", text)


def blocks(text: str):
    """Yield (first line number, kind, text) for each paragraph, list item, table row, heading and code line."""
    text = text.replace("\r\n", "\n")
    front = FRONT.match(text)
    if front:
        yield 1, "front", front[1]
        text = "\n" * text[:front.end()].count("\n") + text[front.end():]
    text = GENERATED.sub(lambda m: "\n" * m[0].count("\n"), text)
    start, held, fence = 0, [], ""

    def flush():
        nonlocal held
        if held:
            yield start, "text", " ".join(held)
            held = []

    for number, line in enumerate(text.split("\n"), 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence):
                fence = ""
            elif line.strip():
                yield number, "code", line.strip()
            continue
        if marker:
            yield from flush()
            fence = marker[1]
        elif not line.strip() or RULE.match(line) or LINK_DEFINITION.match(line):
            yield from flush()
        elif HEADING.match(line):
            yield from flush()
            yield number, "heading", HEADING.sub("", line).rstrip("# ")
        elif line.lstrip().startswith("|"):
            yield from flush()
            yield number, "row", line.strip()
        else:
            if ITEM.match(line):
                yield from flush()
                line = ITEM.sub("", line)
            line = re.sub(r"^\s*(?:>\s?)+", "", line)
            if not held:
                start = number
            held.append(line.strip())
    yield from flush()


def front_units(text: str):
    """Trigger phrases are what makes a skill findable. The other front-matter lines are rewritten on every update."""
    for match in re.finditer(r"\"([^\"\n]+)\"|「([^」\n]+)」", text):
        yield f"trigger phrase: {match[1] or match[2]}"


def sentences(text: str):
    """Split at sentence ends, but not at the semicolons inside a bracketed citation list."""
    start = 0
    for stop in STOP.finditer(text):
        if text.count("[", 0, stop.start()) <= text.count("]", 0, stop.start()):
            yield text[start:stop.start()]
            start = stop.end()
    yield text[start:]


def units(files: dict[str, str]) -> tuple[list[Unit], dict[int, str]]:
    found, whole, block = [], {}, 0
    for name, text in files.items():
        for line, kind, content in blocks(text):
            block += 1
            whole[block] = content
            if kind == "front":
                pieces = front_units(content)
            elif kind == "text":
                pieces = sentences(content)
            else:
                pieces = [content]
            for piece in pieces:
                key = comparison_key(piece)
                if re.search(r"\w", key):
                    found.append(Unit(plain(piece), f"{name}:{line}", block, key, word_bag(key)))
    return found, whole


def word_bag(text: str) -> Counter:
    return Counter(match[0].casefold() for match in WORD.finditer(text))


def critical(text: str) -> dict[str, Counter]:
    """What a rewrite must not lose, by kind. Pages and values are both numbers here."""
    clean = plain(text)
    folded = clean.casefold().replace("−", "-")
    return {
        "number": Counter(re.sub(r"\s", "", n) for n in NUMBER.findall(folded)),
        "source key": Counter(KEY.findall(clean)),
        # A disclaimer in quotation marks carries coverage counts: a changed count is a changed number, not a lost quotation.
        "quotation": Counter(re.sub(r"\d+", "#", comparison_key(next(g for g in m.groups() if g))) for m in QUOTE.finditer(clean)),
        "code name": Counter(c.casefold() for c in CODE.findall(clean)),
        "qualifier": Counter("not" if q == "n't" else q for q in QUALIFIER.findall(folded)),
    }


def share(words: Counter, other: Counter) -> float:
    total = sum(words.values())
    return sum((words & other).values()) / total if total else 0.0


def without_numbers(words: Counter) -> Counter:
    return Counter({w: n for w, n in words.items() if not w[0].isdigit()})


def compare(before: dict[str, str], after: dict[str, str]) -> dict[str, list[dict]]:
    old, _ = units(before)
    new, new_blocks = units(after)
    old_keys, new_keys = Counter(u.key for u in old), Counter(u.key for u in new)
    old_routed, new_routed = ({u.key for u in side if u.routed} for side in (old, new))
    added = [u for u in new if u.key not in old_keys]
    index = defaultdict(set)
    bags = {}
    for unit in added:
        if unit.block not in bags:
            bags[unit.block] = word_bag(comparison_key(new_blocks[unit.block]))
        for word in unit.words:
            index[word].add(unit.block)
    # Words found in many added blocks say little about which block replaced a sentence.
    common = max(20, len(bags) // 4)
    result = {name: [] for name in (*DECLARE, "reworded", "deduped")}
    seen = set()
    for unit in sorted(old, key=lambda u: not u.routed):     # report the routed copy of a repeated sentence
        if unit.key in seen:
            continue
        seen.add(unit.key)
        copies = new_keys[unit.key]
        if copies >= old_keys[unit.key] and (unit.key in new_routed or unit.key not in old_routed):
            continue
        votes = Counter()
        for word, count in unit.words.items():
            if len(index[word]) <= common:
                for block in index[word]:
                    votes[block] += min(count, bags[block][word])
        near = [block for block, _ in votes.most_common(8)]
        best = max(near, key=lambda b: (share(unit.words, bags[b]), -abs(sum(bags[b].values()) - sum(unit.words.values()))),
                   default=None)
        entry = {"id": unit.id, "where": unit.where, "text": unit.text}
        if best is None or share(unit.words, bags[best]) < CONTAINED:
            words = without_numbers(unit.words)
            if best is None or not words or share(words, bags[best]) < SAME:
                if not copies:
                    result["removed"].append(entry)
                elif unit.key in old_routed and unit.key not in new_routed:
                    result["demoted"].append(entry | {"now": next(u.where for u in new if u.key == unit.key)})
                else:
                    result["deduped"].append(entry)
                continue
        # One of several copies may have been rewritten: judge that rewrite, the untouched copies do not excuse it.
        entry["now"] = plain(new_blocks[best])
        have, need = critical(new_blocks[best]), critical(unit.text)
        lost = {kind: sorted((need[kind] - have[kind]).elements()) for kind in need}
        lost = {kind: values for kind, values in lost.items() if values}
        numbers_only = set(lost) <= {"number"}
        if not lost:
            result["reworded"].append(entry)
        elif (numbers_only and share(without_numbers(unit.words), bags[best]) >= SAME
              and sum(have["number"].values()) >= sum(need["number"].values())):
            result["renumbered"].append(entry | {"lost": lost})
        else:
            result["weakened"].append(entry | {"lost": lost})
    return result


def wanted(relative: str) -> bool:
    path = PurePosixPath(relative)
    return (path.suffix.lower() == ".md" and path.name.lower() not in SKIP_NAMES
            and not SKIP_PARTS.intersection(part.lower() for part in path.parts[:-1]))


def git(*args: str) -> bytes:
    done = subprocess.run(["git", *args], cwd=REPO, capture_output=True)
    if done.returncode:
        raise ValueError(done.stderr.decode("utf-8", "replace").strip() or f"git {args[0]} failed")
    return done.stdout


def committed(prefix: str, base: str, recurse: bool) -> dict[str, str]:
    """Markdown files below a repository folder (or the one file) as they were in a commit."""
    listing = git("ls-tree", *(["-r"] if recurse else []), "-z", "--full-tree", base, "--",
                  prefix if prefix.endswith(".md") else f"{prefix}/").decode("utf-8")
    names = []
    for row in filter(None, listing.split("\0")):
        meta, name = row.split("\t", 1)
        relative = name.removeprefix(prefix).lstrip("/") or PurePosixPath(name).name
        if meta.split()[1] == "blob" and wanted(relative):
            names.append((name, relative, meta.split()[2]))
    if not names:
        return {}
    done = subprocess.run(["git", "cat-file", "--batch"], cwd=REPO, capture_output=True,
                          input="".join(f"{blob}\n" for _, _, blob in names).encode())
    data, files, at = done.stdout, {}, 0
    for _, relative, _ in names:
        line_end = data.index(b"\n", at)
        size = int(data[at:line_end].split()[2])
        files[relative] = data[line_end + 1:line_end + 1 + size].decode("utf-8", "replace")
        at = line_end + 1 + size + 1
    return files


def on_disk(folder: Path, recurse: bool) -> dict[str, str]:
    if folder.is_file():
        return {folder.name: folder.read_text(encoding="utf-8", errors="replace")}
    found = folder.rglob("*.md") if recurse else folder.glob("*.md")
    return {name: path.read_text(encoding="utf-8", errors="replace") for path in sorted(found)
            if wanted(name := path.relative_to(folder).as_posix())}


def scopes(path: Path) -> list[tuple[Path, bool]]:
    """A skill folder or file is one scope. A team folder is its own pages plus one scope per skill."""
    if path.is_file() or (path / "SKILL.md").exists() or not (path / "team.json").exists():
        return [(path, True)]
    return [(path, False), *((skill.parent, True) for skill in sorted(path.glob("*/SKILL.md")))]


def label(path: Path) -> str:
    try:
        return path.resolve().relative_to(REPO).as_posix()
    except ValueError:
        return path.as_posix()


def says(path: Path, words: Counter) -> bool:
    """Whether some block of the file still carries most of a sentence's words."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return any(share(words, word_bag(comparison_key(content))) >= CONTAINED for _, _, content in blocks(text))


def declared_ids(entry) -> list[str]:
    if not isinstance(entry, dict):
        return []
    return [key for key in entry.get("ids", [entry.get("id")]) if isinstance(key, str) and key]


def check_declarations(entries: list, needed: dict[str, dict], folders: list[Path]) -> list[str]:
    problems, declared = [], {}
    for entry in entries:
        if not declared_ids(entry):
            problems.append(f"declaration without an id: {str(entry)[:80]}")
        for key in declared_ids(entry):
            if key in declared:
                problems.append(f"{key}: declared twice")
            declared[key] = entry
    for key, unit in needed.items():
        entry = declared.get(key)
        if entry is None:
            continue
        reason, evidence = str(entry.get("reason", "")).strip().lower(), str(entry.get("evidence", "")).strip()
        if reason not in REASONS:
            hint = " Make room with skill_layout.py ensure instead." if re.search(
                r"length|short|space|budget|word|concise|tidy|篇幅|字数|精简|压缩", reason) else ""
            problems.append(f"{key}: {reason or 'no reason given'!r} is not one of {', '.join(REASONS)}.{hint}")
            continue
        if not evidence:
            problems.append(f"{key}: {reason} needs evidence")
            continue
        if reason == "duplicate" and evidence.startswith(("references/research/", "references/sources/")):
            problems.append(f"{key}: a copy under {evidence.split('/')[1]}/ is storage, not a duplicate a reader meets")
            continue
        if reason in ("duplicate", "moved"):
            name = evidence.split("#")[0].split(":")[0].strip("` ")
            target = next((p for p in (*(f / name for f in folders), REPO / name) if p.is_file()), None)
            if target is None:
                problems.append(f"{key}: no file {name!r} to confirm that the text is {reason}")
            elif not says(target, word_bag(comparison_key(unit["text"]))):
                problems.append(f"{key}: {name} does not say this")
    problems += [f"{key}: not a removal in this comparison (stale id?)" for key in declared.keys() - needed.keys()]
    return problems


def clip(text: str, limit: int = 170) -> str:
    return text if len(text) <= limit else text[:limit].rstrip() + " …"


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", type=Path, help="Skill folder, team folder or one Markdown file")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--base", default="HEAD", help="Commit to compare with (default HEAD)")
    source.add_argument("--before", type=Path, help="Saved copy of the folder to compare with (one path only)")
    parser.add_argument("--declared", type=Path, help="JSON list of declared removals")
    parser.add_argument("--stub", type=Path, help="Write a JSON list to fill in, one entry per undeclared removal")
    parser.add_argument("--json", action="store_true", help="Print the full result as JSON")
    parser.add_argument("--report", action="store_true", help="List removals and exit 0 (for a full rewrite that a reviewer reads)")
    parser.add_argument("--show", type=int, default=40, help="Removals to print per scope (default 40)")
    args = parser.parse_args()
    if args.before and len(args.paths) > 1:
        parser.error("--before takes one path")
    try:
        entries = json.loads(args.declared.read_text(encoding="utf-8-sig")) if args.declared else []
        if not isinstance(entries, list):
            raise ValueError("--declared must hold a JSON list")
        result, needed, folders = {}, {}, []
        for given in args.paths:
            if not given.exists():
                raise ValueError(f"No such path: {given}")
            for path, recurse in scopes(given.resolve()):
                if args.before:
                    before = on_disk(args.before.resolve(), recurse)
                else:
                    before = committed(label(path), args.base, recurse)
                if not before:
                    print(f"{label(path)}: new, nothing to compare", file=sys.stderr if args.json else sys.stdout)
                    continue
                result[label(path)] = found = compare(before, on_disk(path, recurse))
                folders.append(path if path.is_dir() else path.parent)
                needed |= {unit["id"]: unit for kind in DECLARE for unit in found[kind]}
        problems = check_declarations(entries, needed, folders)
    except (OSError, ValueError) as error:
        print(f"check_loss: {error}", file=sys.stderr)
        return 2
    declared = {key for entry in entries for key in declared_ids(entry)}
    undeclared = [unit for key, unit in needed.items() if key not in declared]
    if args.stub:
        stub = [{"id": u["id"], "text": clip(u["text"]), "where": u["where"], **({"lost": u["lost"]} if "lost" in u else {}),
                 "reason": "", "evidence": ""} for u in undeclared]
        args.stub.write_text(json.dumps(stub, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps({"undeclared": len(undeclared), "problems": problems, "scopes": result}, ensure_ascii=False, indent=1))
    else:
        for name, found in result.items():
            print(f"{name}: " + ", ".join(f"{len(found[kind])} {kind}" for kind in found))
            shown = [(kind, unit) for kind in DECLARE for unit in found[kind]]
            for kind, unit in shown[:args.show]:
                mark = "~" if unit["id"] in declared else "✗"
                print(f"  {mark} {unit['id']} {kind} {unit['where']}  {clip(unit['text'])}")
                if "lost" in unit:
                    print("      lost " + "; ".join(f"{k}: {', '.join(v[:6])}" for k, v in unit["lost"].items()))
                elif kind == "demoted":
                    print(f"      now only in {unit['now']}")
            if len(shown) > args.show:
                print(f"  … {len(shown) - args.show} more (--show, --json or --stub)")
        for problem in problems:
            print(f"  ✗ {problem}")
        state = "✅" if not undeclared and not problems else "❌"
        print(f"{state} {len(undeclared)} undeclared, {len(needed) - len(undeclared)} declared, {len(problems)} invalid")
    return 0 if args.report else int(bool(undeclared or problems))


if __name__ == "__main__":
    sys.exit(main())
