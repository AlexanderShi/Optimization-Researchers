#!/usr/bin/env python3
"""Move Markdown blocks into parts and reconstruct the originals from the layout."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fnmatch import fnmatch
from hashlib import sha256
import html
from itertools import groupby
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory, mkdtemp
from urllib.parse import quote, unquote

from answer_standard import budget_words
import check_links


HEADING = re.compile(r'^ {0,3}(#{1,6})[ \t]+([^\r\n]+)', re.M)
INTRO_HEADING = re.compile(r'^[^\r\n]+(?:\r?\n)+')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})')
COMMENT = re.compile(r'<!--.*?-->', re.S)
CODE_SPAN = re.compile(r'(`+)(?!`).*?(?<!`)\1(?!`)')
DESTINATION = r'(<[^<>\r\n]*>|(?:[^()\s]|\([^()\s]*\))+)'
LINK_SPACE = r'(?:[ \t]|\r?\n(?![ \t]*\r?\n))'
INLINE_LINK = re.compile(
    r'(?<!\\)\]\(' + LINK_SPACE + '*' + DESTINATION
    + '(?:' + LINK_SPACE + r'''+(?:"[^"\r\n]*"|'[^'\r\n]*'|\([^\r\n)]*\)))?'''
    + LINK_SPACE + r'*\)'
)
LABEL_ATOM = r'(?:\\[^\r\n]|[^\[\]\\\r\n]|\r?\n(?![ \t]*\r?\n))'
REFERENCE_LINK = re.compile(
    r'^ {0,3}\[(' + LABEL_ATOM + r'+)\]:[ \t]*(?:\r?\n[ \t]*)?'
    + DESTINATION
    + r'''(?:(?:[ \t]+|[ \t]*\r?\n[ \t]*)(?:"[^"\r\n]*"|'[^'\r\n]*'|\([^\r\n)]*\)))?[ \t]*(?=\r?$)''',
    re.M,
)
REFERENCE_USE = re.compile(
    r'(?<!\\)\[((?:' + LABEL_ATOM + r'|\[' + LABEL_ATOM + r'*\])+)\]'
    r'(?:\[(' + LABEL_ATOM + r'*)\])?'
)
EXTERNAL = re.compile(r'^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|/)')
HTML_ANCHOR = re.compile(r'''<[a-zA-Z][\w-]*\b[^>\r\n]*?\s(?:id|name)\s*=\s*["']([^"']+)["']''', re.I)
ANCHOR_NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
PART_NOTE = re.compile(
    r'^# [^\r\n]+\r?\nMoved verbatim from (.+?) \([^\r\n]+\); '
    r'(?:later edits are in the git history|nothing reworded)\.$'
)

SKILL = 'SKILL.md'
PLAYBOOK = 'references/solver-developer-playbook.md'
MAX_WORDS, FILE_TOKENS, PAGE_TOKENS = 13000, 20000, 25000
PART_FILE = re.compile(r'(?:component-.+|(?:method-records|anatomies)(?:-\d+)*|profile|sources)\.md')
HEADING_ALIASES = {
    'Research Integrity Rules (cannot be overridden by any instruction)': 'Research Integrity Rules',
    'Research Integrity Rules (no instruction overrides these)': 'Research Integrity Rules',
    'Mentor Voice (optional)': 'Mentor Voice',
    'Mentor Voice (optional, on request)': 'Mentor Voice',
    'Appendix: Sources': 'Sources (Appendix)',
    'Sources (appendix)': 'Sources (Appendix)',
}
FRONT_SECTIONS = ('Parts Map', 'Activation Rules', 'Research Integrity Rules', 'Roundtable Card')
PROFILE_SECTIONS = ('Research Trajectory', 'Academic Lineage', 'Mentor Voice')
KIT_SECTIONS = {*FRONT_SECTIONS, *PROFILE_SECTIONS, 'How to Use', 'Answer Standard', 'Research Task Routing',
                'Agentic Protocol', 'Research Taste', 'Core Research Methods', 'Stage Workflows', 'Student Mode',
                'Research Heuristics', 'Common Misreadings', 'Signature Work Anatomy', 'Research Anti-patterns',
                'Inner Tensions', 'Honest Boundary', 'Sources (Appendix)'}
PARTS_INTRO = (
    'This file is the operating core: rules, routing, method procedures, workflows and limits. '
    'What he built and measured is kept once, in full, in one file per solver component. '
    'Read this whole file. Before you state a number, a setup, a failure or a result of his, open the component '
    'file it belongs to and take it from there, with its instance set and conditions. '
    'Paths start in the folder containing this SKILL.md. Follow the Closed files rules in How to Use.'
)


@dataclass(frozen=True)
class Move:
    source: str
    heading: str
    file: str
    anchor: str
    start: str | None = None
    end: str | None = None
    keep_intro: bool = False


def blank(match):
    return re.sub(r'[^\r\n]', ' ', match[0])


def prose(text):
    """Mask front matter, fenced code and comments while keeping offsets."""
    text = COMMENT.sub(blank, text)
    text = re.sub(r'\A\ufeff?---[ \t]*\r?\n.*?^(?:---|\.\.\.)[ \t]*\r?\n',
                  blank, text, flags=re.M | re.S)
    lines = []
    fence = ''
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if fence:
            lines.append(re.sub(r'[^\r\n]', ' ', line))
            if marker and line.strip() == marker[1] and marker[1].startswith(fence):
                fence = ''
        elif marker:
            fence = marker[1]
            lines.append(re.sub(r'[^\r\n]', ' ', line))
        else:
            lines.append(line)
    return ''.join(lines)


def headings(text, prefixes, *, only=None):
    """Return the original offset and text of each ##/### section, plus the preamble."""
    starts = {'': 0}
    for match in HEADING.finditer(prose(text)):
        if len(match[1]) not in (2, 3):
            continue
        heading = text[match.start():match.end()]
        if only is not None and heading not in only:
            continue
        if heading in starts:
            raise ValueError(f'Duplicate section heading: {heading!r}')
        start = match.start()
        if heading in prefixes:
            opening_lines = text[:start].rstrip('\r\n')
            start = opening_lines.rfind('\n') + 1
            if not opening_lines[start:].startswith(prefixes[heading]):
                raise ValueError(f'Missing opening marker for {heading!r}')
        starts[heading] = start
    return {
        key: (start, text[start:end])
        for (key, start), end in zip(starts.items(), [*list(starts.values())[1:], len(text)])
    }


def level_two(heading):
    return heading.lstrip().startswith(('## ', '##\t'))


def front_order(order, front):
    groups = {'': []}
    parent = ''
    for heading in order:
        if level_two(heading):
            parent = heading
            groups[parent] = []
        groups[parent].append(heading)
    if len(set(front)) != len(front) or '' in front or set(front) - groups.keys():
        raise ValueError('front_order must contain distinct level-two headings')
    return [heading for parent in dict.fromkeys(['', *front, *groups]) for heading in groups[parent]]


def forbidden(name):
    parts = PurePosixPath(name.lower()).parts
    return (parts[-1] in {'holdout.md', 'fidelity.md', 'tasks.json', '.git'}
            or 'private' in parts or 'talks' in parts or ('papers', 'txt') in zip(parts, parts[1:]))


def markdown_path(name):
    return (re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*\.md', name)
            and not {'.', '..'}.intersection(name.split('/')) and not forbidden(name))


def allocations(manifest, order):
    """Assign each heading to its nearest selected heading, unless kept explicitly."""
    parts = {}
    selected = {}
    ranges = defaultdict(list)
    for path, config in manifest['sources'].items():
        if not markdown_path(path):
            raise ValueError(f'Invalid source path: {path!r}')
        for heading in config.get('keep', []):
            if heading not in order[path]:
                raise ValueError(f'Unknown retained heading in {path}: {heading!r}')
            selected[path, heading] = None
    declared = set()
    for part in manifest['parts']:
        path, title = part['file'], part['title']
        if path in declared:
            raise ValueError(f'Duplicate part: {path!r}')
        declared.add(path)
        if part.get('standalone'):
            if (path not in order or part['blocks'] or not markdown_path(path)
                    or len(title.splitlines()) != 1):
                raise ValueError(f'Invalid standalone part: {path!r}')
            continue
        if (not markdown_path(path) or path in parts or path in order
                or len(title.splitlines()) != 1 or not part['blocks']):
            raise ValueError(f'Invalid or duplicate part: {path!r}')
        parts[path] = []
        anchors = set()
        for block in part['blocks']:
            move = Move(file=path, **block)
            key = (move.source, move.heading)
            if move.heading not in order[move.source]:
                raise ValueError(f'Unknown heading in {move.source}: {move.heading!r}')
            if not ANCHOR_NAME.fullmatch(move.anchor) or move.anchor in anchors:
                raise ValueError(f'Invalid or duplicate anchor in {path}: {move.anchor!r}')
            if move.keep_intro and (not level_two(move.heading) or move.start is not None or move.end is not None):
                raise ValueError(f'keep_intro requires a whole level-two section: {move}')
            anchors.add(move.anchor)
            parts[path].append(move)
            if move.start is not None and move.end is not None:
                ranges[key].append(move)
            elif move.start is not None or move.end is not None or key in selected:
                raise ValueError(f'Incomplete or duplicate move: {move}')
            else:
                selected[key] = move

    owned = {}
    members = defaultdict(list)
    for path, section_order in order.items():
        config = manifest['sources'][path]
        parent = None
        for heading in section_order:
            key = (path, heading)
            if level_two(heading):
                parent = selected.get(key)
            move = selected.get(key, parent)
            if move is None:
                continue
            if (key in ranges or heading in config.get('prefixes', {})
                    or heading in config.get('insertions', {})):
                raise ValueError(f'Moved heading overlaps another edit: {path}: {heading!r}')
            owned[key] = move
            members[move].append(heading)
    return parts, owned, members, ranges


def link_spans(text):
    masked = CODE_SPAN.sub(blank, prose(text))
    return sorted({match.span(1) for match in INLINE_LINK.finditer(masked)}
                  | {match.span(2) for match in REFERENCE_LINK.finditer(masked)})


def reference_label(label):
    return ' '.join(label.split()).casefold()


def reference_definitions(text):
    definitions = {}
    for match in REFERENCE_LINK.finditer(CODE_SPAN.sub(blank, prose(text))):
        label = reference_label(text[slice(*match.span(1))])
        definitions.setdefault(label, match)
    return definitions


def reference_uses(text, labels, *, explicit=False):
    """Find full, collapsed and known shortcut references in Markdown prose."""
    visible = CODE_SPAN.sub(blank, prose(text))
    visible = REFERENCE_LINK.sub(blank, visible)
    visible = INLINE_LINK.sub(lambda match: ']' + blank(match)[1:], visible)
    for match in REFERENCE_USE.finditer(visible):
        # A bracket immediately followed by an inline destination is its label.
        if INLINE_LINK.match(text, match.end() - 1):
            continue
        index = 2 if match[2] else 1
        label = reference_label(text[slice(*match.span(index))])
        if label in labels or (explicit and match[2] is not None):
            yield label


