#!/usr/bin/env python3
"""
研究Skill的「声明 → 证据」抽样审计（claim audit；研究Skill · 深读档的内容级闸门，补 check_citations.py 查不到的那一层）。

check_citations.py 只能证明一条引用指向真实存在、确实读过、页码在范围内的卡片；它证明不了 SKILL.md 那句话是卡片
真正支持的（「真论文 + 编造内容」正是此前团队 skill 胡说的机制）。本脚本把声明和它所引的卡片配成对，交给两位
零上下文的审计 agent 各自独立判定蕴含关系，判定不同的条目交第三位裁决，再写成报告。三步：

  --sample   从 SKILL.md（或 --files 指定的文件）里抽 N 条带「卡片 ID + 页码」的声明。每条声明 = 该引用之前的那个
             分句（同一行里上一条引用之后的文字；太短时补上整行开头的上下文）。连同所引卡片的全文
             （cards/<批次>.md 里该作品的那张卡片、批次文件开头的意图与页码对应说明、digest 的 read_level 和 quotes、
             INDEX.md 的页数）写成一个审计包（JSON）+ 审计简报（包里的 "brief"）。
             审计 agent 只读这个包：不读 SKILL.md、不读调研笔记、不上网、不用自己的领域知识补证据
             （SkillLens，arXiv 2605.23899：LLM 自评 skill 质量准确率 46.4%，答题者与评分者必须是两个 agent）。
             --since <提交>：只从相对那个提交新增或改了措辞 / 页码的声明里抽（T4 增量用：不让旧正文稀释抽样）；
             比较的是 --files 全部文件的声明并集，所以原样从 SKILL.md 搬进 09 的声明不算新的。
  --disputes 校验两位（或更多）审计员的判定，列出判定不同的条目；有分歧时写裁决包（只含分歧条目，带各审计员的判定与理由）。
  --report   校验各审计员的判定与裁决人的裁决，合并（一致 → 那个判定；分歧 → 裁决），写进
             <成员>/references/research/10-claim-audit.md（追加一节，不覆盖历史），并按合并后的判定给退出码。
             判定与裁决的格式、校验规则见 audit_verdicts.py。

判定（每条声明一个）:
  supported     卡片在所引页码 / 维度上写了这件事，声明没有超出卡片
  partial       卡片有关联内容，但声明比卡片更强、更具体、更一般，或把卡片标为 variant / contradiction 的内容当成了 evidence
  unsupported   卡片没有这个内容，或内容相反
  uncheckable   卡片没覆盖所引页码或主题（例如摘要级卡片、页码对应不上），无法判断

verdicts JSON 的格式（每位审计员各写一份；标签由操作者给，两位不能相同）:
  {"auditor": "<标签，如 A · 模型名>", "packet_id": "<包里的 packet_id>", "date": "YYYY-MM-DD",
   "verdicts": [{"k": 1, "verdict": "supported", "reason": "一句话：卡片哪里写了 / 哪里不一致"}, …]}

规则（2026-11-29 定）：至少两位审计员，各自独立判同一个包；判定不同的每一条交第三位裁决人（不是审计员、也不是写稿的
agent），以裁决为准。
退出码（--report）：判定文件不合格（缺判、多判、重复、值不对、标签缺失或相同、packet_id 不符、分歧没有裁决）→ 2，
报告不写；合并后 unsupported > 0 → 1；否则 0（partial 要人看一眼，报告里单列）。--disputes：不合格 → 2；否则 0。
样本量：默认 20 条（每位成员 SKILL.md 约 300–500 条带页码引用，20 条是抽查不是普查；想严就 --n 40）。
抽样可复现：同一 --seed 同一文件抽到同一批；每个作品最多 --per-id 条（默认 2），让样本覆盖更多卡片。

用法:
    python3 audit_claims.py <成员目录> --sample --out <包.json> [--n 20] [--seed 1] [--per-id 2] [--files SKILL.md,…]
                                       [--since <提交>]
    python3 audit_claims.py <成员目录> --disputes <A.json> <B.json> --packet <包.json> --out <裁决包.json>
    python3 audit_claims.py <成员目录> --report <A.json> <B.json> [--adjudicator <C.json>] --packet <包.json> [--date YYYY-MM-DD]
    python3 audit_claims.py <成员目录> --sample --out <包.json> --list        # 只看抽到了哪些声明
示例:
    S=${TMPDIR:-/tmp}/dfo-team-scratch
    python3 scripts/audit_claims.py product/dfo-team/katya-scheinberg --sample --n 20 --seed 1 --out $S/audit-katya-scheinberg.json
    # → 两个新 agent 各自只拿这个包（标签 A、B），分别写 $S/verdicts-A-katya-scheinberg.json、$S/verdicts-B-katya-scheinberg.json
    python3 scripts/audit_claims.py product/dfo-team/katya-scheinberg --disputes $S/verdicts-A-katya-scheinberg.json \
        $S/verdicts-B-katya-scheinberg.json --packet $S/audit-katya-scheinberg.json --out $S/adjudicate-katya-scheinberg.json
    # → 有分歧：第三个新 agent 只拿裁决包（标签 C），写 $S/adjudicator-katya-scheinberg.json
    python3 scripts/audit_claims.py product/dfo-team/katya-scheinberg --report $S/verdicts-A-katya-scheinberg.json \
        $S/verdicts-B-katya-scheinberg.json --adjudicator $S/adjudicator-katya-scheinberg.json --packet $S/audit-katya-scheinberg.json
"""

