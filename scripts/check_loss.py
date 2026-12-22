#!/usr/bin/env python3
"""List what an edit took out of a skill, and fail unless every loss carries a reason.

A skill grows round after round. When a file is near its limit an editor is tempted to shorten what is already there,
and the other gates let that pass: they check quotations, card ids and page numbers, not ordinary sentences. This one
compares the whole folder before and after the edit. Each old sentence is looked up in the new wording, so text that
moved to another file, was split into a list or joined to its neighbour is not a loss, and a sentence cut short is one.

    python3 scripts/check_loss.py product/<team>/<member>                      # against git HEAD
    python3 scripts/check_loss.py product/<team>/<member> --base main          # against the point where the branch left main
    python3 scripts/check_loss.py product/<team>/<member> --before <folder>    # against a saved copy of the folder
    python3 scripts/check_loss.py product/<team>                               # the team's own pages and every skill in it
    python3 scripts/check_loss.py <path> --stub changes.json                   # write or update the declarations to fill in
    python3 scripts/check_loss.py <path> --declared changes.json               # check them

Headings, table rows and code lines are compared whole, other text sentence by sentence. A sentence that is no longer there
as it was is sorted into one of:

    removed    most of its words are gone                                                        declare
    shortened  a rewrite dropped two or more of its words or a fifth of a short sentence, dropped
               one and put nothing in its place, or emptied a table cell                         declare
    weakened   a rewrite lost or moved a number, a source key, a name with digits, a comparison
               sign, a mark, a word of a quotation or of code, or a qualifier (not, only, unless, may, inferred,
               co-signed, 不, 仅, 除非 …), or put a "not" into the claim                           declare
    demoted    it survives only in research notes, or in a file no link from SKILL.md reaches    declare
    renumbered same sentence, other numbers                                                      declare
    reworded   one word replaced by another, nothing of the above                                listed by --report
    deduped    one copy fewer, the same sentence stands in another file a reader is routed to    listed by --report

A web address or linked file that no page a reader is routed to points to any more counts as removed.

A declaration is one object in a JSON list: {"id": "<from the report>", "reason": …, "evidence": …}. One reason that
covers several losses, such as a refreshed coverage table, can be given once with "ids": [...]. Reasons:
    kept         the new wording says it in other words             evidence: those words, copied. They must hold every number,
                                                                    key, sign and qualifier of the old sentence
    duplicate    the skill says it elsewhere                        evidence: the file, from the skill folder (verified)
    moved        it now lives outside this folder                   evidence: the file that holds it now (verified)
    wrong        the source contradicts it                          evidence: card and page, source key, or file:line
    superseded   newer evidence or a newer count replaces it        evidence: the same, or for a count the command
    sealed       it gave away sealed test material                  evidence: what was sealed, without quoting it
    user         the user asked for the removal                     evidence: the user's words
Length is not a reason. Make room instead: skill_layout.py ensure --member <member>.

The id stands for the sentence and for what it lost, so a reason given for a changed number does not cover a later
deletion. --stub keeps the entries of an existing file that still apply and drops the others.

It compares words, not meaning: "faster" replaced by "slower" is only listed by --report. It does not see the order of
steps, + and - exchanged in a formula, or files other than Markdown. Small losses can add up over many edits; a comparison
with an older commit (--base) shows the sum. Left out: front matter other than the trigger phrases, holdout.md, FIDELITY.md,
private/, downloaded texts, a card index (07) that build_card_index.py wrote, and generated blocks.
Exit codes: 0 nothing undeclared, 1 undeclared or invalid, 2 the comparison could not be made (no earlier version found).
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cached_property
from hashlib import sha1
import heapq
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
from typing import NamedTuple
import unicodedata

REPO = Path(__file__).resolve().parent.parent
DECLARE = ("removed", "shortened", "weakened", "demoted", "renumbered")
REASONS = ("kept", "duplicate", "moved", "wrong", "superseded", "sealed", "user")
FOUND = 0.6             # share of a sentence that must stand together in the new text for that text to be its rewrite
DROPPED = 2             # words a rewrite may not lose, or a fifth of a short sentence; a Chinese character is half a word

SKIP_NAMES = {"holdout.md", "fidelity.md", "index.md"}
SKIP_PARTS = {"private", "txt", "talks", "__pycache__", ".claude", ".agents"}
STORAGE = re.compile(r"(?:^|/)references/(?:research|sources)/")
MADE_BY_SCRIPT = "> Generated by `scripts/build_card_index.py`"
GENERATED = re.compile(r"^<!-- answer-standard:begin\b.*?^<!-- answer-standard:end -->[ \t]*$", re.M | re.S)
FRONT = re.compile(r"\A\ufeff?---[ \t]*\n(.*?)\n(?:---|\.\.\.)[ \t]*(?:\n|\Z)", re.S)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
BLOCK_QUOTE = re.compile(r"^\s*(?:>\s?)+")
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+")
RULE = re.compile(r"^\s*(?:[-*_]\s*){3,}$|^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
LINK = re.compile(r"!?\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((<[^>]*>|(?:[^()\s]|\([^()\s]*\))*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)")
LINK_DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(\S+).*$", re.M)
ADDRESS = re.compile(r"https?://[^\s<>()\[\]\"'`|，。；）]+(?:\([^\s()]*\)[^\s<>()\[\]\"'`|，。；）]*)*")
ANCHOR = re.compile(r"</?a\b[^>]*>", re.I)
# A period ends a sentence when a space and a capital, digit, quote, bracket or CJK character follow, except after the
# abbreviations that precede page numbers and names in these files.
STOP = re.compile(
    r"(?<=[。！？；])|(?<=[.!?]\))(?=\s+\*\*[A-Z])\s+|(?<=[.!?;])(?<!\bpp\.)(?<!\bp\.)(?<!\be\.g\.)(?<!\bi\.e\.)(?<!\bcf\.)(?<!\bvs\.)(?<!\bal\.)"
    r"(?<!\bch\.)(?<!\bsec\.)(?<!\bFig\.)(?<!\bfig\.)(?<!\bNo\.)(?<!\bno\.)(?<!\bvol\.)(?<!\bEq\.)(?<!\bSt\.)(?<!\bDr\.)"
    r"(?<!\b[A-Z]\.)\**\s+(?=[\"“「(\[*`A-Z0-9\u3400-\u9fff])")
QUOTE = re.compile(r"“[^“”]{12,}”|「[^「」]{6,}」|\"[^\"]{12,}\"")
CODE = re.compile(r"`[^`\n]+`")
CITED = re.compile(r"\[[^\[\]]*\d[^\[\]]*\](?![(\[])[.;,]?\s*")

LETTER, CJK = r"[^\W\d_\u3400-\u9fff]", r"[\u3400-\u9fff]"
TOKEN = re.compile(
    rf"(?P<number>(?:(?<![\w)\]])-)?\d+(?:[.:]\d+)*(?:\^-?\d+|e[-+]?\d+)?(?:\s?%|×)?|\^-?\d+)"
    rf"|(?P<cjk_mark>除非|以上|以下|以内|上界|下界|至少|至多|除外|推断|推导|可能|大约|通常|往往|必须|几乎|[不未仅只无非约])"
    rf"|(?P<cjk>{CJK})"
    rf"|(?P<word>{LETTER}(?:[^\W_\u3400-\u9fff]|[-'_](?=[^\W_\u3400-\u9fff]))*)"
    rf"|(?P<sign><=|>=|[<>≤≥≠≈±√∞∇∂∈∉]|~(?=\d))"
    rf"|(?P<mark>[⚠✗✅✓❌☑✔✘])")
POWERS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
JOINED = ((r"\bcan't\b|\bcannot\b", "can not"), (r"n't\b", " not"), (r"\bat (least|most)\b", r"at_\1"), (r"\bup to\b", "up_to"),
          (r"\b(?:under|below|less than|fewer than)\s+(?=[$]?\d)", "< "), (r"\b(?:over|above|more than)\s+(?=[$]?\d)", "> "),
          (r"\bprovided that\b", "provided_that"), (r"\bif and only if\b", "iff"), (r"\bco-signed\b", "cosigned"),
          (r"(?<=\d),(?=\d{3}(?!\d))", ""), (r"(?<=\d)\s?per ?cent\b", "%"), (r"(?<=\d)\s?x\b", "×"), (r"-{1,2}>|=>|<-{1,2}(?=\s)", " "), (r"</?([a-z][^<>\n]*)>", r" \1 "))
JOINED = tuple((re.compile(pattern, re.I), to) for pattern, to in JOINED)
FUNCTION_WORDS = frozenset(
    "a an the of to in on at by for from with as is are was were be been being am it its this that these those and but if then "
    "so than there their they them he his him she her we us our you your i me my who whom whose which what when where while also "
    "into onto over under per via do does did done has have had having will would p pp "
    "的 了 是 在 和 与 及 等 也 就 都 而 把 被 对 为 以 其 这 那 个 之 于 上 下 有 会 可 要 或 并 但 则 时 中".split())
QUALIFIERS = frozenset(
    "not no nor never none neither only unless except without until inferred derived unverified untested stated cosigned caption "
    "or can could may might must should usually often sometimes typically generally probably likely unlikely perhaps about approximately "
    "roughly nearly almost at_least at_most up_to provided_that iff always all every any".split())
KEY = re.compile(r"[A-Z]{1,5}(?:-[A-Z])?\d{1,4}|[a-z]\d+-\d\d")      # S045, DFO-S15, card c3-02
IN_CITATIONS = frozenset("card tr preprint manuscript paper thesis report".split())
NEGATIONS = frozenset("not no never without 不 未 无 非".split())
NUMBER_WORDS = dict(one="1", two="2", three="3", four="4", five="5", six="6", seven="7", eight="8", nine="9", ten="10", eleven="11",
                    twelve="12", twenty="20", hundred="100", thousand="1000", million="1000000", half="1/2", third="1/3",
                    quarter="1/4", fifth="1/5", tenth="1/10", twice="2×", double="2×", triple="3×")
SIGNS = {"<=": "≤", ">=": "≥", "~": "≈"}


class Token(NamedTuple):
    word: str           # folded and without its ending: what is compared
    kind: str           # "" for an ordinary word, "function" for one that may go, otherwise what makes it matter
    shown: str
    cell: int           # of a table row

    @property
    def weight(self) -> float:
        return 0.5 if "\u3400" <= self.word <= "\u9fff" else 1.0


# Kinds that must keep the word they stand next to: a "not" or a number elsewhere in the text is not this one.
PLACED = {"number", "source key", "name", "sign", "mark", "qualifier"}


def stem(word: str) -> str:
    """Enough to see that "reports", "reported" and "report" are one word."""
    for end in ("ings", "ing", "ied", "ies", "ed", "es", "s", "ly", "e"):
        if word.endswith(end) and len(word) - len(end) >= 3 and not word.endswith("ss"):
            word = word[:-len(end)]
            return word[:-1] if len(word) > 3 and word[-1] == word[-2] and word[-1] in "bdgmnprt" else word
    return word


def tokenize(text: str, row: bool = False) -> list[Token]:
    inside = [("code", m.span()) for m in CODE.finditer(text)] + [("quotation", m.span()) for m in QUOTE.finditer(text)]
    found, cell, at = [], 0, 0
    # Spans are marked before the text is folded, which changes its length.
    pieces, last = [], 0
    for kind, (start, end) in sorted(inside, key=lambda s: s[1]):
        if start >= last:
            pieces += [("", text[last:start]), (kind, text[start:end])]
            last = end
    for special, piece in [*pieces, ("", text[last:])]:
        piece = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+", lambda m: "^" + m[0].translate(POWERS), piece)
        for pattern, to in JOINED:
            piece = pattern.sub(to, piece)
        for match in TOKEN.finditer(piece):
            if row:
                cell += len(re.findall(r"(?<!\\)\|", piece[at:match.start()]))
                at = match.end()
            shown, group = match[0], match.lastgroup
            if group == "number":
                found.append(Token(re.sub(r"\s", "", shown), "number", shown, cell))
            elif group in ("sign", "mark"):
                found.append(Token(SIGNS.get(shown, shown), group, shown, cell))
            elif group in ("cjk", "cjk_mark"):
                kind = "qualifier" if group == "cjk_mark" else "function" if shown in FUNCTION_WORDS else special
                found.append(Token(shown, kind, shown, cell))
            else:
                word = shown.casefold().removesuffix("'s")
                if any(c.isdigit() for c in word):
                    found.append(Token(word, "source key" if KEY.fullmatch(shown) else "name", shown, cell))
                    continue
                for part in [word] if "_" in word else word.split("-"):
                    if part in NUMBER_WORDS:
                        found.append(Token(NUMBER_WORDS[part], "number", part, cell))
                    elif part in QUALIFIERS:
                        found.append(Token(part, "qualifier", part.replace("_", " "), cell))
                    elif part in FUNCTION_WORDS:
                        found.append(Token(part, "function", part, cell))
                    elif part:
                        found.append(Token(stem(part), special, part, cell))
        if row:
            cell += len(re.findall(r"(?<!\\)\|", piece[at:]))
            at = 0
    if row:     # a cell such as "When" says something, although the word may go elsewhere
        said = {t.cell for t in found if t.kind != "function"}
        found = [t if t.cell in said else t._replace(kind="") for t in found]
    return found


@dataclass
class Unit:
    """One sentence, heading, table row or code line."""
    text: str           # as a reader sees it
    file: str
    line: int
    kind: str
    routed: bool        # a reader starting at SKILL.md gets to this file
    key: str
    scope: str = ""     # the skill, so that the same sentence lost from two skills is two losses

    @property
    def where(self) -> str:
        return f"{self.file}:{self.line}"

    @cached_property
    def tokens(self) -> list[Token]:
        return tokenize(self.text, self.kind == "row")


def plain(text: str) -> str:
    """The words a reader sees: no emphasis, link targets, anchors or repeated spaces."""
    text = unicodedata.normalize("NFC", text).replace("’", "'").replace("‘", "'").replace("−", "-")
    previous = None
    while previous != text:
        previous, text = text, LINK.sub(r"\1", text)
    text = re.sub(r"\*+|(?<!\w)_+|_+(?!\w)", "", ANCHOR.sub("", text))
    return re.sub(r"\s+", " ", text).strip()


def comparison_key(text: str) -> str:
    return re.sub(r"^[\s|:.;,，。；：、·-]+|[\s|:.;,，。；：、·-]+$", "", plain(text).replace("`", "").casefold())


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
        line = BLOCK_QUOTE.sub("", line)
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
            if not held:
                start = number
            held.append(line.strip())
    yield from flush()


def sentences(text: str) -> list[str]:
    """Split at sentence ends, but not at the semicolons inside brackets. A citation behind the full stop and a piece of up
    to three words, such as "[inferred]" or "Co-signed.", belong to the sentence before them: on its own such a piece would
    pass for any other copy. A label such as "Steps:" stays by itself."""
    pieces, start = [], 0
    for stop in STOP.finditer(text):
        said = text[:stop.start()]
        if said.count("[") <= said.count("]") and not (said[-1:] in ";；" and said.count("(") > said.count(")")):
            pieces.append(text[start:stop.start()])
            start = stop.end()
    joined, short = [], False
    for piece in [*pieces, text[start:]]:
        cited = CITED.match(piece)
        if joined and cited:
            joined[-1] += " " + cited[0].rstrip()
            piece = piece[cited.end():]
            if not piece:
                continue
        words = sum(0.5 if re.match(CJK, w) else 1 for w in re.findall(rf"{CJK}|[^\W\u3400-\u9fff]+", piece))
        if joined and (short or words < 4 and not re.search(r"[:：]\W*$", piece)):
            joined[-1] += " " + piece
            short = False
        else:
            joined.append(piece)
            short = words < 4
    return joined


def names(text: str, source: str, target: str, twins: bool) -> bool:
    """Whether the text of one file names another. With two files of that name the folder in front of it has to agree."""
    file, home = PurePosixPath(target), PurePosixPath(source).parent
    for match in re.finditer(r"([\w./-]*/)?" + re.escape(file.name), text):
        if match.start() and re.match(r"[\w.-]", text[match.start() - 1]):
            continue
        folder = (match[1] or "").strip("./")
        if not twins or (PurePosixPath(folder).name == file.parent.name if folder else home == file.parent):
            return True
    return False


def reached(files: dict[str, str]) -> set[str]:
    """Files a reader gets to: named in SKILL.md or in a file reached from it. Research notes are storage even when named."""
    shelf = {name for name in files if STORAGE.search(name)}
    if "SKILL.md" not in files:
        return set(files) - shelf
    same_name = Counter(PurePosixPath(name).name for name in files)
    found, open_files = {"SKILL.md"}, ["SKILL.md"]
    while open_files:
        source = open_files.pop()
        for name in files.keys() - found - shelf:
            if names(files[source], source, name, same_name[PurePosixPath(name).name] > 1):
                found.add(name)
                open_files.append(name)
    return found


def units(files: dict[str, str], scope: str = "") -> list[Unit]:
    found, routed = [], reached(files)
    for name, text in files.items():
        if name.endswith("07-paper-cards.md") and MADE_BY_SCRIPT in text[:2000]:
            continue
        for line, kind, content in blocks(text):
            if kind == "front":     # the other lines are rewritten on every update
                pieces = [f"trigger phrase: {m[1] or m[2]}" for m in re.finditer(r"\"([^\"\n]+)\"|「([^」\n]+)」", content)]
            else:
                pieces = sentences(content) if kind == "text" else [content]
            for piece in pieces:
                key = comparison_key(piece)
                if re.search(r"\w", key):
                    found.append(Unit(plain(piece), name, line, kind, name in routed, key, scope))
    return found


def targets(files: dict[str, str]) -> dict[str, tuple[str, bool]]:
    """Web addresses and linked files with the first place that names them, and whether a reader gets to that place."""
    found, routed = {}, reached(files)
    for name, text in files.items():
        lines = [0, *(m.end() for m in re.finditer("\n", text))]
        hits = [(m.start(), m[0]) for m in ADDRESS.finditer(text)]
        for at, link in [*((m.start(), m[2]) for m in LINK.finditer(text)), *((m.start(), m[1]) for m in LINK_DEFINITION.finditer(text))]:
            link = link.strip("<>").split("#")[0]
            if link and not re.match(r"[a-z][a-z0-9+.-]*:", link, re.I):
                hits.append((at, posixpath.normpath(posixpath.join(posixpath.dirname(name), link))))
        for at, hit in sorted(hits):
            hit = hit.rstrip(".,;:*")
            if hit not in found or (name in routed and not found[hit][1]):
                found[hit] = f"{name}:{bisect_right(lines, at)}", name in routed
    return found


# ---------------------------------------------------------------- looking an old sentence up

GAP = 10_000            # between files, so that no passage runs from one into the next


def claim(tokens: list[Token]) -> set[str]:
    """The words that a citation behind these tokens is given for: back to the citation before, past others beside it."""
    words = set()
    for token in reversed(tokens):
        if token.kind == "source key":
            if words:
                break
        elif token.kind not in ("function", "number") and token.word not in IN_CITATIONS:
            words.add(token.word)
    return words


class Passage(NamedTuple):
    share: float                    # of the sentence that stands there
    matched: dict[int, int]         # token of the sentence -> token of the text
    low: int
    high: int


class Text:
    """The new wording as one run of tokens."""

    def __init__(self, parts: list[Unit]):
        self.units, self.token, self.unit, self.place = parts, [], [], []
        self.at, self.span = defaultdict(list), []
        place, file = 0, None
        for number, part in enumerate(parts):
            if part.file != file:
                place, file = place + GAP, part.file
            for token in part.tokens:
                if token.kind != "function":
                    self.at[token.word].append(len(self.token))
                self.token.append(token)
                self.unit.append(number)
                self.place.append(place)
                place += 1
            self.span.append((len(self.token) - len(part.tokens), len(self.token)))
        self.used = bytearray(len(self.token))

    def window(self, wanted: Counter, span: int, routed: bool) -> tuple[int, int, int]:
        """The shortest stretch of at most span tokens that holds most of the wanted words: (words, first, last)."""
        lists = {w: self.at.get(w, ()) for w in wanted}
        rare = [w for w in lists if len(lists[w]) <= 300] if len(self.token) > 3000 else list(lists)
        hits = sorted(i for w in (rare if len(rare) >= 3 else lists) for i in lists[w]
                      if not self.used[i] and (not routed or self.units[self.unit[i]].routed))
        # A stretch over several sentences has to hold one more word for each of them.
        best, low, have, count = (0, 0, 0, -1), 0, 0, Counter()
        for at, i in enumerate(hits):
            word = self.token[i].word
            count[word] += 1
            have += count[word] <= wanted[word]
            while True:
                first = self.token[hits[low]].word
                if self.place[i] - self.place[hits[low]] < span and count[first] <= wanted[first]:
                    break
                have -= count[first] <= wanted[first]
                count[first] -= 1
                low += 1
            starts = [low] + [n for n in range(low + 1, at + 1) if self.unit[hits[n]] != self.unit[hits[n - 1]]]
            for start in starts:
                inside = have if start == low else sum((Counter(self.token[j].word for j in hits[start:at + 1]) & wanted).values())
                score = (inside - (self.unit[i] - self.unit[hits[start]]), self.place[hits[start]] - self.place[i], hits[start], i)
                if score[:2] > best[:2] or best[3] < 0:
                    best = score
        return best[0], best[2], best[3]

    def fits(self, tokens: list[Token], n: int, i: int) -> bool:
        """Whether token i of the text stands next to a word that token n stood next to, or a source key behind at least half
        of the words it was cited for."""
        mine = {t.word for t in tokens}
        if tokens[n].kind == "source key":
            cited_for, first = claim(tokens[:n]), self.span[self.unit[i]][0]
            before = [t for j, t in enumerate(self.token[max(0, i - 80):i], max(0, i - 80)) if j < first or t.kind != "source key" or t.word in mine]
            return 2 * len(cited_for & claim(before)) >= len(cited_for)
        left = {t.word for t in tokens[max(0, n - 2):n]}
        right = {t.word for t in tokens[n + 1:n + 3]}
        if not left and not right:
            return True

        def beside(step: int) -> set[str]:
            """The next three words on one side, past numbers that are new, such as a page added to a citation."""
            words, j = [], i + step
            while len(words) < 3 and 0 <= j < len(self.token) and abs(self.place[j] - self.place[i]) <= 9:
                if self.token[j].kind != "number" or self.token[j].word in mine:
                    words.append(self.token[j].word)
                j += step
            return set(words)

        return bool(left & beside(-1) or right & beside(1))

    def find(self, tokens: list[Token], routed: bool) -> Passage:
        """Where the text says this sentence. It may have been split over up to three places."""
        solid = [n for n, t in enumerate(tokens) if t.kind != "function"]
        if not solid:
            return Passage(1.0, {}, 0, -1)
        matched, taken, places = {}, set(), []
        span = 2 * len(tokens) + 12
        for _ in range(3):
            left = [n for n in solid if n not in matched]
            wanted = Counter(tokens[n].word for n in left)
            have, low, high = self.window(wanted, span, routed)
            if high < 0 or (places and (have < 3 or have < len(left) / 2)):
                break
            if places and have < 6 and abs(self.place[low] - self.place[places[0][0]]) > span + 2 * len(tokens) + 60:
                break       # a few words of it, somewhere else altogether
            places.append((low, high))
            for n in left:
                token = tokens[n]
                here = [i for i in self.at.get(token.word, ()) if low - 6 <= i <= high + 6 and self.unit[low] <= self.unit[i] <= self.unit[high]
                        and i not in taken and not self.used[i]]
                if token.kind in PLACED:
                    here = [i for i in here if self.fits(tokens, n, i)]
                if here:
                    # In order where possible: the first one after the word matched before.
                    before = max((i for m, i in matched.items() if m < n), default=-1)
                    matched[n] = next((i for i in here if i > before), here[0])
                    taken.add(matched[n])
            span = 2 * len([n for n in solid if n not in matched]) + 8
        weight = sum(tokens[n].weight for n in solid)
        low, high = places[0] if places else (0, -1)
        return Passage(sum(tokens[n].weight for n in matched) / weight, matched, low, high)

    def borrow(self, tokens: list[Token], passage: Passage) -> None:
        """A label or a last word may now stand in the sentence next door. It counts once every sentence has taken its own."""
        for n, token in enumerate(tokens):
            if token.kind == "function" or token.kind in PLACED or n in passage.matched:
                continue
            for i in self.at.get(token.word, ()):
                if not self.used[i] and self.place[passage.low] - 12 <= self.place[i] <= self.place[passage.high] + 12:
                    passage.matched[n] = i
                    self.used[i] = 1
                    break

    def wording(self, passage: Passage) -> str:
        numbers = sorted({self.unit[i] for i in passage.matched.values() if passage.low <= i <= passage.high})
        return " ".join(self.units[n].text for n in numbers)

    def lost(self, tokens: list[Token], passage: Passage) -> dict[str, list[str]]:
        """What the passage does not say any more, by kind. Empty when at most a word was replaced by another."""
        gone = [n for n, t in enumerate(tokens) if t.kind != "function" and n not in passage.matched]
        lost = defaultdict(list)
        for n in gone:
            if tokens[n].kind:
                lost[tokens[n].kind].append(tokens[n].shown)
        words = [n for n in gone if not tokens[n].kind]
        theirs = set(passage.matched.values())
        fresh = [self.place[i] for u in {self.unit[i] for i in theirs} for i in range(*self.span[u])
                 if not self.used[i] and i not in theirs and not self.token[i].kind]

        def replaced(n: int) -> bool:
            """Whether a new word stands beside a neighbour of the lost one. In a table row anywhere will do."""
            beside = [max((m for m in passage.matched if m < n), default=None), min((m for m in passage.matched if m > n), default=None)]
            return bool(fresh) and (tokens[-1].cell > 0 or any(abs(p - self.place[passage.matched[m]]) <= 3 for p in fresh for m in beside if m is not None))

        cells = defaultdict(list)
        for n, token in enumerate(tokens):
            if token.kind != "function":
                cells[token.cell].append(n in passage.matched)
        emptied = {cell for cell, kept in cells.items() if len(cells) > 1 and not any(kept)}
        weight = sum(tokens[n].weight for n in words)
        if words and (weight >= min(DROPPED, sum(t.weight for t in tokens if t.kind != "function") / 5) or not all(map(replaced, words))
                      or any(tokens[n].cell in emptied for n in words)):
            run = []
            for n in range(words[0], words[-1] + 1):    # phrases rather than single words
                if n in words or (run and tokens[n].kind == "function"):
                    run.append(tokens[n].shown)
                elif run:
                    lost["words"].append(" ".join(run))
                    run = []
            lost["words"].append(" ".join(run))
        # Two numbers that changed places: each now has the neighbours of the other.
        def around(side: list[Token], at: int) -> tuple[str, ...]:
            return tuple(side[j].word if 0 <= j < len(side) else "" for j in (at - 1, at + 1))

        figures = [(n, i) for n, i in sorted(passage.matched.items()) if tokens[n].kind == "number"]
        for k, (n, i) in enumerate(figures):
            for m, j in figures[k + 1:k + 5]:
                if (tokens[n].word != tokens[m].word and around(tokens, n) != around(tokens, m)
                        and around(self.token, i) == around(tokens, m) and around(self.token, j) == around(tokens, n)):
                    lost["number"] += [tokens[n].shown, tokens[m].shown]
        # A "not" put between two words that stood next to each other turns the claim round.
        spot = {i: n for n, i in passage.matched.items()}
        solid = [n for n, t in enumerate(tokens) if t.kind != "function"]
        for i in range(max(0, passage.low - 1), passage.high + 1):
            if self.token[i].word in NEGATIONS and i not in theirs and not self.used[i]:
                a = next((j for j in range(i - 1, max(-1, i - 5), -1) if self.token[j].kind != "function"), None)
                b = next((j for j in range(i + 1, min(len(self.token), i + 5)) if self.token[j].kind != "function"), None)
                if a in spot and b in spot and solid.index(spot[b]) - solid.index(spot[a]) == 1:
                    lost["claim"].append(f"now {self.token[a].shown} {self.token[i].shown} {self.token[b].shown}")
        return dict(lost)


def entry(kind: str, unit: Unit, **more) -> dict:
    lost = more.get("lost", {})
    mark = json.dumps([unit.scope, unit.key, kind, sorted((k, sorted(v)) for k, v in lost.items())], ensure_ascii=False)
    return {"id": sha1(mark.encode("utf-8")).hexdigest()[:10], "where": unit.where, "text": unit.text, **more}


def missing_copies(old: list[Unit], new: list[Unit]) -> list[tuple[Unit, str]]:
    """Old sentences that no longer stand there as often as before. The second value says where an identical copy still
    does: "same file", "routed" for another file a reader gets to, or the place in storage."""
    now, was = defaultdict(list), defaultdict(list)
    for side, table in ((new, now), (old, was)):
        for unit in side:
            table[unit.key].append(unit)
    missing = []
    for key, copies in was.items():
        left = now[key]
        read = any(u.routed for u in left)
        gone = max(len(copies) - len(left), int(any(u.routed for u in copies) and not read))
        if not gone:
            continue
        # Take the copies from files that have fewer now, those a reader meets first.
        have, short = Counter(u.file for u in left), []
        for unit in sorted(copies, key=lambda u: not u.routed):
            have[unit.file] -= 1
            if have[unit.file] < 0:
                short.append(unit)
        for unit in (short or copies)[:gone]:
            if not left:
                copy = ""
            elif unit.routed and any(u.file == unit.file for u in left):
                copy = "same file"
            elif unit.routed and not read:
                copy = left[0].where
            else:
                copy = "routed"
            missing.append((unit, copy))
    return missing


def compare(before: dict[str, str], after: dict[str, str], scope: str = "") -> dict[str, list[dict]]:
    if "SKILL.md" in before and "SKILL.md" not in after:
        after = after | {"SKILL.md": ""}        # without its entry no reader gets to the other files
    old, new = units(before, scope), units(after)
    known = {u.key for u in old}
    text = Text([u for u in new if u.key not in known])
    result = {name: [] for name in (*DECLARE, "reworded", "deduped")}
    missing = missing_copies(old, new)
    # The best matches take their words first, so that one new sentence cannot stand in for two old ones.
    queue, rewritten = [], []
    for n, (unit, _) in enumerate(missing):
        passage = text.find(unit.tokens, unit.routed)
        heapq.heappush(queue, (-passage.share, -len(unit.tokens), n, passage))
    while queue:
        share, size, n, passage = heapq.heappop(queue)
        unit, copy = missing[n]
        if any(text.used[i] for i in passage.matched.values()):
            passage = text.find(unit.tokens, unit.routed)
            if -passage.share > share + 1e-9:
                heapq.heappush(queue, (-passage.share, size, n, passage))
                continue
        if passage.share >= FOUND and passage.matched:
            rewritten.append((unit, passage))
            for i in passage.matched.values():
                text.used[i] = 1
        elif copy == "routed":
            result["deduped"].append(entry("deduped", unit))
        elif copy == "same file":
            result["removed"].append(entry("removed", unit, note="another copy stands in the same file"))
        elif copy:
            result["demoted"].append(entry("demoted", unit, now=copy))
        else:
            stored = text.find(unit.tokens, False) if unit.routed else passage
            if stored.share >= FOUND and stored.matched:
                result["demoted"].append(entry("demoted", unit, now=text.units[text.unit[stored.low]].where))
            else:
                result["removed"].append(entry("removed", unit))
    for unit, passage in rewritten:
        text.borrow(unit.tokens, passage)
        lost, now = text.lost(unit.tokens, passage), text.wording(passage)
        numbers = [t for t in tokenize(now) if t.kind == "number"]
        if not lost:
            result["reworded"].append(entry("reworded", unit, now=now))
        elif lost.keys() == {"number"} and len(numbers) >= sum(t.kind == "number" for t in unit.tokens):
            result["renumbered"].append(entry("renumbered", unit, lost=lost, now=now))
        else:
            result["shortened" if lost.keys() == {"words"} else "weakened"].append(
                entry("shortened" if lost.keys() == {"words"} else "weakened", unit, lost=lost, now=now))
    # Addresses and links go last: one that went with a reported sentence needs no line of its own.
    said = {e["where"] for kind in ("removed", "demoted") for e in result[kind]}
    kept = targets(after)
    for target, (where, routed) in targets(before).items():
        here = kept.get(target)
        inside = not target.startswith(("http", "../"))
        if not routed or (here and here[1]) or where in said or (inside and target not in after):
            continue
        name, line = where.rsplit(":", 1)
        unit = Unit(f"link to {target}", name, int(line), "link", True, f"link to {target}", scope)
        result["demoted" if here else "removed"].append(entry("demoted", unit, now=here[0]) if here else entry("removed", unit))
    place = {u.where: n for n, u in reversed(list(enumerate(old)))}
    for found in result.values():
        found.sort(key=lambda e: place.get(e["where"], len(old)))
    return result


# ---------------------------------------------------------------- files

def wanted(relative: str) -> bool:
    path = PurePosixPath(relative)
    return (path.suffix.lower() == ".md" and path.name.lower() not in SKIP_NAMES
            and not SKIP_PARTS.intersection(part.lower() for part in path.parts[:-1]))


def git(*args: str) -> bytes:
    done = subprocess.run(["git", *args], cwd=REPO, capture_output=True)
    if done.returncode:
        raise ValueError(done.stderr.decode("utf-8", "replace").strip() or f"git {args[0]} failed")
    return done.stdout


def base_commit(name: str) -> str:
    """Where this branch left the named one: what was added there since is not missing here."""
    commit = git("rev-parse", "--verify", f"{name}^{{commit}}").decode().strip()
    try:
        return git("merge-base", "HEAD", commit).decode().strip()
    except ValueError:
        return commit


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


def scopes(path: Path, base: str, before: Path | None) -> list[tuple[Path, bool]]:
    """A skill folder or file is one scope. A team folder is its own pages plus one scope per skill, now or before."""
    if path.is_file() or (path / "SKILL.md").exists() or not (path / "team.json").exists():
        return [(path, True)]
    names = {skill.parent.name for skill in path.glob("*/SKILL.md")}
    if before:
        names |= {skill.parent.name for skill in before.glob("*/SKILL.md")}
    else:
        rows = git("ls-tree", "-r", "-z", "--name-only", "--full-tree", base, "--", f"{label(path)}/").decode("utf-8").split("\0")
        names |= {parts[-2] for row in rows if (parts := row.split("/"))[-1] == "SKILL.md" and len(parts) == len(label(path).split("/")) + 2}
    return [(path, False), *((path / name, True) for name in sorted(names))]


def label(path: Path) -> str:
    try:
        return path.resolve().relative_to(REPO).as_posix()
    except ValueError:
        return path.as_posix()


# ---------------------------------------------------------------- declarations

def declared_ids(item) -> list[str]:
    if not isinstance(item, dict):
        return []
    return [key for key in item.get("ids") or [item.get("id")] if isinstance(key, str) and key]


def still_said(unit: dict, files: dict[str, str]) -> bool:
    """Whether one passage of these files says the sentence with everything it held."""
    text = Text([u for u in units(files) if u.kind != "front"])
    tokens = tokenize(unit["text"], unit["text"].startswith("|"))
    passage = text.find(tokens, False)
    return passage.share >= FOUND and not text.lost(tokens, passage)


def said_elsewhere(reason: str, evidence: str, unit: dict, folder: Path) -> str:
    """duplicate and moved: the named file says it, and a reader gets to that file."""
    # "references/x.md:12", "`SKILL.md` (Method 2)", "references\\x.md#anchor": the file is the first word
    name = re.sub(r"#.*|:\d+(?:[-–]\d+)?$", "", re.split(r"[\s,;()]", evidence.strip("`' "))[0].strip("`'")).replace("\\", "/")
    path = (folder / name if (folder / name).is_file() else REPO / name).resolve()
    home = folder.resolve()
    own = path.is_relative_to(home)
    if not own and not path.is_relative_to(REPO):
        return f"{name} is outside the repository"
    if not path.is_file():
        return f"no file {name!r} in {label(folder)} or the repository"
    skill = home if own else next((up for up in path.parents if (up / "SKILL.md").exists()), None)
    if skill and path.relative_to(skill).as_posix() not in reached(on_disk(skill, True)):
        return f"a copy in {name} is storage, not text a reader meets"
    if not skill and not git("ls-files", "--", str(path)).strip():
        return f"{name} is not a file of the repository"
    if own != (reason == "duplicate"):
        return f"{name} is in this skill: the reason is duplicate" if own else f"{name} is not in this skill: the reason is moved"
    return "" if still_said(unit, {"SKILL.md": path.read_text(encoding="utf-8", errors="replace")}) else f"{name} does not say this"


def said_otherwise(evidence: str, unit: dict, folder: Path) -> str:
    """kept: the quoted words stand in the skill, hold everything that matters, and have other words for what was dropped.
    The shortened sentence itself is no evidence that nothing was lost."""
    now, quote = on_disk(folder, True), [t.word for t in tokenize(plain(evidence))]
    for file in reached(now):
        words = [t.word for u in units({"SKILL.md": now[file]}) for t in u.tokens]
        if quote and any(words[n:n + len(quote)] == quote for n, w in enumerate(words) if w == quote[0]):
            break
    else:
        return "the evidence is not a passage of this skill, word for word"
    tokens = tokenize(unit["text"], unit["text"].startswith("|"))
    if len(quote) > 1.5 * len(tokens) + 4:
        return "quote only the words that still say it, not the text around them"
    text = Text([Unit(plain(evidence), "quote", 1, "text", True, "quote")])
    have, matter = Counter(quote), [t for t in tokens if t.kind not in ("", "function")]
    missing = [t.shown for t in matter if (have.subtract([t.word]) or have[t.word]) < 0]
    if missing:
        return f"the new wording does not hold {', '.join(missing[:6])}"
    passage = text.find(tokens, False)
    if passage.share < 0.5:
        return "the new wording has less than half of the words"
    lost, order = text.lost(tokens, passage), iter(quote)
    if "claim" in lost:
        return f"the new wording turns it round: {', '.join(lost['claim'])}"
    if lost.keys() - {"words"} and not all(t.word in order for t in matter):
        return "numbers, sources or qualifiers changed places"
    theirs = set(passage.matched.values())
    dropped = [t for n, t in enumerate(tokens) if not t.kind and n not in passage.matched]
    if 2 * sum(t.weight for i, t in enumerate(text.token) if not t.kind and i not in theirs) < sum(t.weight for t in dropped):
        return f"the new wording has no other words for {', '.join(t.shown for t in dropped[:6])}"
    return ""


def sourced(evidence: str, unit: dict, folder: Path) -> str:
    """wrong and superseded: a card, source, line or command that exists. Whether it says so is for the reviewer."""
    if re.search(r"\bsav\w+ (?:\w+ )?(?:words?|space|room|tokens?)\b|\b(?:fewer|less|shorter) (?:words?|text|file|section|sentences?)\b"
                 r"|\b(?:condens|trim|tighten)\w*|\bconcise|\bmak\w+ room|\bover (?:the )?(?:budget|limit)|\bword (?:cap|limit|count|budget)"
                 r"|字数|篇幅|精简|压缩", evidence, re.I):
        return "length is not a reason. Make room with skill_layout.py ensure instead"
    evidence = evidence.replace("\\", "/")
    team = next((up for up in (folder, folder.parent) if (up / "team.json").exists()), None)
    shelves = [folder, *([p.parent for p in team.glob("*/SKILL.md")] if team else [])]      # a roundtable cites its members' cards
    cards = re.findall(r"\b[a-z]\d+-\d\d\b", evidence)
    for card in cards:
        if not any(card in p.name for shelf in shelves for p in (shelf / "references/research/cards").glob("*.md")):
            return f"no card {card} in this skill"
    for file, line in re.findall(r"([\w./-]+\.(?:md|py|js|mjs|json|sh|tex|c|cpp|h|txt))\b(?::(\d+))?", evidence):
        path = next((p for p in (folder / file, REPO / file) if p.is_file()), None)
        if path is None:
            return f"no file {file!r} in {label(folder)} or the repository"
        if line and int(line) > len(path.read_text(encoding="utf-8", errors="replace").splitlines()):
            return f"{file} has no line {line}"
    keys = re.findall(r"(?<![A-Za-z0-9/])[A-Z]{1,5}\d{2,4}(?![0-9-])", evidence)
    if keys:
        known = "\n".join(p.read_text(encoding="utf-8", errors="replace") for shelf in dict.fromkeys(shelves) for p in shelf.rglob("*.md"))
        for key in keys:
            if key not in known:
                return f"no source {key} in this skill"
    if cards or keys or re.search(r"\.[a-z]+:\d+|https?://", evidence):
        return ""
    if not re.search(r"\b(?:python3?|bash|node) (?:-\S+ )*(?:\w+ )?\S+\.(?:py|sh|js|mjs)\b|\bgit (?:log|show|diff|blame|ls-files|rev-list)\b", evidence):
        return "name the card and page, the file and line, the source key or the command"
    counted = any(t.kind == "number" for t in tokenize(unit["text"]))
    return "" if counted else "a command supersedes a count, and this sentence has none: name the card and page, or the file and line"


def why_not(reason: str, evidence: str, unit: dict) -> str:
    """What is wrong with the evidence, or nothing."""
    if reason in ("duplicate", "moved"):
        return said_elsewhere(reason, evidence, unit, unit["folder"])
    if reason == "kept":
        return said_otherwise(evidence, unit, unit["folder"])
    return sourced(evidence, unit, unit["folder"]) if reason in ("wrong", "superseded") else ""


def check_declarations(entries: list, needed: dict[str, dict]) -> list[str]:
    problems, declared = [], {}
    for item in entries:
        if not declared_ids(item):
            problems.append(f"declaration without an id: {str(item)[:80]}")
        for key in declared_ids(item):
            if key in declared:
                problems.append(f"{key}: declared twice")
            declared[key] = item
    for key, unit in needed.items():
        if key not in declared:
            continue
        reason = str(declared[key].get("reason", "")).strip().lower()
        evidence = str(declared[key].get("evidence", "")).strip()
        if reason not in REASONS:
            hint = " Make room with skill_layout.py ensure instead." if re.search(
                r"length|short|space|budget|word|concise|tidy|篇幅|字数|精简|压缩", reason) else ""
            problems.append(f"{key}: {reason or 'no reason given'!r} is not one of {', '.join(REASONS)}.{hint}")
        elif not evidence:
            problems.append(f"{key}: {reason} needs evidence")
        elif wrong := why_not(reason, evidence, unit):
            problems.append(f"{key}: {reason}: {wrong}")
    return problems


def clip(text: str, limit: int = 170) -> str:
    return text if len(text) <= limit else text[:limit].rstrip() + " …"


def details(unit: dict) -> str:
    if "lost" in unit:
        return "lost " + "; ".join(f"{kind}: {', '.join(values[:8])}" for kind, values in unit["lost"].items())
    return f"now only in {unit['now']}" if "now" in unit else unit.get("note", "")


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", type=Path, help="Skill folder, team folder or one Markdown file")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--base", default="HEAD", help="Commit or branch to compare with (default HEAD)")
    source.add_argument("--before", type=Path, help="Saved copy of the folder to compare with (one path only)")
    parser.add_argument("--declared", type=Path, help="JSON list of declared losses")
    parser.add_argument("--stub", type=Path, help="Write a JSON list to fill in, one entry per undeclared loss")
    parser.add_argument("--json", action="store_true", help="Print the full result as JSON")
    parser.add_argument("--report", action="store_true",
                        help="List everything that changed, rewordings too, and exit 0 (for a full rewrite that a reviewer reads)")
    parser.add_argument("--show", type=int, default=40, help="Lines to print per scope (default 40)")
    args = parser.parse_args()
    if args.before and len(args.paths) > 1:
        parser.error("--before takes one path")
    try:
        entries = json.loads(args.declared.read_text(encoding="utf-8-sig")) if args.declared else []
        if not isinstance(entries, list):
            raise ValueError("--declared must hold a JSON list")
        result, needed, new, base = {}, {}, [], ""
        if args.before and not args.before.exists():
            raise ValueError(f"No earlier version at {args.before}")
        if not args.before:
            base = base_commit(args.base)
        for given in args.paths:
            if not given.exists():
                raise ValueError(f"No such path: {given}")
            for path, recurse in scopes(given.resolve(), base, args.before):
                if args.before:
                    saved = args.before.resolve()
                    before = on_disk(saved / path.name if path != given.resolve() else saved, recurse)
                    if path.is_file():      # a saved copy may have another name
                        before = {path.name: text for text in before.values()}
                else:
                    before = committed(label(path), base, recurse)
                if not before:
                    new.append(label(path))
                    continue
                if not path.exists():
                    gone = Unit(f"the whole skill {path.name}, {len(before)} files", "SKILL.md", 1, "skill", True, f"skill {path.name}", label(path))
                    result[label(path)] = {name: [] for name in (*DECLARE, "reworded", "deduped")} | {"removed": [entry("removed", gone)]}
                else:
                    result[label(path)] = compare(before, on_disk(path, recurse), label(path))
                folder = path if path.is_dir() else path.parent
                needed |= {unit["id"]: unit | {"folder": folder} for kind in DECLARE for unit in result[label(path)][kind]}
        if not result:
            raise ValueError(f"no earlier version of {', '.join(new)} to compare with in {args.before or args.base}")
        problems = check_declarations(entries, needed)
    except (OSError, ValueError) as error:
        print(f"check_loss: {error}", file=sys.stderr)
        return 2
    declared = {key: item for item in entries for key in declared_ids(item)}
    undeclared = [unit for key, unit in needed.items() if key not in declared]
    if args.stub:
        try:
            kept = json.loads(args.stub.read_text(encoding="utf-8-sig")) if args.stub.exists() else entries
        except ValueError as error:
            print(f"check_loss: {args.stub} is not valid JSON ({error}); not overwritten", file=sys.stderr)
            return 2
        kept = [e for e in kept if needed.keys() & set(declared_ids(e))]
        have = {key for item in kept for key in declared_ids(item)}
        kept += [{"id": u["id"], "text": clip(u["text"]), "where": u["where"], **{k: u[k] for k in ("lost", "now") if k in u},
                  "reason": "", "evidence": ""} for key, u in needed.items() if key not in have]
        args.stub.parent.mkdir(parents=True, exist_ok=True)
        args.stub.write_text(json.dumps(kept, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps({"undeclared": len(undeclared), "problems": problems, "scopes": result}, ensure_ascii=False, indent=1))
    else:
        if base and args.base != "HEAD":
            print(f"compared with {base[:10]}" + ("" if base.startswith(args.base) else f", where this branch left {args.base}"))
        for name, found in result.items():
            print(f"{name}: " + ", ".join(f"{len(found[kind])} {kind}" for kind in found))
            shown = [(kind, unit) for kind in (found if args.report else DECLARE) for unit in found[kind]]
            for kind, unit in shown[:args.show]:
                mark = "·" if kind not in DECLARE else "~" if unit["id"] in declared else "✗"
                print(f"  {mark} {unit['id']} {kind} {unit['where']}  {clip(unit['text'])}")
                if kind == "reworded":
                    print(f"      now {clip(unit['now'])}")
                elif details(unit):
                    print(f"      {details(unit)}")
                if unit["id"] in declared:      # the reader of this report judges the reason
                    print(f"      {declared[unit['id']].get('reason')}: {clip(str(declared[unit['id']].get('evidence')), 300)}")
            if len(shown) > args.show:
                print(f"  … {len(shown) - args.show} more (--show, --json or --stub)")
        for name in new:
            print(f"{name}: new, nothing to compare")
        for key in sorted(declared.keys() - needed.keys()):
            print(f"  · {key}: declared, but the text is back or was changed again")
        for problem in problems:
            print(f"  ✗ {problem}")
        state = "✅" if not undeclared and not problems else "❌"
        print(f"{state} {len(undeclared)} undeclared, {len(needed) - len(undeclared)} declared, {len(problems)} invalid")
    return 0 if args.report else int(bool(undeclared or problems))


if __name__ == "__main__":
    sys.exit(main())