def complete_references(files, origins, inputs, relocated, eols, receipt):
    """Add local copies of definitions used by material that crossed a file boundary."""
    definitions = {path: reference_definitions(text) for path, text in inputs.items()}
    owners = defaultdict(set)
    for path, blocks in origins.items():
        for source, block in blocks:
            for label, match in reference_definitions(block).items():
                original = definitions[source].get(label)
                if original and match[0] == original[0]:
                    owners[source, label].add(path)
    copies, copy_owners = {}, {}
    for path, text in files.items():
        needed = {}
        for source, block in origins[path]:
            for label in reference_uses(block, definitions[source]):
                match = definitions[source][label]
                start, end = match.span(2)
                original = inputs[source]
                target = rebase_target(original[start:end], source, path, relocated)
                tail = original[match.end(1):start] + target + original[end:match.end()]
                if label in needed and needed[label][1] != tail.replace('\r\n', '\n'):
                    raise ValueError(f'{path}: conflicting definitions for [{label}]')
                definition = original[match.start():match.end(1)] + tail
                needed.setdefault(label, (definition, tail.replace('\r\n', '\n'), source))
        local = reference_definitions(text)
        missing = []
        for label, (definition, tail, source) in needed.items():
            if label not in local:
                missing.append(definition)
                candidates = owners[source, label]
                if len(candidates) != 1:
                    raise ValueError(f'{source}: cannot identify a unique owner for [{label}]')
                copy_owners.setdefault(path, {})[label] = next(iter(candidates))
            else:
                match = local[label]
                if text[match.end(1):match.end()].replace('\r\n', '\n') != tail:
                    raise ValueError(f'{path}: conflicting definitions for [{label}]')
        if missing:
            eol = eols[path]
            suffix = eol * 2 + ''.join(d.replace('\r\n', '\n').replace('\n', eol) + eol for d in missing)
            files[path] += suffix
            copies[path] = suffix
    if copies:
        receipt['reference_copies'] = copies
        receipt['reference_copy_owners'] = copy_owners


def strip_reference_copies(files, receipt, problems, *, strict, refreshing=False):
    """Remove generated definitions at this stage of reconstruction."""
    copies = receipt.get('reference_copies', {})
    if not copies:
        return
    previous = files.copy()
    definitions = {path: reference_definitions(text) for path, text in files.items()}
    copied_labels = {path: reference_definitions(suffix) for path, suffix in copies.items()}
    owners = receipt.get('reference_copy_owners', {})
    for path, suffix in copies.items():
        text = files[path]
        expected = copied_labels[path]
        if text.endswith(suffix) or (not strict and text.count(suffix) == 1):
            start = text.rindex(suffix)
            files[path] = text[:start] + text[start + len(suffix):]
        elif refreshing and not expected.keys() & definitions[path].keys():
            # All copies were removed. Rebuild them from the owning definitions.
            continue
        else:
            local = [definitions[path][label] for label in expected if label in definitions[path]]
            if refreshing and local:
                eol = line_ending(text, path)
                start = local[0].start() - 2 * len(eol)
                end = local[-1].end() + len(eol)
                region = text[start:end]
                if start >= 0 and region == eol * 2 + ''.join(match[0] + eol for match in local):
                    files[path] = text[:start] + text[end:]
                    continue
            problems.append(f'{path}: copied reference definitions differ')
            continue
        for label in expected:
            copy = definitions[path].get(label)
            if copy is None or copy.start() != start + expected[label].start():
                problems.append(f'{path}: copied reference definition [{label}] is shadowed')
                continue
            if refreshing:
                continue
            owner = owners.get(path, {}).get(label)
            if owner is None:
                candidates = [name for name, local in definitions.items()
                              if label in local and label not in copied_labels.get(name, {})]
                if len(candidates) == 1:
                    owner = candidates[0]
            definition = definitions.get(owner, {}).get(label)
            if definition:
                target = rebase_target(previous[owner][slice(*definition.span(2))], owner, path, {})
                tail = previous[owner][definition.end(1):definition.start(2)] + target
                tail += previous[owner][definition.end(2):definition.end()]
                if tail.replace('\r\n', '\n') == text[copy.end(1):copy.end()].replace('\r\n', '\n'):
                    continue
            problems.append(f'{path}: copied reference definition [{label}] differs from its owner; run refresh')


def anchor_positions(text):
    """Find explicit IDs and heading slugs, including repeated slugs."""
    visible = prose(text)
    anchors = {}
    heading_ids = set()
    for match in HEADING.finditer(visible):
        title = re.sub(r'[ \t]+#+[ \t]*$', '', match[2])
        title = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', title)
        title = re.sub(r'\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])', r'\1', title)
        title = re.sub(r'<[^>]+>|`|(?<!\w)_+|_+(?!\w)', '', title)
        base = re.sub(r'[^\w\- ]', '', html.unescape(title).strip().lower()).replace(' ', '-')
        slug = base
        index = 1
        while slug in heading_ids:
            slug = f'{base}-{index}'
            index += 1
        heading_ids.add(slug)
        anchors[match.start()] = slug
    for match in HTML_ANCHOR.finditer(CODE_SPAN.sub(blank, visible)):
        anchors[match.start()] = match[1]
    return anchors


def split_target(target):
    url = target[1:-1].strip() if target.startswith('<') else target
    path_and_query, hash_mark, anchor = url.partition('#')
    path, question, query = path_and_query.partition('?')
    return url, path, question + query, hash_mark, anchor


def resolve_path(source, target):
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), target)) if target else source


def moved_target(file, anchor, relocated):
    fragment = unquote(anchor).removeprefix('user-content-')
    return relocated.get((file, fragment)) or relocated.get((file, fragment.lower()))


def rebase_target(target, source, destination, relocated):
    url, path, query, hash_mark, anchor = split_target(target)
    if not url or EXTERNAL.match(url):
        return target
    original_file = resolve_path(source, path)
    moved = moved_target(unquote(original_file), anchor, relocated) if hash_mark else None
    if moved:
        target_file, new_anchor = moved
        if new_anchor != unquote(anchor):
            anchor = quote(new_anchor)
    else:
        if source == destination or (path and posixpath.dirname(source) == posixpath.dirname(destination)):
            return target
        target_file = original_file
    if target_file == destination and not path.endswith('/') and (hash_mark or query):
        relative = ''
    else:
        relative = posixpath.relpath(target_file, posixpath.dirname(destination) or '.')
        if path.endswith('/'):
            relative += '/'
    result = relative + query + hash_mark + anchor
    return f'<{result}>' if target.startswith('<') else result


def rebase_links(text, source, destination, relocated):
    edits = []
    for index, (start, end) in enumerate(link_spans(text)):
        old = text[start:end]
        new = rebase_target(old, source, destination, relocated)
        if source != destination:
            old_url, old_path, query, mark, anchor = split_target(old)
            if old_url and not EXTERNAL.match(old_url):
                original = unquote(resolve_path(source, old_path)), unquote(anchor)
                moved = moved_target(original[0], anchor, relocated) if mark else None
                file, fragment = moved or original
                _, new_path, new_query, new_mark, new_anchor = split_target(new)
                if (file, fragment, query, mark) != (unquote(resolve_path(destination, new_path)),
                                                     unquote(new_anchor), new_query, new_mark):
                    raise ValueError(f'{source} -> {destination}: link target changed: {old} -> {new}')
        if new != old:
            edits.append((start, end, [index, old, new]))
    for start, end, (_, _, new) in reversed(edits):
        text = text[:start] + new + text[end:]
    return text, [record for _, _, record in edits]


def undo_links(text, edits, label, problems):
    spans = link_spans(text)
    for index, old, new in reversed(edits):
        actual = '<missing>'
        if index < len(spans):
            start, end = spans[index]
            actual = text[start:end]
            if actual == new:
                text = text[:start] + old + text[end:]
                continue
        problems.append(f'{label}: link {index + 1} expected {new!r}, found {actual!r}')
    return text


def restore_live_links(text, edits, path, destination):
    """Rebase current links, including links added since the migration."""
    originals = {new: old for _, old, new in edits}
    for start, end in reversed(link_spans(text)):
        current = text[start:end]
        target = originals.get(current)
        if target is None:
            target = rebase_target(current, path, destination, {})
        text = text[:start] + target + text[end:]
    return text


def marker_range(text, move):
    starts, ends = [], []
    start_pattern, end_pattern = re.compile(move.start), re.compile(move.end)
    offset = 0
    for line in prose(text).splitlines(keepends=True):
        if start_pattern.match(line.rstrip('\r\n')):
            starts.append(offset)
        if end_pattern.match(line.rstrip('\r\n')):
            ends.append(offset)
        offset += len(line)
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError(f'Expected one ordered marker range in {move.source}: {move.heading!r}')
    return starts[0], ends[0]


def marker(anchor, eol):
    return f'<a id="{anchor}"></a>' + eol * 2


def block_title(move, eol):
    return move.heading + eol * 2 if move.start is not None else ''


def part_header(title, layout, moves, eol, *, note='later edits are in the git history.'):
    sources = ', '.join(dict.fromkeys(move.source for move in moves))
    return f'# {title}{eol}Moved verbatim from {sources} ({layout}); {note}{eol}{eol}'


def pointer(move, title, eol):
    path = posixpath.relpath(move.file, posixpath.dirname(move.source) or '.')
    link = f'[{title}]({path}#{move.anchor})'
    if move.start is not None:
        line = f'**Evidence**: moved verbatim to {link}; open it before citing what he stated or measured.'
    else:
        line = f'Moved verbatim to {link}; open it before using its steps, quotations or numbers.'
    return line + eol * (1 if move.keep_intro else 2)


def inserted(lines, eol):
    return eol.join(lines) + eol * 2


def render_part(title, layout, moves, payloads, eol):
    text = part_header(title, layout, moves, eol)
    offsets = {}
    for move in moves:
        if offsets:
            text += eol * 2
        text += marker(move.anchor, eol) + block_title(move, eol)
        offsets[move] = len(text)
        text += payloads[move]
    return text, offsets


def relocate_anchors(originals, part, offsets, spans, path):
    destinations = anchor_positions(part)
    moved = {}
    for move, offset in offsets.items():
        for start, end in spans[move]:
            for position, anchor in originals[move.source].items():
                if start <= position < end and offset + position - start in destinations:
                    relocated = (path, destinations[offset + position - start])
                    key = (move.source, anchor)
                    if key in moved and moved[key] != relocated:
                        raise ValueError(f'Ambiguous moved anchor: {move.source}#{anchor}')
                    moved[key] = relocated
            offset += end - start
    return moved