from __future__ import annotations

import argparse
import datetime
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_citations import CITE_RE, DOI_PREFIX_RE, Member, heading_at, page_numbers  # noqa: E402
from check_links import prose_lines  # noqa: E402
import audit_verdicts as av  # noqa: E402  判定的校验与合并（两位审计员 + 分歧裁决），与 distill_audit.py 共用

VERDICTS = av.VERDICTS
REPORT_REL = Path("references/research/10-claim-audit.md")
CARD_CAP = 60000  # 卡片全文上限（字符）；超过才截，并在 item["card"]["truncated"] 标出
CARD_HEAD_RE = re.compile(r"^###\s+(?P<id>[A-Z]\d{3,4})\b", re.M)

BRIEF = """You are an AUDITOR in an independent check of a research-craft skill (nuwa research-team kit).
Another agent wrote the skill; you did not. At least one other auditor judges the same packet separately; do not look
for or coordinate with them. You see only this packet. Rules:
- Do not open the skill, its research notes, the paper texts or the web, and do not use your own knowledge of the
  researcher or the field to supply evidence. The question is only: does the CITED CARD support the CLAIM?
- For each item, read `claim` (one sentence or clause from the skill), the citation (`cite.id`, `cite.pages`) and the
  evidence: `card.text` (the paper card an earlier reader wrote from the full text, with page numbers in its own
  parentheses), `card.batch_header` (how the card's page numbers map to the file), `card.read_level`,
  `card.pages_in_index` (length of the file that was read) and `card.quotes` (verbatim quotes, verified).
- Verdicts: supported = the card says this, at or near the cited pages, and the claim does not go beyond the card;
  partial = related content is there but the claim is stronger, more specific or more general than the card, or the
  card marks it as a variant/contradiction while the claim presents it as evidence; unsupported = the card does not
  contain it or says the opposite; uncheckable = the card does not cover the cited pages or topic (e.g. an
  abstract-level card), so you cannot tell.
- Be strict about numbers, constants, attributions (who said it) and page positions; be tolerant of paraphrase.
- Write one JSON file: {"auditor": "<the auditor label you were given>", "packet_id": "<packet_id from this packet>",
  "date": "<today>",
  "verdicts": [{"k": <item k>, "verdict": "<one of the four>", "reason": "<one sentence: where the card says it, or what differs>"}]}
  with exactly one entry per item, in order. Nothing else."""


TALK_RULE = """- A talk (a recording; its id starts with T) is cited by time instead: `cite.times` (M:SS) against the times its card
  gives from the transcript; "pages" below then means those times.
"""


def brief_for(items: list[dict]) -> str:
    """审计说明：包里有带时间的演讲引用时才加一条演讲的说法（没有时与以前逐字相同）。"""
    if not any(i.get("cite", {}).get("times") for i in items):
        return BRIEF
    return BRIEF.replace("- Verdicts:", TALK_RULE + "- Verdicts:", 1)


def claims_in(text: str, mem: Member, rel: str) -> list[dict]:
    prose = prose_lines(text)
    heads = heading_at(prose)
    out = []
    for no, line in enumerate(prose, 1):
        prev = 0
        for m in CITE_RE.finditer(line):
            cid = m.group("id")
            if cid[0] not in mem.letters or DOI_PREFIX_RE.search(line[max(0, m.start() - 24):m.start()]):
                continue
            spec = m.group("pages") or m.group("zh") or ""
            times = m.group("times") or ""  # 演讲（T 编号）按时间引
            if not spec and not times:
                prev = m.end()
                continue
            clause = line[prev:m.start()].strip(" ;,[(（")
            clause = re.sub(r"\[?cards?\s*$", "", clause).strip(" ;,[(")
            if len(clause) < 40:
                lead = re.sub(r"\s+", " ", line[:m.start()]).strip()
                clause = (lead[-280:] if len(lead) > 280 else lead).strip(" ;,[(")
            out.append({"file": rel, "line": no, "section": heads[no - 1], "claim": clause,
                        "cite": {"id": cid, "pages": spec, "tr": bool(re.search(r"\bTR\b", m.group("gap") or "")),
                                 **({"times": times} if times else {})},
                        "line_text": line.strip()})
            prev = m.end()
    return out


