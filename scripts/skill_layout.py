#!/usr/bin/env python3
"""Move Markdown blocks into parts and reconstruct the originals from the layout."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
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
from tempfile import mkdtemp
from urllib.parse import quote, unquote


HEADING = re.compile(r'^ {0,3}(#{1,6})[ \t]+([^\r\n]+)', re.M)
INTRO_HEADING = re.compile(r'^[^\r\n]+(?:\r?\n)+')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})')
COMMENT = re.compile(r'<!--.*?-->', re.S)
CODE_SPAN = re.compile(r'(`+)(?!`).*?(?<!`)\1(?!`)')
DESTINATION = r'(<[^<>\r\n]*>|(?:[^()\s]|\([^()\s]*\))+)'
INLINE_LINK = re.compile(
    r'(?<!\\)\]\([ \t]*' + DESTINATION
    + r'''(?:[ \t]+(?:"[^"\r\n]*"|'[^'\r\n]*'|\([^\r\n)]*\)))?[ \t]*\)'''
)
REFERENCE_LINK = re.compile(r'^ {0,3}\[[^\]\r\n]+\]:[ \t]*' + DESTINATION, re.M)
EXTERNAL = re.compile(r'^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|/)')
HTML_ANCHOR = re.compile(r'''<[a-zA-Z][\w-]*\b[^>\r\n]*?\s(?:id|name)\s*=\s*["']([^"']+)["']''', re.I)
ANCHOR_NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
PART_NOTE = re.compile(
    r'^# [^\r\n]+\r?\nMoved verbatim from (.+?) \([^\r\n]+\); '
    r'(?:later edits are in the git history|nothing reworded)\.$'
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
            or 'private' in parts or ('papers', 'txt') in zip(parts, parts[1:]))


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
    for part in manifest['parts']:
        path, title = part['file'], part['title']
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
    matches = [*INLINE_LINK.finditer(masked), *REFERENCE_LINK.finditer(masked)]
    return sorted({match.span(1) for match in matches})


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
    url = target[1:-1] if target.startswith('<') else target
    path_and_query, hash_mark, anchor = url.partition('#')
    path, question, query = path_and_query.partition('?')
    return url, path, question + query, hash_mark, anchor


def resolve_path(source, target):
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), target)) if target else source


def rebase_target(target, source, destination, relocated):
    url, path, query, hash_mark, anchor = split_target(target)
    if not url or EXTERNAL.match(url):
        return target
    original_file = resolve_path(source, path)
    moved = relocated.get((unquote(original_file), unquote(anchor))) if hash_mark else None
    if moved:
        target_file, new_anchor = moved
        if new_anchor != unquote(anchor):
            anchor = quote(new_anchor)
    else:
        if source == destination or (path and posixpath.dirname(source) == posixpath.dirname(destination)):
            return target
        target_file = original_file
    if target_file == destination and not path.endswith('/'):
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


def build(src, manifest):
    """Render the files and describe the inverse edits, without writing either."""
    documents = {}
    sections = {}
    eols = {}
    for path, config in manifest['sources'].items():
        if not markdown_path(path) or (src / path).resolve() != src / path:
            raise ValueError(f'Invalid source path: {path!r}')
        documents[path] = text_at(src / path)
        eol_match = re.search(r'\r?\n', documents[path])
        eols[path] = eol_match[0] if eol_match else '\n'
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

    records = {}
    for path, moves in parts.items():
        for move in moves:
            payloads[move], edits = rebase_links(payloads[move], move.source, path, relocated)
            if edits:
                records.setdefault(path, {})[move.anchor] = edits
        core[path], _ = render_part(titles[path], manifest['layout'], moves, payloads, eols[path])
    for path in documents:
        core[path], edits = rebase_links(core[path], path, path, relocated)
        if edits:
            records[path] = {'': edits}
    return core, {
        'order': order,
        'eol': eols,
        'padding': padding,
        'rebased_links': records,
        'lf_files': [path for path, contents in core.items() if '\r' not in contents],
    }


def text_at(path):
    return path.read_bytes().decode('utf-8')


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
    return [path for path in paths if path.is_file()]


def copy_ignores(folder, names):
    folder = Path(folder)
    return [name for name in names if forbidden(name) or forbidden(f'{folder.name}/{name}')]


def apply(src, manifest, out):
    src, out = src.resolve(), out.resolve()
    if out.exists() or src.is_relative_to(out) or out.is_relative_to(src):
        raise ValueError(f'Output must be a new directory separate from the source: {out}')
    files, receipt = build(src, manifest)
    if receipt != {'lf_files': receipt['lf_files'], **manifest['restore']}:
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


def read_blocks(layout, manifest, parts, problems, *, strict):
    receipt = manifest['restore']
    titles = {part['file']: part['title'] for part in manifest['parts']}
    payloads = {}
    for path, moves in parts.items():
        eol = receipt['eol'][path]
        try:
            text = read_layout_file(layout, path, receipt)
        except FileNotFoundError:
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


def remove_insertions(document, path, config, eol, problems, mapped, *, strict):
    for heading, lines in config.get('insertions', {}).items():
        routing = lines and (
            (path == 'SKILL.md' and lines[0] == '## Parts Map')
            or (path == 'references/solver-developer-playbook.md' and lines[0].startswith('| Component |'))
        )
        snippet = inserted(lines, eol)
        if routing and not strict:
            table = next(i for i, line in enumerate(lines) if line.startswith('|'))
            opening = eol.join(lines[:table + 2]) + eol
            pattern = re.escape(opening) + r'(?:\|[^\r\n]*\|' + re.escape(eol) + r')+' + re.escape(eol)
            matches = list(re.finditer('^' + pattern, prose(document), re.M))
            snippet = document[matches[0].start():matches[0].end()] if len(matches) == 1 else ''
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


def reassemble(layout, manifest, *, strict=False):
    """Recover each source using only layout files and inverse-edit metadata."""
    layout = layout.resolve()
    receipt = manifest['restore']
    order = receipt['order']
    parts, owned, members, ranges = allocations(manifest, order)
    titles = {part['file']: part['title'] for part in manifest['parts']}
    problems, mapped = [], set()
    payloads = read_blocks(layout, manifest, parts, problems, strict=strict)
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
            document = read_layout_file(layout, path, receipt)
        except FileNotFoundError:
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
        if list(chunks)[1:] != expected:
            problems.append(f'{path}: source headings differ from the expected layout order')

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
        rebuilt[path] = ''.join(restored).encode('utf-8')
    required_parts = set(parts)
    if not strict:
        required_parts.update(path.relative_to(layout).as_posix() for path in member_parts(layout))
        for path in sorted(required_parts - mapped):
            problems.append(f'No Parts Map or component table link to {path}')
    return rebuilt, problems, len(required_parts)


def assembled(member_dir, manifest):
    files, problems, _ = reassemble(member_dir, manifest)
    if problems:
        raise ValueError('\n'.join(problems))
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
    rebuilt, problems, _ = reassemble(layout, manifest, strict=True)
    for path, restored in rebuilt.items():
        expected = (src / path).read_bytes()
        original_hash, rebuilt_hash = sha256(expected).hexdigest(), sha256(restored).hexdigest()
        if restored != expected or rebuilt_hash != original_hash:
            problems.append(f'{path}: {first_difference(expected, restored)}')
        else:
            print(f'{path}: identical; source and rebuilt sha256={original_hash}')
    for problem in problems:
        print(problem, file=sys.stderr)
    return int(bool(problems))


def check(layout, manifest):
    _, problems, part_count = reassemble(layout, manifest)
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    count = sum(len(part['blocks']) for part in manifest['parts'])
    print(f"{part_count} parts mapped; {count} pointers resolve")
    return 0


def stats(layout, repo):
    paths = {'SKILL.md'}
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


def main():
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
    args = parser.parse_args()
    try:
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