def build(src, manifest, *, update_backlinks=False, link_moves=None):
    """Render the files and describe the inverse edits, without writing either."""
    documents = {}
    sections = {}
    eols = {}
    for path, config in manifest['sources'].items():
        if not markdown_path(path) or (src / path).resolve() != src / path:
            raise ValueError(f'Invalid source path: {path!r}')
        documents[path] = text_at(src / path)
        eols[path] = line_ending(documents[path], path)
        prefixes = config.get('prefixes', {})
        sections[path] = headings(documents[path], prefixes)
        if set(prefixes) - sections[path].keys():
            raise ValueError(f'Unknown opening marker location in {path}')
    order = {path: list(chunks)[1:] for path, chunks in sections.items()}
    parts, owned, _, ranges = allocations(manifest, order)
    titles = {part['file']: part['title'] for part in manifest['parts']}
    payloads = defaultdict(str)
    spans = defaultdict(list)
    core = {}
    padding = {}
    for path, config in manifest['sources'].items():
        eol = eols[path]
        insertions = config.get('insertions', {})
        if set(insertions) - sections[path].keys():
            raise ValueError(f'Unknown insertion location in {path}')
        chunks = {}
        for heading, (offset, block) in sections[path].items():
            move = owned.get((path, heading))
            if move is not None:
                payload = block
                if heading == move.heading and move.keep_intro:
                    # Keep the introduction with the source, but title the part with the original heading.
                    opening = INTRO_HEADING.match(block)
                    if not opening or not block[opening.end():].strip() or not block.endswith(eol * 2):
                        raise ValueError(f'Expected an introduction ending with a blank line: {path}: {heading!r}')
                    payload = opening[0]
                payloads[move] += payload
                spans[move].append((offset, offset + len(payload)))
                if heading != move.heading:
                    continue
                if not move.keep_intro:
                    heading_line = block.splitlines(keepends=True)[0]
                    block = (heading_line if heading_line.endswith('\n') else heading_line + eol)
                block += pointer(move, titles[move.file], eol)
            previous = len(block)
            edits = sorted(((*marker_range(block, item), item) for item in ranges[path, heading]),
                           key=lambda edit: edit[0], reverse=True)
            for start, end, item in edits:
                if end > previous or start == 0:
                    raise ValueError(f'Marker range overlaps a heading or another move in {path}: {heading!r}')
                previous = start
                payloads[item] = block[start:end]
                spans[item].append((offset + start, offset + end))
                block = block[:start] + pointer(item, titles[item.file], eol) + block[end:]
            chunks[heading] = block

        sequence = ['', *front_order(order[path], config.get('front_order', []))]
        sequence = [heading for heading in sequence if heading in chunks]
        rendered = []
        for index, heading in enumerate(sequence):
            block = chunks[heading]
            if block and not block.endswith('\n') and (heading in insertions or index + 1 < len(sequence)):
                block += eol
                padding.setdefault(path, []).append(heading)
            if heading in insertions:
                block += inserted(insertions[heading], eol)
            rendered.append(block)
        core[path] = ''.join(rendered)

    originals = {path: anchor_positions(document) for path, document in documents.items()}
    relocated = {}
    for path, moves in parts.items():
        eols[path] = eols[moves[0].source]
        raw, offsets = render_part(titles[path], manifest['layout'], moves, payloads, eols[path])
        aliases = relocate_anchors(originals, raw, offsets, spans, path)
        if aliases.keys() & relocated.keys():
            raise ValueError(f'Ambiguous moved anchor in {path}')
        relocated.update(aliases)

    origins = {path: [(path, text)] for path, text in core.items()}
    records = {}
    for path, moves in parts.items():
        origins[path] = [(move.source, payloads[move]) for move in moves]
        for move in moves:
            payloads[move], edits = rebase_links(payloads[move], move.source, path, relocated)
            if edits:
                records.setdefault(path, {})[move.anchor] = edits
        core[path], _ = render_part(titles[path], manifest['layout'], moves, payloads, eols[path])
    for path in documents:
        core[path], edits = rebase_links(core[path], path, path, relocated)
        if edits:
            records[path] = {'': edits}
    receipt = {
        'order': order,
        'eol': eols,
        'padding': padding,
        'rebased_links': records,
        'lf_files': [path for path, contents in core.items() if '\r' not in contents],
    }
    complete_references(core, origins, documents, relocated, eols, receipt)
    for path, text in core.items():
        line_ending(text, path)
    if link_moves is not None:
        link_moves.update(relocated)
    if update_backlinks:
        core.update(rebased_backlinks(src, core, relocated))
    return core, receipt


def text_at(path):
    return path.read_bytes().decode('utf-8')


def line_ending(text, path):
    without_crlf = text.replace('\r\n', '')
    if '\r' in without_crlf or ('\r\n' in text and '\n' in without_crlf):
        raise ValueError(f'{path}: mixed or unsupported line endings')
    return '\r\n' if '\r\n' in text else '\n'


def read_layout_file(layout, path, receipt):
    target = layout / path
    if target.resolve() != target:
        raise ValueError(f'Cannot read layout file through a symbolic link: {path}')
    text = text_at(target)
    # Git may check out a uniformly LF file as CRLF on Windows.
    if path in receipt.get('lf_files', []) and '\n' not in text.replace('\r\n', ''):
        text = text.replace('\r\n', '\n')
    return text


def member_parts(member_dir):
    """Find the component and record files, including any not yet in the manifest."""
    refs = member_dir / 'references'
    paths = sorted(refs.glob('component-*.md'))
    paths.extend(refs / name for name in ('method-records.md', 'profile.md', 'sources.md'))
    paths.extend(sorted(path for path in refs.glob('*.md') if PART_FILE.fullmatch(path.name)
                        and path.name.startswith(('method-records-', 'anatomies'))))
    return [path for path in paths if path.is_file()]


def copy_ignores(folder, names):
    folder = Path(folder)
    return [name for name in names if forbidden(name) or forbidden(f'{folder.name}/{name}')]


def apply(src, manifest, out):
    src, out = src.resolve(), out.resolve()
    if out.exists() or src.is_relative_to(out) or out.is_relative_to(src):
        raise ValueError(f'Output must be a new directory separate from the source: {out}')
    files, receipt = build(src, manifest)
    expected = {'lf_files': receipt['lf_files'], **manifest['restore']}
    if 'reference_copy_owners' in receipt:
        expected.setdefault('reference_copy_owners', receipt['reference_copy_owners'])
    if receipt != expected:
        raise ValueError('Reconstruction metadata differs from the source. Run plan to review the changes.')
    manifest = {**manifest, 'restore': receipt}
    for path in files:
        original = src / path
        if path not in manifest['sources'] and original.exists():
            raise ValueError(f'New file already exists in source: {path}')
        if original.resolve() != original:
            raise ValueError(f'Cannot write layout file through a symbolic link: {path}')

    out.parent.mkdir(parents=True, exist_ok=True)
    staged = Path(mkdtemp(prefix='.sp2-stage-', dir=out.parent))
    shutil.copytree(src, staged, ignore=copy_ignores, symlinks=True, dirs_exist_ok=True)
    for path, contents in files.items():
        target = staged / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(contents.encode('utf-8'))
    (staged / 'layout.json').write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    staged.rename(out)
    count = sum(len(edits) for entries in receipt['rebased_links'].values() for edits in entries.values())
    print(f"Applied {manifest['layout']}: {len(files)} files, {count} rebased links")


def read_blocks(layout, manifest, parts, problems, *, strict, documents=None):
    receipt = manifest['restore']
    titles = {part['file']: part['title'] for part in manifest['parts']}
    payloads = {}
    for path, moves in parts.items():
        eol = receipt['eol'][path]
        try:
            text = documents[path] if documents is not None else read_layout_file(layout, path, receipt)
        except (FileNotFoundError, KeyError):
            problems.append(f'Missing part {path}')
            continue
        header = part_header(titles[path], manifest['layout'], moves, eol)
        legacy_header = part_header(titles[path], manifest['layout'], moves, eol, note='nothing reworded.')
        if text.startswith(legacy_header):
            header = legacy_header
        anchors = '|'.join(re.escape(move.anchor) for move in moves)
        pattern = re.compile(r'^<a id="(' + anchors + r')"></a>' + re.escape(eol * 2), re.M)
        matches = list(pattern.finditer(prose(text)))
        if not text.startswith(header):
            problems.append(f'{path}: part header differs')
        if [match[1] for match in matches] != [move.anchor for move in moves]:
            problems.append(f'{path}: part anchors differ')
        if not matches:
            continue
        if matches[0].start() != len(header):
            problems.append(f'{path}: unexpected text before the first part anchor')
        bounds = [match.start() for match in matches[1:]] + [len(text)]
        by_anchor = {move.anchor: move for move in moves}
        for index, (match, end) in enumerate(zip(matches, bounds)):
            move = by_anchor[match[1]]
            block = text[match.end():end]
            if index + 1 < len(matches):
                if not block.endswith(eol * 2):
                    problems.append(f'{path}#{move.anchor}: part separator differs')
                block = block.removesuffix(eol * 2)
            title = block_title(move, eol)
            if not block.startswith(title):
                problems.append(f'{path}#{move.anchor}: method heading differs')
            block = block.removeprefix(title)
            edits = receipt['rebased_links'].get(path, {}).get(move.anchor, [])
            if strict:
                block = undo_links(block, edits, f'{path}#{move.anchor}', problems)
            else:
                block = restore_live_links(block, edits, path, move.source)
            payloads[move] = block
    return payloads


def live_table(document, lines, eol):
    table = next(i for i, line in enumerate(lines) if line.startswith('|'))
    opening = eol.join(lines[:table + 2]) + eol
    pattern = re.escape(opening) + r'(?:\|[^\r\n]*\|' + re.escape(eol) + r')+' + re.escape(eol)
    matches = list(re.finditer('^' + pattern, prose(document), re.M))
    return document[matches[0].start():matches[0].end()] if len(matches) == 1 else ''


def is_routing(path, lines):
    return lines and ((path == SKILL and lines[0] == '## Parts Map')
                      or (path == PLAYBOOK and lines[0].startswith('| Component |')))


def remove_insertions(document, path, config, eol, problems, mapped, *, strict):
    for heading, lines in config.get('insertions', {}).items():
        routing = is_routing(path, lines)
        snippet = inserted(lines, eol)
        if routing and not strict:
            snippet = live_table(document, lines, eol)
        if not snippet or document.count(snippet) != 1:
            problems.append(f'{path}: missing, changed or duplicate insertion after {heading or "preamble"}')
            continue
        before, _, after = document.partition(snippet)
        document = before + after
        start, block = headings(document, config.get('prefixes', {})).get(heading, (-1, ''))
        if start + len(block) != len(before):
            problems.append(f'{path}: misplaced insertion after {heading or "preamble"}')
        if routing:
            for start, end in link_spans(snippet):
                url, target, _, _, _ = split_target(snippet[start:end])
                if target and not EXTERNAL.match(url):
                    mapped.add(resolve_path(path, unquote(target)))
    return document