def batch_round(bid: str) -> int:
    """批次名里的读卡轮次：c01、s03、a01 是第 1 轮；c2-01、s4-01、a2-03 是第 2、4、2 轮。"""
    m = re.match(r"^[a-z]+(\d+)-\d+$", bid)
    return int(m.group(1)) if m else 1


def card_text(mem: Member, cid: str) -> dict:
    """这位成员读得最深的那张卡片的全文（cards/<批次>.md 里 ### <ID> 到下一张卡片），加批次文件开头。
    同一作品有几张同样深的卡片时取轮次最晚的那张（重读：OCR 或换版本之后的卡片取代旧卡片）。"""
    rec = mem.cards.get(cid)
    if not rec:
        return {"found": False}
    cards_dir = mem.dir / "references/research/cards"
    best = None
    for b in sorted(rec["batches"], key=lambda x: (batch_round(x), x)):
        md = cards_dir / f"{b}.md"
        if not md.exists():
            continue
        t = md.read_text(encoding="utf-8")
        heads = list(CARD_HEAD_RE.finditer(t))
        for k, h in enumerate(heads):
            if h.group("id") != cid:
                continue
            end = heads[k + 1].start() if k + 1 < len(heads) else len(t)
            body = t[h.start():end].strip()
            header = t[:heads[0].start()].strip() if heads else ""
            lv = ""
            dj = cards_dir / f"{b}.digest.json"
            quotes = []
            try:
                for c in json.loads(dj.read_text(encoding="utf-8")):
                    if str(c.get("id")) == cid:
                        lv = str(c.get("read_level") or "")
                        quotes = c.get("quotes") or []
            except (OSError, json.JSONDecodeError):
                pass
            # 整张卡片都给审计 agent（core 卡片常有 10–15k 字符；截短会把 D8 / 方法关联切掉，判定就不可靠）
            cand = {"found": True, "batch": b, "read_level": lv, "batch_header": header[:1500], "text": body[:CARD_CAP],
                    "truncated": len(body) > CARD_CAP, "quotes": quotes, "pages_in_index": mem.pages_of(cid)}
            if best is None or lv == rec["best"] or best["read_level"] != rec["best"]:
                best = cand
    return best or {"found": False}