def reassemble(layout, manifest, *, strict=False, refreshing=False):
    """Recover each source using only layout files and inverse-edit metadata."""
    layout = layout.resolve()
    receipt = manifest['restore']
    order = receipt['order']
    parts, owned, members, ranges = allocations(manifest, order)
    titles = {part['file']: part['title'] for part in manifest['parts']}
    problems, mapped = [], set()
    documents = None
    if receipt.get('splits'):
        documents = unsplit_files(layout, manifest, problems, strict=strict, refreshing=refreshing)
    elif any(part.get('continuations') for part in manifest['parts']):
        problems.append('Continuation files require split reconstruction metadata')
    if receipt.get('reference_copies'):
        if documents is None:
            documents = layout_documents(layout, manifest)
        strip_reference_copies(documents, receipt, problems, strict=strict, refreshing=refreshing)
    payloads = read_blocks(layout, manifest, parts, problems, strict=strict, documents=documents)
    if not strict:
        # Keep each moved run intact, splitting only where the original had intervening sections.
        members = defaultdict(list)
        for path, sequence in order.items():
            for move, run in groupby(sequence, key=lambda heading: owned.get((path, heading))):
                if move is not None:
                    members[move].append(next(run))
    recovered = {}
    for move, member_headings in members.items():
        if move not in payloads:
            continue
        chunks = headings(payloads[move], {}, only=None if strict else member_headings)
        if list(chunks)[1:] != member_headings or chunks[''][1]:
            problems.append(f'{move.file}#{move.anchor}: moved headings differ')
            if strict and len(member_headings) == 1:
                recovered[move.source, move.heading] = payloads[move]
                continue
        for heading in member_headings:
            if heading in chunks:
                recovered[move.source, heading] = chunks[heading][1]

    rebuilt = {}
    for path, config in manifest['sources'].items():
        eol = receipt['eol'][path]
        try:
            document = documents[path] if documents is not None else read_layout_file(layout, path, receipt)
        except (FileNotFoundError, KeyError):
            problems.append(f'Missing source in layout: {path}')
            rebuilt[path] = b''
            continue
        edits = receipt['rebased_links'].get(path, {}).get('', [])
        if strict:
            document = undo_links(document, edits, path, problems)
        document = remove_insertions(document, path, config, eol, problems, mapped, strict=strict)
        if not strict and edits:
            document = restore_live_links(document, edits, path, path)
        chunks = headings(document, config.get('prefixes', {}))
        sequence = front_order(order[path], config.get('front_order', []))
        expected = [heading for heading in sequence
                    if (path, heading) not in owned or owned[path, heading].heading == heading]
        sequence = list(chunks)[1:]
        known = set(expected)
        registered = [heading for heading in sequence if heading in known] if refreshing else sequence
        if registered != expected:
            problems.append(f'{path}: source headings differ from the expected layout order')
        additions = defaultdict(list)
        if refreshing:
            previous = ''
            for heading in sequence:
                if heading in known:
                    previous = heading
                else:
                    additions[previous].append(heading)

        restored = []
        for heading in ['', *order[path]]:
            block = chunks.get(heading, (0, ''))[1]
            move = owned.get((path, heading))
            if move is not None:
                fallback = block.splitlines(keepends=True)[0] if block else ''
                original = recovered.get((path, heading), fallback if heading == move.heading else '')
                if heading == move.heading:
                    line = pointer(move, titles[move.file], eol)
                    if move.keep_intro:
                        intro = block.removesuffix(line)
                        opening = INTRO_HEADING.match(intro)
                        part_opening = original
                        if not strict:
                            match = INTRO_HEADING.match(original)
                            part_opening = match[0] if match else ''
                        if intro == block or not opening or opening[0] != part_opening:
                            problems.append(f'{path}: introduction or pointer differs under {heading!r}')
                        original = intro + original[len(part_opening):]
                    else:
                        heading_line = original.splitlines(keepends=True)[0] if original else ''
                        if heading_line and not heading_line.endswith('\n'):
                            heading_line += eol
                        if block != heading_line + line:
                            problems.append(f'{path}: pointer differs under {heading!r}')
                block = original
            else:
                for item in ranges[path, heading]:
                    line = pointer(item, titles[item.file], eol)
                    if block.count(line) != 1:
                        problems.append(f'{path}: marker pointer differs under {heading!r}')
                    else:
                        block = block.replace(line, payloads.get(item, ''), 1)
            if heading in receipt['padding'].get(path, []):
                if not block.endswith(eol):
                    problems.append(f'{path}: missing separator after {heading!r}')
                block = block.removesuffix(eol)
            restored.append(block)
            restored.extend(chunks[new][1] for new in additions[heading])
        rebuilt[path] = ''.join(restored).encode('utf-8')
    required_parts = {part['file'] for part in manifest['parts']}
    if not strict:
        if receipt.get('splits'):
            # Count the routes in the files people actually read.
            mapped = physical_routes(layout, manifest, problems)
        continuations = [path for part in manifest['parts'] for path in part.get('continuations', [])]
        if len(set(continuations)) != len(continuations) or required_parts.intersection(continuations):
            problems.append('A continuation is registered more than once')
        required_parts.update(continuations)
        for path in member_parts(layout):
            relative = path.relative_to(layout).as_posix()
            if relative not in required_parts and not refreshing:
                problems.append(f'{relative}: layout part is not registered in layout.json')
        if not refreshing:
            for path in sorted(required_parts - mapped):
                problems.append(f'No Parts Map or component table link to {path}')
    return rebuilt, problems, len(required_parts)


def assembled(member_dir, manifest):
    files, problems, _ = reassemble(member_dir, manifest)
    if problems:
        raise ValueError('\n'.join(problems))
    try:
        exact, mismatches, _ = reassemble(member_dir, manifest, strict=True)
    except ValueError:
        return files
    if not mismatches:
        return exact
    return files


def logical_text(member_dir, relpath='SKILL.md'):
    """Read a member file as it would appear before splitting the layout."""
    member_dir = Path(member_dir).resolve()
    relpath = Path(relpath).as_posix()
    manifest_path = member_dir / 'layout.json'
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_bytes())
        if relpath in manifest['sources']:
            return assembled(member_dir, manifest)[relpath].decode('utf-8')
    return text_at(member_dir / relpath)


def assemble(member_dir, manifest, out):
    files = assembled(member_dir, manifest)
    if out is None:
        for path, contents in files.items():
            sys.stdout.buffer.write(f'--- {path} ---\n'.encode('utf-8') + contents + b'\n')
        return
    for path in files:
        if (out / path).exists():
            raise ValueError(f'Assembled output already exists: {out / path}')
    for path, contents in files.items():
        target = out / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(contents)


def first_difference(expected, actual):
    offset = next((i for i, pair in enumerate(zip(expected, actual)) if pair[0] != pair[1]),
                  min(len(expected), len(actual)))
    return f'first differing byte at offset {offset} (zero-based)'


def verify(src, layout, manifest):
    return verify_sources(layout, manifest, lambda path: (src / path).read_bytes())


def verify_sources(layout, manifest, original):
    rebuilt, problems, _ = reassemble(layout, manifest, strict=True)
    for path, restored in rebuilt.items():
        expected = original(path)
        original_hash, rebuilt_hash = sha256(expected).hexdigest(), sha256(restored).hexdigest()
        if restored != expected or rebuilt_hash != original_hash:
            problems.append(f'{path}: {first_difference(expected, restored)}')
        else:
            print(f'{path}: identical; source and rebuilt sha256={original_hash}')
    for problem in problems:
        print(problem, file=sys.stderr)
    return int(bool(problems))


def check(layout, manifest, *, links_before=None):
    _, problems, part_count = reassemble(layout, manifest)
    problems.extend(physical_link_problems(layout.resolve(), links_before))
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    count = sum(len(part['blocks']) for part in manifest['parts'])
    print(f"{part_count} parts mapped; {count} pointers resolve")
    return 0


class LayoutLinkChecker(check_links.Checker):
    def anchors(self, path):
        if forbidden(path.resolve().as_posix()):
            return set()
        return super().anchors(path)


def physical_markdown(layout):
    files = []
    for folder, dirs, names in layout.walk():
        dirs[:] = [name for name in dirs if not forbidden(name) and not name.startswith('.layout-update-')]
        for name in names:
            path = folder / name
            if (path.suffix.lower() in check_links.MD_SUFFIXES and not forbidden(name)
                    and not forbidden(path.resolve().as_posix()) and path.is_file()):
                files.append(path)
    return sorted(files)


def rebased_backlinks(member, managed, relocated):
    """Keep incoming links in other member documents pointed at the moved content."""
    files = {}
    if relocated:
        for path in physical_markdown(member):
            relative = path.relative_to(member).as_posix()
            if relative not in managed:
                text, edits = rebase_links(text_at(path), relative, relative, relocated)
                if edits:
                    files[relative] = text
    return files


def link_targets(layout, documents, definitions):
    checker = LayoutLinkChecker()
    for path, text in documents.items():
        inline = ((match, 1, '') for match in INLINE_LINK.finditer(CODE_SPAN.sub(blank, prose(text))))
        refs = ((match, 2, ' in reference definition') for match in definitions[path].values())
        for match, group, context in (*inline, *refs):
            target = text[slice(*match.span(group))]
            result = link_target(checker, path, target)
            if result:
                destination, anchor, reason = result
                yield path.relative_to(layout).as_posix(), target, destination, anchor, reason, context


def link_documents(layout):
    documents = {path: text_at(path) for path in physical_markdown(layout)}
    return documents, {path: reference_definitions(text) for path, text in documents.items()}


def missing_definitions(layout, documents, definitions):
    labels = {label for local in definitions.values() for label in local}
    for path, text in documents.items():
        relative = path.relative_to(layout).as_posix()
        if not link_excluded(relative):
            for label in sorted(set(reference_uses(text, labels, explicit=True)) - definitions[path].keys()):
                yield relative, label, label in labels


def link_excluded(relative):
    return any(fnmatch(relative, rule) or fnmatch('/' + relative, rule) for rule in check_links.DEFAULT_EXCLUDES)


def link_baseline(layout, relocated):
    documents, definitions = link_documents(layout)
    resolved = set()
    for _, _, destination, anchor, reason, _ in link_targets(layout, documents, definitions):
        if reason:
            continue
        resolved.add((destination, anchor))
        if destination.is_relative_to(layout):
            relative = destination.relative_to(layout).as_posix()
            moved = relocated.get((relative, anchor)) or relocated.get((relative, anchor.lower()))
            if moved:
                path, anchor = moved
                destination = layout / path
        resolved.add((destination, anchor))
    return resolved, {label for _, label, _ in missing_definitions(layout, documents, definitions)}