def claim_key(c: dict) -> tuple[str, str, str]:
    """一条声明的身份：规整后的分句 + 卡片 ID + 页码（行号和所在文件不算：原样搬动的声明不是新声明）。"""
    words = re.sub(r"\s+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c["claim"])).strip().casefold()
    pages = re.sub(r"\s+", "", c["cite"]["pages"] or c["cite"].get("times", "")).replace("–", "-").replace("—", "-")
    return words, c["cite"]["id"], pages


def where(cite: dict, tr: bool = True) -> str:
    """报告里引用的位置：论文 "pp. 3–5"（tr 时读的是报告版写 "TR pp. …"），演讲 "at 12:34"。"""
    if cite.get("times"):
        return f"at {cite['times']}"
    return f"{'TR ' if tr and cite.get('tr') else ''}pp. {cite['pages']}"


def old_claim_keys(mem: Member, files: list[str], since: str) -> tuple[set, str]:
    """--since：那个提交里 --files 各文件的声明（并集）；文件当时不存在 → 没有旧声明。返回 (键集合, 短提交号)。"""
    rc = subprocess.run(["git", "-C", str(mem.dir), "rev-parse", "--short", f"{since}^{{commit}}"],
                        capture_output=True, text=True, encoding="utf-8")
    if rc.returncode != 0:
        print(f"❌ --since {since}: not a commit in this repository ({rc.stderr.strip()})", file=sys.stderr)
        sys.exit(2)
    short = rc.stdout.strip()
    keys = set()
    for f in files:
        r = subprocess.run(["git", "-C", str(mem.dir), "show", f"{short}:./{f}"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode == 0:
            keys |= {claim_key(c) for c in claims_in(r.stdout, mem, f)}
    return keys, short


def sample(mem: Member, files: list[str], n: int, seed: int, per_id: int, since_keys: set | None = None):
    pool = []
    for f in files:
        p = mem.dir / f
        if p.exists():
            pool += claims_in(p.read_text(encoding="utf-8"), mem, f)
    if since_keys is not None:
        pool = [c for c in pool if claim_key(c) not in since_keys]
    by_file = {f: sum(1 for c in pool if c["file"] == f) for f in files}
    rng = random.Random(seed)
    rng.shuffle(pool)
    picked, used = [], {}
    for c in pool:
        cid = c["cite"]["id"]
        if used.get(cid, 0) >= per_id:
            continue
        used[cid] = used.get(cid, 0) + 1
        picked.append(c)
        if len(picked) >= n:
            break
    picked.sort(key=lambda c: (c["file"], c["line"]))
    for k, c in enumerate(picked, 1):
        c["k"] = k
        c["card"] = card_text(mem, c["cite"]["id"])
    return picked, len(pool), by_file


def write_report(mem: Member, packet: dict, merged: dict, date: str) -> tuple[Path, dict]:
    items = {int(i["k"]): i for i in packet["items"]}
    vs = merged["by_k"]
    counts = av.counts(merged)
    rows = []
    for k in sorted(items):
        it = items[k]
        r = vs[k]
        verdict, reason = r["verdict"], r["reason"].replace("|", "\\|").replace("\n", " ")
        # 声明里的 markdown 链接只留文字：锚点在报告文件里不存在，会被 check_links.py 判成断链
        claim = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", it["claim"]).replace("|", "\\|")
        rows.append(f"| {k} | {it['file']}:{it['line']} | {claim[:160]}{'…' if len(claim) > 160 else ''} "
                    f"| {it['cite']['id']} {where(it['cite'])} "
                    f"| {it['card'].get('read_level') or '?'} | {av.votes_cell(r)} | **{verdict}** | {reason[:220]} |")
    since = (f", only claims new or changed since {packet['since']}: "
             + ", ".join(f"{f} {c}" for f, c in packet.get("pool_by_file", {}).items())) if packet.get("since") else ""
    head = (f"\n## Audit {date} · {packet['n']} claims sampled from {', '.join(packet['files'])} "
            f"(seed {packet['seed']}, pool {packet['pool']} page-cited claims{since})\n\n"
            + av.header_lines(merged, packet["n"]) +
            f"- Final: supported {counts['supported']} · partial {counts['partial']} · unsupported {counts['unsupported']} · "
            f"uncheckable {counts['uncheckable']}\n"
            f"- Evidence layer: the paper cards (`references/research/cards/`), whose quotes passed `verify_card_quotes.py`; "
            f"the paper texts themselves were not shown to the auditors or the adjudicator.\n"
            f"- Gate: unsupported must be 0 before delivery; each partial is listed for a human look.\n\n"
            "| k | where | claim (clause before the citation) | cited | card level | auditors | final | reason |\n"
            "|---|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    acts = [f"- k={k}: {items[k]['file']}:{items[k]['line']} [{items[k]['cite']['id']} {where(items[k]['cite'], tr=False)}] — {vs[k]['reason']}"
            for k in sorted(items) if vs[k]["verdict"] in ("unsupported", "partial")]
    if acts:
        head += "\n**To act on** (unsupported: correct the claim or the citation; partial: narrow the claim or add the card that supports it):\n\n" + "\n".join(acts) + "\n"
    path = mem.dir / REPORT_REL
    if not path.exists():
        path.write_text(f"# {mem.name} · Claim-to-evidence audit\n\n"
                        "> Sampled claims from the skill, each checked by zero-context auditors against the paper card it cites "
                        "(`scripts/audit_claims.py`; protocol in `references/claim-audit.md`). Sections are appended per audit; "
                        "nothing is rewritten.\n", encoding="utf-8")
    with path.open("a", encoding="utf-8") as fh:
        fh.write(head)
    return path, counts


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description="研究Skill「声明→证据」抽样审计：抽声明配卡片成审计包；把零上下文审计的判定写成报告",
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("member_dir", help="成员目录（含 SKILL.md 和 references/research/cards/）")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--sample", action="store_true", help="抽样并写审计包")
    g.add_argument("--report", nargs="+", metavar="VERDICTS_JSON", help="由至少两位审计员的判定（加分歧的裁决）写报告")
    g.add_argument("--disputes", nargs="+", metavar="VERDICTS_JSON", help="校验各审计员的判定、列出分歧，写裁决包（--out）")
    ap.add_argument("--adjudicator", help="--report：裁决人的判定文件（审计员有分歧时必须给）")
    ap.add_argument("--out", help="--sample：审计包的输出路径（JSON）；--disputes：裁决包的输出路径")
    ap.add_argument("--packet", help="--report / --disputes：对应的审计包（--sample 写的那个 JSON）")
    ap.add_argument("--since", help="--sample：只抽相对这个提交新增或改了的声明（T4 增量审计）")
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--per-id", type=int, default=2, help="每个作品最多抽几条（默认 2）")
    ap.add_argument("--files", default="SKILL.md", help="抽样的文件，相对成员目录，逗号分隔（默认 SKILL.md）")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--list", action="store_true", help="--sample：打印抽到的声明")
    a = ap.parse_args()

    sk = Path(a.member_dir)
    if not (sk / "SKILL.md").exists():
        print(f"❌ {sk}: no SKILL.md", file=sys.stderr)
        sys.exit(2)
    team = sk.parent
    cfg = json.loads((team / "team.json").read_text(encoding="utf-8")) if (team / "team.json").exists() else {}
    m = next((x for x in cfg.get("members", []) if x.get("slug") == sk.name), {"slug": sk.name, "name": sk.name})
    mem = Member(team, m)
    if not mem.deep:
        print(f"❌ {sk}: no paper cards (base tier): there is no card layer to audit claims against", file=sys.stderr)
        sys.exit(2)

    if a.sample:
        if not a.out:
            ap.error("--sample needs --out <packet.json>")
        files = [f.strip() for f in a.files.split(",") if f.strip()]
        since_keys, since = old_claim_keys(mem, files, a.since) if a.since else (None, "")
        items, pool, by_file = sample(mem, files, a.n, a.seed, a.per_id, since_keys)
        nocard = [i["k"] for i in items if not i["card"].get("found")]
        packet = {"member": mem.slug, "name": mem.name, "team": cfg.get("team", team.name), "date": a.date,
                  "files": files, "n": len(items), "seed": a.seed, "per_id": a.per_id, "pool": pool,
                  "pool_by_file": by_file, **({"since": since} if since else {}),
                  "packet_id": av.packet_id(items), "brief": brief_for(items), "items": items}
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(packet, ensure_ascii=False, indent=1), encoding="utf-8")
        if a.list:
            for i in items:
                print(f"{i['k']:>3}. {i['file']}:{i['line']} [{i['cite']['id']} {where(i['cite'], tr=False)}] "
                      f"({i['card'].get('read_level') or 'no card'}) {i['claim'][:140]}")
        print(f"✅ packet: {out} · {len(items)} claims (pool {pool}"
              + (f", new or changed since {since}: " + ", ".join(f"{f} {c}" for f, c in by_file.items()) if since else "")
              + f") from {', '.join(files)} · seed {a.seed} · packet_id {packet['packet_id']}"
              + (f" · ⚠ {len(nocard)} item(s) cite a work without a card: k = {nocard}" if nocard else ""))
        if not items:
            print("❌ nothing to sample" + (f": no page-cited claim is new or changed since {since}" if since else ""))
            sys.exit(2)
        print("Next: give TWO fresh agents, separately, only this packet path (each reads packet['brief'] and packet['items'])"
              " and a label each (A, B); neither wrote the skill. Each writes its own verdicts JSON. Then: "
              f"python3 scripts/audit_claims.py {sk} --disputes <A.json> <B.json> --packet {out} --out <adjudication.json>")
        sys.exit(0)

    ppath = Path(a.packet) if a.packet else None
    if not ppath or not ppath.exists():
        print(f"❌ packet not found: {ppath} (give --packet <the packet --sample wrote>)", file=sys.stderr)
        sys.exit(2)
    packet = json.loads(ppath.read_text(encoding="utf-8"))
    if packet.get("member") != mem.slug:
        print(f"❌ packet is for {packet.get('member')}, not {mem.slug}", file=sys.stderr)
        sys.exit(2)
    if a.disputes:
        sys.exit(av.cli_disputes(packet, a.disputes, a.out, "audit_claims.py", str(sk), str(ppath)))
    try:
        merged = av.merge(packet, av.load_auditors(a.report, packet), a.adjudicator)
    except av.VerdictError as e:
        for x in e.problems:
            print(f"  ✗ {x}")
        print(f"❌ verdicts not usable: {len(e.problems)} problem(s); no report written")
        sys.exit(2)
    path, counts = write_report(mem, packet, merged, a.date)
    bad = counts["unsupported"]
    print(f"{'❌' if bad else '✅'} {path}: supported {counts['supported']} · partial {counts['partial']} · "
          f"unsupported {counts['unsupported']} · uncheckable {counts['uncheckable']} (of {packet['n']}; "
          f"{len(merged['auditors'])} auditors, {len(merged['disputed'])} adjudicated)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