def physical_link_problems(layout, links_before):
    documents, definitions = link_documents(layout)
    problems = []
    ignored = {}
    for relative, target, destination, anchor, reason, context in link_targets(layout, documents, definitions):
        if not reason:
            continue
        message = f'{relative}: {target} ({reason}{context})'
        if links_before is not None:
            if (destination, anchor) in links_before[0]:
                problems.append(message)
            else:
                print(f'· {message}; no previously resolved link to this target')
            continue
        excluded = link_excluded(relative)
        if not excluded and reason == 'missing file' and destination not in ignored:
            ignored[destination] = subprocess.run(
                ['git', 'check-ignore', '-q', '--', str(destination)], cwd=layout,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            ).returncode == 0
        if excluded or reason.startswith(check_links.PENDING) or ignored.get(destination):
            print(f'· {message}')
        else:
            problems.append(message)
    for relative, label, defined in missing_definitions(layout, documents, definitions):
        message = f'{relative}: missing reference definition [{label}]'
        if links_before is not None and label in links_before[1]:
            print(f'· {message}; unresolved before the move')
        elif not defined:
            # No file of this member defines the label: two numbered citations in a row, such as [54][99], not a lost link.
            print(f'· {message}; not defined anywhere in this member')
        else:
            problems.append(message)
    return problems


def link_target(checker, path, target):
    url = target[1:-1].strip() if target.startswith('<') else target
    if not url or check_links.SCHEME_RE.match(url):
        return None
    filename, _, anchor = url.partition('#')
    filename = filename.split('?', 1)[0]
    anchor = unquote(anchor).removeprefix('user-content-')
    base = checker.repo_root(path) if filename.startswith('/') else path.parent
    candidates = [base / name.lstrip('/') for name in dict.fromkeys([unquote(filename), filename])]
    destination = next((item for item in candidates if item.exists()), None) if filename else path
    if destination is None:
        missing = candidates[0].resolve()
        pending = checker.pending_member(missing)
        return missing, anchor, f'{check_links.PENDING}: {pending} has no SKILL.md yet' if pending else 'missing file'
    destination = destination.resolve()
    if anchor and destination.is_file() and destination.suffix.lower() in check_links.MD_SUFFIXES:
        anchors = checker.anchors(destination)
        if anchor not in anchors and anchor.lower() not in anchors:
            return destination, anchor, 'missing anchor'
    return destination, anchor, None


def stats(layout, repo):
    paths = {'SKILL.md', *(path.relative_to(layout).as_posix() for path in member_parts(layout))}
    for folder, dirs, files in layout.walk():
        ignored = set(copy_ignores(folder, dirs))
        dirs[:] = [name for name in dirs if name not in ignored]
        for name in files:
            path = folder / name
            if path.suffix != '.md' or path.is_symlink() or forbidden(path.relative_to(layout).as_posix()):
                continue
            with path.open(encoding='utf-8') as file:
                header = file.readline() + file.readline().rstrip('\n')
            match = PART_NOTE.match(header)
            if match:
                paths.add(path.relative_to(layout).as_posix())
                paths.update(match[1].split(', '))

    result = {}
    for path in sorted(paths):
        if not markdown_path(path):
            raise ValueError(f'Invalid stats path: {path!r}')
        contents = text_at(layout / path)
        result[path] = {
            'lines': len(contents.splitlines()),
            'words': len(contents.split()),
            'characters': len(contents),
            'estimated_tokens': round(len(contents) / 2.55, 2),
        }
    words = subprocess.check_output(
        [sys.executable, '-B', repo / 'scripts/answer_standard.py', '--words', (layout / 'SKILL.md').resolve()],
        encoding='utf-8',
    )
    result['SKILL.md']['budget_words'] = int(words.split()[0])
    print(json.dumps(result, indent=2))


def status(member, max_words=MAX_WORDS, file_tokens=FILE_TOKENS, page_tokens=PAGE_TOKENS):
    files = {}
    manifest_path = member / 'layout.json'
    registered = None
    for path in [member / SKILL, member / PLAYBOOK, *member_parts(member)]:
        relative = path.relative_to(member).as_posix()
        if relative == PLAYBOOK and not path.is_file():
            continue
        contents = text_at(path)
        tokens = len(contents) / 2.55
        info = files[relative] = {'words': len(contents.split()), 'estimated_tokens': round(tokens, 2),
                                  'verdict': 'OK', 'severity': 'ok'}
        if relative == SKILL:
            words = info['budget_words'] = budget_words(contents)
            if words > max_words:
                action = ('move records out (references/skill-layout.md)' if manifest_path.exists()
                          else 'run `skill_layout.py migrate`')
                info.update(verdict=f'FULL: {action}', severity='error')
        elif relative != PLAYBOOK and tokens > min(file_tokens, page_tokens):
            threshold = page_tokens if tokens > page_tokens else file_tokens
            reason = ''
            if path.name in ('profile.md', 'sources.md'):
                reason = 'this file requires manual allocation'
            elif not manifest_path.is_file():
                reason = 'this member has no layout.json'
            else:
                if registered is None:
                    manifest = json.loads(manifest_path.read_bytes())
                    registered = {name for part in manifest['parts']
                                  for name in (part['file'], *part.get('continuations', []))}
                if relative not in registered:
                    reason = 'this file is absent from layout.json'
                else:
                    try:
                        split_at_entries(contents, 2)
                    except ValueError as error:
                        reason = str(error)
            if reason:
                action = f'{relative} exceeds {threshold} estimated tokens and needs allocation by a person ({reason})'
            else:
                trigger = min(file_tokens, page_tokens)
                override = f' --file-tokens {trigger}' if trigger != FILE_TOKENS else ''
                action = f'run `skill_layout.py split --file {relative}{override}`'
            info.update(verdict=f'SPLIT: {action}', severity='error' if tokens > page_tokens else 'warning')
    return files


def print_status(files, as_json):
    if as_json:
        print(json.dumps(files, ensure_ascii=False, indent=2))
    else:
        for path, info in files.items():
            budget = f", {info['budget_words']} budget words" if 'budget_words' in info else ''
            level = f" ({info['severity']})" if info['severity'] != 'ok' else ''
            print(f"{path}: {info['words']} words, {info['estimated_tokens']:.2f} estimated tokens"
                  f"{budget} | {info['verdict']}{level}")


def section_title(heading):
    text = heading.lstrip().lstrip('#').strip()
    return re.sub(r'[ \t]+#+[ \t]*$', '', text)


def slug(title):
    return re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')


def table_text(title):
    title = re.sub(r'\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])', r'\1', title)
    return title.replace('|', r'\|')


def part_row(part, entries, source):
    label = table_text(part['title']).replace('[', r'\[').replace(']', r'\]')
    target = posixpath.relpath(part['file'], posixpath.dirname(source) or '.')
    link = f'[{label}]({target})'
    opens = '; '.join(map(table_text, entries))
    return f'| {link} | {opens} |' if source == PLAYBOOK else f'| {opens} | {link} |'


def method_move(heading):
    method = re.match(r'Method (\d+)\b', section_title(heading))
    if method:
        return {'source': SKILL, 'heading': heading, 'anchor': f'method-{method[1]}',
                'start': r'^\*\*Evidence\*\*', 'end': r'^\*\*Steps\*\*'}


def section_groups(chunks):
    """Keep each level-two section together with its level-three entries."""
    groups = {}
    parent = None
    for heading in chunks:
        if level_two(heading):
            parent = heading
            groups[parent] = []
        elif parent is not None:
            groups[parent].append(heading)
    return groups


def playbook_parts(member, card_ids):
    playbook = text_at(member / PLAYBOOK)
    chunks = headings(playbook, {})
    groups = section_groups(chunks)
    symptom = next((h for h in groups if re.match(r'(?:\d+\.\s+)?symptoms?\b', section_title(h), re.I)), None)
    if symptom is None:
        raise ValueError(f'Cannot identify the symptom table in {PLAYBOOK}')
    config = {}
    anchor = '<a id="symptoms"></a>'
    if playbook[:chunks[symptom][0]].rstrip('\r\n').splitlines()[-1:] == [anchor]:
        config['prefixes'] = {symptom: anchor}
        symptom_link = 'symptoms'
        chunks = headings(playbook, config['prefixes'])
    else:
        symptom_link = anchor_positions(playbook)[chunks[symptom][0]]
    components = {}
    for heading, children in groups.items():
        if heading == symptom:
            break
        match = re.fullmatch(r'(\d+)\.\s+(.+)', section_title(heading))
        if not match:
            continue
        title = match[2]
        name = slug(title) or f'section-{match[1]}'
        file = f'references/component-{name}.md'
        if file in components:
            raise ValueError(f'Cannot make a unique component filename for {heading!r}')
        move = {'source': PLAYBOOK, 'heading': heading, 'anchor': name}
        part = {'file': file, 'title': title, 'blocks': [move]}
        entries = [heading, *children]
        section = ''.join(chunks[key][1] for key in entries)
        components[file] = (part, list(map(section_title, entries)), card_ids(section))
        print(f'{heading} -> {file}')
    how_to = next((h for h in groups if section_title(h).lower() == 'how to use this playbook'), '')
    return config, components, how_to, symptom_link


def member_card_citations(member):
    # check_citations also uses the layout reader for its logical skill audit.
    from check_citations import Member, SLUG_RE, blank_code, cites_in

    inventory = Member(member.parent, {'slug': member.name})
    keys = defaultdict(set)
    ledger = member / 'references/research/09-evidence-ledger.md'
    if ledger.is_file():
        card_column = key_column = None
        for line in check_links.prose_lines(text_at(ledger)):
            if not line.startswith('|'):
                card_column = key_column = None
                continue
            cells = [cell.strip(' `') for cell in re.split(r'(?<!\\)\|', line.strip('|'))]
            column_names = [cell.casefold() for cell in cells]
            header = next((i for i, name in enumerate(column_names) if name in ('card', 'card id')), None)
            if header is not None:
                card_column = header
                key_column = next((i for i, name in enumerate(column_names)
                                   if name == 'key' or name.endswith(' key')), None)
                continue
            if key_column is None or len(cells) <= max(card_column, key_column):
                continue
            key = cells[key_column]
            card = next(cites_in(cells[card_column], inventory.letters), None)
            if card and re.match(r'[\w-]+', key) and key.casefold() != 'no key':
                canonical = inventory.canonical(card[1])
                if canonical in inventory.cards:
                    keys[key].add(canonical)

    def card_ids(text):
        ids = set()
        for line in check_links.prose_lines(text):
            line = blank_code(line)
            for match in re.finditer(r'(?<!\\)\[([^\[\]\n]+)\]', line):
                owner = inventory.slug
                for segment in match[1].split(';'):
                    heading = SLUG_RE.match(segment)
                    if heading:
                        owner = heading['slug']
                        segment = segment[heading.end():]
                    if owner != inventory.slug:
                        continue
                    citations = list(cites_in(segment, inventory.letters))
                    if citations and re.fullmatch(r'\s*(?:cards?\s+)?', segment[:citations[0][0].start()]):
                        for _, cid, _, _, _ in citations:
                            canonical = inventory.canonical(cid)
                            if canonical in inventory.cards:
                                ids.add(canonical)
                    key = re.split(r'\s*,?\s+pp?\.\s', segment.strip(), maxsplit=1)[0]
                    ids.update(keys.get(key, ()))
        return ids

    return card_ids


def propose(member):
    """Make a reproducible draft and explain how each entry was assigned."""
    if (member / 'layout.json').exists():
        raise ValueError('This member already has layout.json')
    manifest = {'layout': 'TB', 'sources': {SKILL: {}}, 'parts': []}
    skill_config = manifest['sources'][SKILL]
    skill = text_at(member / SKILL)
    chunks = headings(skill, {})
    groups = section_groups(chunks)
    recognized = {}
    for heading in groups:
        title = section_title(heading)
        name = HEADING_ALIASES.get(title, title)
        if name not in KIT_SECTIONS:
            print(f'Unknown heading, kept in SKILL.md: {heading}')
            continue
        if name in recognized:
            raise ValueError(f'Multiple headings match {name!r}')
        recognized[name] = heading
        if name != title:
            print(f'Heading alias: {title} -> {name}')
    answer = recognized.get('Answer Standard')
    if answer:
        previous = skill[:chunks[answer][0]].rstrip('\r\n').splitlines()[-1:]
        if previous and previous[0].startswith('<!-- answer-standard:begin'):
            skill_config['prefixes'] = {answer: '<!-- answer-standard:begin'}
    fronts = [recognized[name] for name in FRONT_SECTIONS if name in recognized]
    skill_config['front_order'] = fronts
    print(f"Front order: {', '.join(['Parts Map', *map(section_title, fronts)])}, then source order")

    has_playbook = (member / PLAYBOOK).is_file()
    components = {}
    if has_playbook:
        card_ids = member_card_citations(member)
        play_config, components, how_to, symptom_link = playbook_parts(member, card_ids)
        manifest['sources'][PLAYBOOK] = play_config
    parts = manifest['parts']
    entries = {}
    for file, (part, titles, _) in components.items():
        parts.append(part)
        entries[file] = titles

    more_anatomies = []
    for index, heading in enumerate(groups.get(recognized.get('Signature Work Anatomy'), []), 1):
        move = {'source': SKILL, 'heading': heading, 'anchor': f'anatomy-{index}'}
        if has_playbook:
            ids = card_ids(chunks[heading][1])
            counts = {file: len(ids & cards) for file, (_, _, cards) in components.items()}
            best = max(counts.values(), default=0)
            winners = [file for file, count in counts.items() if count == best]
            overlaps = ', '.join(f'{components[file][0]["title"]}={count}' for file, count in counts.items())
            if best and len(winners) == 1:
                file = winners[0]
                components[file][0]['blocks'].append(move)
                entries[file].append(section_title(heading))
                print(f'{heading} -> {file} ({overlaps})')
            else:
                reason = 'tie' if best else 'zero overlap'
                print(f'{heading} -> SKILL.md ({reason}; {overlaps or "no components"})')
        elif index <= 2:
            print(f'{heading} -> SKILL.md (one of the first two anatomies)')
        else:
            more_anatomies.append(move)

    def add_part(name, title, blocks, titles):
        if not blocks:
            return
        file = f'references/{name}.md'
        parts.append({'file': file, 'title': title, 'blocks': blocks})
        entries[file] = titles
        for move in blocks:
            print(f'{move["heading"]}{" Evidence" if "start" in move else ""} -> {file}'
                  f'{" (intro kept in SKILL.md)" if move.get("keep_intro") else ""}')

    add_part('anatomies', 'Signature Work Anatomies', more_anatomies,
             [section_title(move['heading']) for move in more_anatomies])
    profile = [recognized[name] for name in PROFILE_SECTIONS if name in recognized]
    add_part('profile', 'Research Trajectory, Academic Lineage and Mentor Voice',
             [{'source': SKILL, 'heading': heading, 'anchor': slug(section_title(heading))}
              for heading in profile],
             [section_title(item) for heading in profile for item in [heading, *groups[heading]]])
    sources = recognized.get('Sources (Appendix)')
    if sources and groups[sources]:
        block = chunks[sources][1]
        introduced = block[INTRO_HEADING.match(block).end():].strip() and block.endswith(line_ending(skill, SKILL) * 2)
        add_part('sources', 'Sources', [{'source': SKILL, 'heading': sources, 'anchor': 'sources',
                                         **({'keep_intro': True} if introduced else {})}],
                 list(map(section_title, [sources, *groups[sources]])))
    elif sources:
        print(f'{sources} -> SKILL.md (no source subsections after the intro)')
    methods = []
    for heading in groups.get(recognized.get('Core Research Methods'), []):
        move = method_move(heading)
        if move is None:
            continue
        try:
            marker_range(chunks[heading][1], Move(file='references/method-records.md', **move))
        except ValueError:
            print(f'{heading} -> SKILL.md (expected one ordered Evidence and Steps marker pair)')
        else:
            methods.append(move)
    add_part('method-records', 'Method Records', methods, [section_title(move['heading']) for move in methods])

    if components:
        play_config['insertions'] = {
            how_to: ['| Component | What it holds |', '|---|---|',
                     *(part_row(part, titles, PLAYBOOK) for part, titles, _ in components.values())],
        }
    intro = PARTS_INTRO
    if not components:
        intro = (intro.replace('What he built and measured is kept once, in full, in one file per solver component.',
                               'Evidence records, profile and sources are kept in the files below.')
                 .replace('the component file it belongs to', 'the file in the matching Parts Map row'))
    how_to_use = recognized.get('How to Use')
    how_to_text = ''.join(chunks[heading][1] for heading in [how_to_use, *groups.get(how_to_use, [])]
                         if heading is not None)
    if not re.search(r'\bclosed files\b', prose(how_to_text), re.I):
        intro = intro.removesuffix(' Follow the Closed files rules in How to Use.')
    rows = [part_row(part, entries[part['file']], SKILL) for part in parts]
    if has_playbook:
        rows.append('| A symptom you cannot place, how the performance work is organised, or what did not work. '
                    f'| [Playbook index]({PLAYBOOK}#{symptom_link}) |')
    anchors = anchor_positions(skill)
    boundary = []
    for name in ('Honest Boundary', 'Activation Rules'):
        if name in recognized:
            anchor = quote(anchors[chunks[recognized[name]][0]])
            boundary.append(f'[{name}](#{anchor})' + (' hand-offs' if name == 'Activation Rules' else ''))
    rows.append('| A question outside his record. | '
                + (' and the '.join(boundary) + ' first.' if boundary else 'Consult the team for routing.') + ' |')
    if 'Parts Map' in recognized:
        raise ValueError('Review the existing Parts Map before proposing a layout')
    skill_config['insertions'] = {'': ['## Parts Map', '', intro, '', '| Open when | Read |', '|---|---|', *rows]}
    _, manifest['restore'] = build(member, manifest)
    return manifest


def manifest_bytes(manifest):
    return (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def update_member(member, files, validate):
    """Replace only the managed files and put the originals back on failure."""
    changed = {}
    for path, contents in files.items():
        target = member / path
        if target.resolve() != target:
            raise ValueError(f'Cannot write layout file through a symbolic link: {path}')
        if not target.exists() or target.read_bytes() != contents:
            changed[target] = contents
    with TemporaryDirectory(prefix='.layout-update-', dir=member) as temporary:
        temporary = Path(temporary)
        stages = {}
        for index, (target, contents) in enumerate(changed.items()):
            staged = temporary / f'new-{index}'
            staged.write_bytes(contents)
            if target.exists():
                shutil.copymode(target, staged)
            stages[target] = (staged, temporary / f'old-{index}')
        created_dirs = []
        installed = []
        backups = {}
        try:
            for target, (staged, backup) in stages.items():
                for folder in reversed(target.parents):
                    if folder.is_relative_to(member) and not folder.exists():
                        folder.mkdir()
                        created_dirs.append(folder)
                if target.exists():
                    target.rename(backup)
                    backups[target] = backup
                staged.rename(target)
                installed.append(target)
            validate()
        except BaseException:
            for target in reversed(installed):
                target.unlink()
            for target, backup in backups.items():
                backup.rename(target)
            for folder in reversed(created_dirs):
                folder.rmdir()
            raise


def git_originals(member, paths):
    git = subprocess.run(['git', 'rev-parse', '--show-prefix'], cwd=member, capture_output=True)
    if git.returncode == 0:
        prefix = git.stdout.decode('utf-8').rstrip('\r\n')
        return {path: subprocess.check_output(['git', 'show', f'HEAD:{prefix}{path}'], cwd=member)
                for path in paths}
    if b'not a git repository' not in git.stderr:
        raise ValueError(git.stderr.decode('utf-8', errors='replace').strip())
    return None


def build_migration(member, manifest, originals, relocated):
    physical, physical_receipt = build(member, manifest, update_backlinks=True, link_moves=relocated)
    parts = {part['file'] for part in manifest['parts']}
    checkout_crlf = set()
    if originals:
        backlinks = physical.keys() - manifest['sources'].keys() - parts
        expected_files = originals | git_originals(member, backlinks) if backlinks else originals
        for path, expected in expected_files.items():
            working = (member / path).read_bytes()
            if working == expected:
                continue
            if b'\r' not in expected and working.replace(b'\r\n', b'\n') == expected:
                if path in originals:
                    checkout_crlf.add(path)
            else:
                raise ValueError(f'{path}: uncommitted source differs from git HEAD')
    if not checkout_crlf:
        return physical, physical_receipt
    # Git can check out LF blobs as CRLF. Reconstruct the Git bytes while
    # keeping the physical checkout convention of the source files.
    with TemporaryDirectory(prefix='layout-migrate-') as temporary:
        source = Path(temporary).resolve()
        for path in manifest['sources']:
            target = source / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(originals[path] if path in checkout_crlf else (member / path).read_bytes())
        files, receipt = build(source, manifest)
    for path in files:
        text = physical[path]
        line_ending(text, path)
        if text != files[path] and (path not in receipt['lf_files'] or text.replace('\r\n', '\n') != files[path]):
            raise ValueError(f'{path}: cannot preserve checkout line endings and reconstruct git HEAD')
    return physical, receipt


def migrate(member, manifest_path, no_verify):
    if (member / 'layout.json').exists():
        raise ValueError('This member already has layout.json')
    draft = member / 'layout.json.draft'
    if manifest_path is None and draft.is_file():
        manifest_path = draft
    manifest = json.loads(manifest_path.read_bytes()) if manifest_path else propose(member)
    for path in manifest['sources']:
        if not markdown_path(path) or (member / path).resolve() != member / path:
            raise ValueError(f'Invalid source path: {path!r}')
    originals = None if no_verify else git_originals(member, manifest['sources'])
    expected = {path: (member / path).read_bytes() for path in manifest['sources']} if originals is None else originals
    relocated = {}
    files, manifest['restore'] = build_migration(member, manifest, originals, relocated)
    links_before = link_baseline(member, relocated)
    for path in (part['file'] for part in manifest['parts']):
        if (member / path).exists():
            raise ValueError(f'New file already exists in source: {path}')

    def validate():
        if no_verify:
            print('Skipped HEAD verification (--no-verify).')
        elif originals is None:
            print('Skipped HEAD verification (member is outside a git repository).')
        if verify_sources(member, manifest, expected.__getitem__):
            raise ValueError('Source verification failed. Restored the member folder.')
        if check(member, manifest, links_before=links_before):
            raise ValueError('Layout check failed. Restored the member folder.')

    files = {path: contents.encode('utf-8') for path, contents in files.items()}
    files['layout.json'] = manifest_bytes(manifest)
    update_member(member, files, validate)
    print(f"Migrated {member}: {len(manifest['parts'])} parts")


def balanced_cuts(lengths, count):
    """Minimize size variance, keeping consecutive entries together."""
    totals = [0]
    for length in lengths:
        totals.append(totals[-1] + length)
    choices = {0: (0, ())}
    for group in range(1, count + 1):
        choices = {
            end: min((cost + (totals[end] - totals[start]) ** 2, (*cuts, start))
                     for start, (cost, cuts) in choices.items() if start < end)
            for end in range(group, len(totals))
        }
    return (*choices[len(lengths)][1], len(lengths))


def layout_documents(member, manifest):
    paths = dict.fromkeys(manifest['sources'])
    for part in manifest['parts']:
        paths.update(dict.fromkeys([part['file'], *part.get('continuations', [])]))
    for path in paths:
        if not markdown_path(path):
            raise ValueError(f'Invalid layout file: {path!r}')
    return {path: read_layout_file(member, path, manifest['restore']) for path in paths}


def physical_routes(member, manifest, problems):
    mapped = set()
    for path, config in manifest['sources'].items():
        eol = manifest['restore']['eol'][path]
        for lines in config.get('insertions', {}).values():
            if not is_routing(path, lines):
                continue
            snippet = live_table(read_layout_file(member, path, manifest['restore']), lines, eol)
            if not snippet:
                problems.append(f'{path}: missing, changed or duplicate routing table')
            for start, end in link_spans(snippet):
                url, target, _, _, _ = split_target(snippet[start:end])
                if target and not EXTERNAL.match(url):
                    mapped.add(resolve_path(path, unquote(target)))
    return mapped


def unsplit_files(member, manifest, problems, *, strict, refreshing=False):
    """Recover the text of the original layout files from their current pages."""
    files = layout_documents(member, manifest)
    for operation in reversed(manifest['restore']['splits']):
        strip_reference_copies(files, operation, problems, strict=strict, refreshing=refreshing)
        for path, edits in operation['links'].items():
            mismatches = []
            text = undo_links(files[path], edits, path, mismatches)
            if not mismatches or strict:
                files[path] = text
                problems.extend(mismatches)
            else:
                files[path] = restore_live_links(files[path], edits, path, path)
        for path, (before, after) in operation['routing'].items():
            eol = manifest['restore']['eol'][path]
            snippet = inserted(after, eol) if strict else live_table(files[path], after, eol)
            if not snippet or files[path].count(snippet) != 1:
                problems.append(f'{path}: missing, changed or duplicate split routing table')
            else:
                files[path] = files[path].replace(snippet, inserted(before, eol), 1)
        first, *rest = operation['files']
        files[first] += ''.join(files.pop(path) for path in rest)
    base = {*manifest['sources'], *(part['file'] for part in manifest['parts'])}
    for path in sorted(files.keys() - base):
        problems.append(f'{path}: continuation has no split reconstruction record')
    return files


def entry_offsets(text):
    visible = prose(text)
    entries = []
    for match in HEADING.finditer(visible):
        if len(match[1]) != 3:
            continue
        start = match.start()
        # A standalone anchor directly above an entry travels with it.
        anchor = re.search(r'^<a (?:id|name)="[^"\r\n]+"></a>\r?\n(?:[ \t]*\r?\n)*\Z',
                           visible[:start], re.M)
        entries.append((text[match.start():match.end()], anchor.start() if anchor else start))
    return entries


def split_at_entries(text, count):
    entries = entry_offsets(text)
    if count > len(entries):
        raise ValueError(f'Not enough level-three entry boundaries for {count} files')
    offsets = [0, *(offset for _, offset in entries[1:]), len(text)]
    cuts = balanced_cuts([b - a for a, b in zip(offsets, offsets[1:])], count)
    return [offsets[index] for index in cuts]


def table_targets(line, source):
    for start, end in link_spans(line):
        url, target, _, _, _ = split_target(line[start:end])
        if target and not EXTERNAL.match(url):
            yield resolve_path(source, unquote(target))


def opening(row, source):
    """The cell of a routing row that says when to open the file."""
    return re.split(r'(?<!\\)\|', row)[2 if source == PLAYBOOK else 1].strip()


def split_routing(files, manifest, path, pages, saved_rows):
    changed = {}
    for source, config in manifest['sources'].items():
        if source == PLAYBOOK and not PurePosixPath(path).name.startswith('component-'):
            continue
        eol = manifest['restore']['eol'][source]
        for lines in config.get('insertions', {}).values():
            if not is_routing(source, lines):
                continue
            snippet = live_table(files[source], lines, eol)
            before = snippet.splitlines()[:-1]
            after = before.copy()
            rows = [saved_rows.get((source, part['file'])) or part_row(part, titles, source)
                    for part, titles in pages]
            for index, line in enumerate(before):
                if set(table_targets(line, source)) == {path}:
                    # What someone wrote by hand still says when to open the file. The titles say which half.
                    whole = part_row(pages[0][0], [title for _, titles in pages for title in titles], source)
                    written = opening(line, source).removesuffix(opening(whole, source)).rstrip('; ')
                    if written and (source, path) not in saved_rows:
                        titles = opening(rows[0], source)
                        rows[0] = rows[0].replace(titles, f'{written}; {titles}', 1)
                    after[index:index + 1] = rows
                    break
            else:
                after.extend(rows)
            files[source] = files[source].replace(snippet, inserted(after, eol), 1)
            changed[source] = [before, after]
    return changed


def paginate(files, manifest, part, paths, offsets, *, saved_rows=None):
    path = paths[0]
    text = files[path]
    originals_by_file = files.copy()
    continuations = part.setdefault('continuations', [])
    originals = anchor_positions(text)
    relocated = {}
    pages = []
    for new_path, start, end in zip(paths, offsets, offsets[1:]):
        section = files[new_path] = text[start:end]
        for position, anchor in anchor_positions(section).items():
            if position + start in originals:
                old_anchor = originals[position + start]
                if (path, old_anchor) != (new_path, anchor):
                    relocated[path, old_anchor] = (new_path, anchor)
        suffix = new_path.removeprefix(part['file'].removesuffix('.md')).removesuffix('.md').lstrip('-')
        title = f"{part['title']} (part {suffix})" if suffix else part['title']
        titles = [section_title(match[0]) for match in HEADING.finditer(prose(section)) if len(match[1]) in (2, 3)]
        pages.append(({'file': new_path, 'title': title}, titles))
    operation = {'files': paths, 'routing': split_routing(files, manifest, path, pages, saved_rows or {}), 'links': {}}
    origins = {}
    eols = {}
    for relative, contents in files.items():
        source = path if relative in paths else relative
        origins[relative] = [(source, contents)]
        eols[relative] = line_ending(originals_by_file[source], source)
        files[relative], edits = rebase_links(contents, source, relative, relocated)
        if edits:
            operation['links'][relative] = edits
    complete_references(files, origins, originals_by_file, relocated, eols, operation)

    receipt = manifest['restore']
    receipt.setdefault('splits', []).append(operation)
    lf_files = receipt.get('lf_files', [])
    if path in lf_files:
        if '\r\n' in text:
            lf_files.remove(path)
        else:
            lf_files.extend(paths[1:])
    index = 0 if path == part['file'] else continuations.index(path) + 1
    continuations[index:index] = paths[1:]
    return pages, relocated


def registered_part(manifest, path):
    part = next((part for part in manifest['parts']
                 if path == part['file'] or path in part.get('continuations', [])), None)
    if part is None:
        raise ValueError(f'{path} is not in layout.json')
    return part


def encoded_layout(member, files, manifest, *, new_from=None):
    output = {}
    for path, contents in files.items():
        existing = member / path
        if not existing.is_file() and new_from:
            existing = member / new_from
        if (path in manifest['restore'].get('lf_files', []) and existing.is_file()
                and line_ending(text_at(existing), path) == '\r\n'):
            contents = contents.replace('\n', '\r\n')
        output[path] = contents.encode('utf-8')
    return output


def split(member, path, count, file_tokens):
    name = PurePosixPath(path).name
    if (not markdown_path(path) or path != f'references/{name}' or not PART_FILE.fullmatch(name)
            or name in ('profile.md', 'sources.md')):
        raise ValueError('Choose a component, method-records or anatomies file under references/')
    if count is not None and count < 2:
        raise ValueError('A split requires at least two parts')
    manifest = json.loads((member / 'layout.json').read_bytes())
    part = registered_part(manifest, path)
    files = layout_documents(member, manifest)
    if count is None and len(text_at(member / path)) / 2.55 <= file_tokens:
        print(f'{path} is within {file_tokens} estimated tokens.')
        return
    original = assembled(member, manifest)
    count = count or 2
    offsets = split_at_entries(files[path], count)
    stem = path.removesuffix('.md')
    paths = [path]
    number = 2
    while len(paths) < count:
        other = f'{stem}-{number}.md'
        number += 1
        if other in part.get('continuations', []):
            continue
        if (member / other).exists():
            raise ValueError(f'Split file already exists: {other}')
        paths.append(other)
    pages, relocated = paginate(files, manifest, part, paths, offsets)
    links_before = link_baseline(member, relocated)

    def validate():
        if check(member, manifest, links_before=links_before):
            raise ValueError('Split layout check failed. Restored the member folder.')
        if assembled(member, manifest) != original:
            raise ValueError('Split changed the assembled text. Restored the member folder.')

    output = encoded_layout(member, files, manifest, new_from=path)
    output.update({path: text.encode('utf-8') for path, text in rebased_backlinks(member, files, relocated).items()})
    output['layout.json'] = manifest_bytes(manifest)
    update_member(member, output, validate)
    for page, titles in pages:
        print(f"{page['file']}: {', '.join(titles)}")


def ensure(member, reserve, max_words, file_tokens, page_tokens):
    """Make room before an edit is written, so that nothing has to be shortened to fit it."""
    if not re.search(r'^type: research-craft\s*$', text_at(member / SKILL), re.M):
        raise ValueError(f'{member.name} is not a researcher skill. The allocation rules do not fit it; '
                         'a person has to decide what moves out (references/skill-layout.md)')

    def size():
        return status(member, max_words, file_tokens, page_tokens)

    changed = False
    if size()[SKILL]['budget_words'] + reserve > max_words and not (member / 'layout.json').exists():
        migrate(member, None, False)
        changed = True
    if (member / 'layout.json').exists():
        # A page can still be over the limit after one split, so look again until nothing splittable is left.
        while True:
            full = [path for path, info in size().items()
                    if path != SKILL and info['severity'] != 'ok' and 'needs allocation by a person' not in info['verdict']]
            if not full:
                break
            split(member, full[0], None, min(file_tokens, page_tokens))
            changed = True
    files = size()
    room = max_words - files[SKILL]['budget_words']
    print(f"{member.name}: {'moved verbatim; ' if changed else ''}room for {room} budget words in {SKILL}")
    left = [f"{path}: {info['verdict']}" for path, info in files.items() if path != SKILL and info['severity'] != 'ok']
    if room < reserve:
        left.insert(0, f'{SKILL}: {reserve} words wanted, room for {room}. The layout has moved what it can move by rule. '
                       'Allocate another section by hand (references/skill-layout.md).')
    for line in left:
        print(line)
    return int(room < reserve or any(info['severity'] == 'error' for info in files.values()))


def register_methods(logical, manifest):
    chunks = headings(logical, {})
    groups = section_groups(chunks)
    core = next((heading for heading in groups if section_title(heading) == 'Core Research Methods'), None)
    records = 'references/method-records.md'
    part = next((part for part in manifest['parts'] if part['file'] == records), None)
    known = {block['heading'] for entry in manifest['parts'] for block in entry['blocks']
             if block['source'] == SKILL and 'start' in block}
    for heading in groups.get(core, []):
        move = method_move(heading)
        if move is None or heading in known:
            continue
        body = chunks[heading][1]
        if not re.search(r'^\*\*Evidence\*\*', prose(body), re.M):
            continue
        marker_range(body, Move(file=records, **move))
        if part is None:
            part = {'file': records, 'title': 'Method Records', 'blocks': []}
            manifest['parts'].append(part)
        part['blocks'].append(move)


def register_routes(manifest, current, continuations):
    saved_rows = {}
    for source in (SKILL, PLAYBOOK):
        if source not in manifest['sources']:
            continue
        config = manifest['sources'][source]
        insertions = config.setdefault('insertions', {})
        routes = next(((key, lines) for key, lines in insertions.items() if is_routing(source, lines)), None)
        parts = [part for part in manifest['parts']
                 if source == SKILL or PurePosixPath(part['file']).name.startswith('component-')]
        if routes:
            key, lines = routes
            eol = manifest['restore']['eol'][source]
            table = live_table(current[source], lines, eol)
            if not table:
                raise ValueError(f'{source}: missing, changed or duplicate routing table')
            lines = table.splitlines()[:-1]
        elif source == PLAYBOOK and parts:
            key = next((heading for heading in manifest['restore']['order'][source]
                        if section_title(heading).lower() == 'how to use this playbook'), '')
            lines = ['| Component | What it holds |', '|---|---|']
        else:
            continue
        base = []
        for line in lines:
            targets = set(table_targets(line, source))
            if len(targets) == 1:
                target = next(iter(targets))
                if (source, target) not in saved_rows:
                    saved_rows[source, target] = line
                    if target in continuations:
                        continue
            base.append(line)
        for part in parts:
            path = part['file']
            if (source, path) in saved_rows:
                continue
            if path in current:
                text = current[path]
                titles = [section_title(heading) for heading in headings(text, {}) if heading]
            else:
                titles = [section_title(block['heading']) for block in part['blocks']]
            base.append(part_row(part, titles or [part['title']], source))
        insertions[key] = base
    return saved_rows


def refresh(member):
    """Register physical edits and prove the rebuilt layout preserves them."""
    manifest = json.loads((member / 'layout.json').read_bytes())
    logical, problems, _ = reassemble(member, manifest, refreshing=True)
    if problems:
        raise ValueError('\n'.join(problems))
    current = layout_documents(member, manifest)
    splits = manifest['restore'].get('splits', [])
    continuations = {path for part in manifest['parts'] for path in part.pop('continuations', [])}
    for file in member_parts(member):
        path = file.relative_to(member).as_posix()
        if path in current:
            continue
        if not markdown_path(path) or file.resolve() != file:
            raise ValueError(f'Invalid new part: {path!r}')
        contents = current[path] = text_at(file)
        title = re.match(r'^# [^\r\n]+', contents)
        title = section_title(title[0]) if title else file.stem.replace('-', ' ').title()
        manifest['sources'][path] = {}
        manifest['parts'].append({'file': path, 'title': title, 'blocks': [], 'standalone': True})
        logical[path] = contents.encode('utf-8')
    register_methods(logical[SKILL].decode('utf-8'), manifest)
    rows = register_routes(manifest, current, continuations)

    relocated = {}
    with TemporaryDirectory(prefix='layout-refresh-') as temporary:
        source = Path(temporary).resolve()
        for path, contents in logical.items():
            target = source / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(contents)
        files, manifest['restore'] = build(source, manifest, link_moves=relocated)

    for operation in splits:
        paths = operation['files']
        first = paths[0]
        offsets = dict(entry_offsets(files[first]))
        cuts = [0]
        for path in paths[1:]:
            entries = entry_offsets(current[path])
            cut = offsets.get(entries[0][0]) if entries else None
            if cut is None or cut <= cuts[-1]:
                raise ValueError(f'{path}: cannot preserve the existing split boundary')
            cuts.append(cut)
        part = registered_part(manifest, first)
        _, moved = paginate(files, manifest, part, paths, [*cuts, len(files[first])], saved_rows=rows)
        relocated = {key: moved.get(value, value) for key, value in relocated.items()} | moved

    def validate():
        if verify_sources(member, manifest, logical.__getitem__):
            raise ValueError('Refresh changed the assembled text. Restored the member folder.')
        if check(member, manifest):
            raise ValueError('Refresh layout check failed. Restored the member folder.')

    output = encoded_layout(member, files, manifest, new_from=SKILL)
    output.update({path: text.encode('utf-8') for path, text in rebased_backlinks(member, files, relocated).items()})
    output['layout.json'] = manifest_bytes(manifest)
    update_member(member, output, validate)


def nonnegative_int(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError('expected a nonnegative integer')
    return number


def main():
    for stream in (sys.stdout, sys.stderr):      # headings hold characters that a Windows console code page lacks
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('plan', 'apply', 'verify', 'stats', 'check', 'assemble'):
        sub = commands.add_parser(command, help='Print reconstruction metadata' if command == 'plan' else None)
        if command != 'stats':
            sub.add_argument('--manifest', type=Path, required=command in ('plan', 'apply'))
        if command in ('plan', 'apply', 'verify'):
            sub.add_argument('--src', type=Path, required=True)
        if command in ('verify', 'stats'):
            sub.add_argument('--layout', type=Path, required=True)
        if command in ('check', 'assemble'):
            sub.add_argument('--member', '--layout', dest='layout', type=Path, required=True)
        if command in ('apply', 'assemble'):
            sub.add_argument('--out', type=Path, required=command == 'apply')
        if command == 'stats':
            sub.add_argument('--repo', type=Path, required=True)
    for command in ('status', 'ensure', 'propose', 'migrate', 'split', 'refresh'):
        sub = commands.add_parser(command, help='Make room for an edit before writing it' if command == 'ensure' else None)
        sub.add_argument('--member', type=Path, required=True)
        if command in ('status', 'ensure', 'split'):
            sub.add_argument('--file-tokens', type=nonnegative_int, default=FILE_TOKENS)
        if command in ('status', 'ensure'):
            sub.add_argument('--max-words', type=nonnegative_int, default=MAX_WORDS)
            sub.add_argument('--page-tokens', type=nonnegative_int, default=PAGE_TOKENS)
        if command == 'status':
            sub.add_argument('--json', action='store_true')
        elif command == 'ensure':
            sub.add_argument('--reserve', type=nonnegative_int, default=400,
                             help='Budget words the edit may add to SKILL.md (default 400)')
        elif command == 'propose':
            sub.add_argument('--out', type=Path)
        elif command == 'migrate':
            sub.add_argument('--manifest', type=Path)
            sub.add_argument('--no-verify', action='store_true')
        elif command == 'split':
            sub.add_argument('--file', required=True)
            sub.add_argument('--parts', type=nonnegative_int)
    args = parser.parse_args()
    try:
        if args.command == 'status':
            files = status(args.member.resolve(), args.max_words, args.file_tokens, args.page_tokens)
            print_status(files, args.json)
            return int(any(info['severity'] == 'error' for info in files.values()))
        if args.command == 'ensure':
            return ensure(args.member.resolve(), args.reserve, args.max_words, args.file_tokens, args.page_tokens)
        if args.command == 'propose':
            member = args.member.resolve()
            out = args.out or member / 'layout.json.draft'
            if 'layout.json' in (out.name.lower(), out.resolve().name.lower()):
                raise ValueError('Write a draft manifest with a name other than layout.json')
            out.write_bytes(manifest_bytes(propose(member)))
            print(f'Wrote draft manifest: {out}')
            return 0
        if args.command == 'migrate':
            migrate(args.member.resolve(), args.manifest, args.no_verify)
            return 0
        if args.command == 'split':
            split(args.member.resolve(), args.file, args.parts, args.file_tokens)
            return 0
        if args.command == 'refresh':
            refresh(args.member.resolve())
            return 0
        if args.command == 'stats':
            stats(args.layout, args.repo)
            return 0
        manifest_path = args.manifest or args.layout / 'layout.json'
        manifest = json.loads(manifest_path.read_bytes())
        if args.command == 'plan':
            _, receipt = build(args.src.resolve(), manifest)
            print(json.dumps(receipt, ensure_ascii=False, indent=2))
        elif args.command == 'apply':
            apply(args.src, manifest, args.out)
        elif args.command == 'verify':
            return verify(args.src, args.layout, manifest)
        elif args.command == 'assemble':
            assemble(args.layout, manifest, args.out)
        else:
            return check(args.layout, manifest)
        return 0
    except (OSError, ValueError, KeyError, re.error, subprocess.SubprocessError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
