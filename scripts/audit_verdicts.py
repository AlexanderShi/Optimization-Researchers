#!/usr/bin/env python3
"""
抽审判定的校验与合并（audit_claims.py 与 distill_audit.py 共用；不单独运行）。

规则（2026-11-29 用户定）：每次抽审至少两位审计员，各自独立、只读同一个审计包；结论不同的每一条交给第三位
裁决人，以裁决为准。写稿的 agent、各位审计员和裁决人是不同的 agent（脚本只能查标签互不相同，独立性靠调度方保证）。

判定文件（审计员写）:
  {"auditor": "<操作者给的标签，如 A · 模型名>", "packet_id": "<包里的 packet_id>", "date": "YYYY-MM-DD",
   "verdicts": [{"k": 1, "verdict": "supported", "reason": "一句话"}, …]}       每个 k 恰好一条
裁决文件（裁决人写，只含分歧条目）:
  {"adjudicator": "<标签>", "packet_id": "…", "date": "…", "verdicts": [{"k": 3, "verdict": "partial", "reason": "…"}, …]}

校验不过（缺判、多判、重复、判定值不对、reason 为空、标签缺失或重复、packet_id 不符、分歧没有裁决）一律退出码 2，
报告一个字也不写：缺判不能再当作「没有 unsupported」放行。
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

VERDICTS = ("supported", "partial", "unsupported", "uncheckable")
MIN_AUDITORS = 2

ADJUDICATOR_BRIEF = """You are the ADJUDICATOR of a claim audit. Two or more auditors, each working alone from the same packet,
gave DIFFERENT verdicts on the items below. You did not write the skill and you are not one of the auditors.
- Use only this packet. Each item is exactly what the auditors saw (the claim, the citation and the evidence), plus
  `auditor_verdicts`: each auditor's label, verdict and reason. `auditor_brief` is the brief they followed; its
  definitions of supported / partial / unsupported / uncheckable are the ones you apply.
- Do not open the skill, its notes, the source texts or the web, and do not use your own knowledge of the researcher or
  the field to supply evidence.
- Decide every item yourself from the evidence. An auditor's reason is a lead to check, not a vote. If the evidence
  does not settle it, take the stricter verdict (unsupported is stricter than partial, partial than uncheckable,
  uncheckable than supported).
- Write one JSON file: {"adjudicator": "<the label you were given>", "packet_id": "<packet_id from this packet>",
  "date": "<today>", "verdicts": [{"k": <item k>, "verdict": "<one of the four>", "reason": "<one sentence: what the
  evidence shows, and which auditor's reading it confirms>"}]} with exactly one entry per item here. Nothing else."""


class VerdictError(Exception):
    """判定文件不合格：调用方打印每一条，退出码 2。"""

    def __init__(self, problems: list[str]):
        super().__init__("; ".join(problems))
        self.problems = problems


def packet_id(items: list[dict]) -> str:
    """审计包的指纹：抽到的条目一变，指纹就变；判定文件抄回这个值，证明它判的是这一个包。"""
    blob = json.dumps(items, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:12]


def _label(v: dict, role: str) -> str:
    keys = ("adjudicator", "auditor") if role == "adjudicator" else ("auditor",)
    return next((str(v[k]).strip() for k in keys if isinstance(v.get(k), str) and v[k].strip()), "")


def load(path: str | Path, packet: dict, role: str, expected: set[int]) -> dict:
    """读一份判定 / 裁决文件并逐条校验；返回 {"label", "path", "by_k": {k: {"verdict", "reason"}}}。"""
    p = Path(path)
    probs = []
    if not p.is_file():
        raise VerdictError([f"{p}: no such file"])
    try:
        v = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise VerdictError([f"{p}: not valid JSON ({e})"])
    if not isinstance(v, dict) or not isinstance(v.get("verdicts"), list):
        raise VerdictError([f"{p}: expected an object with a \"verdicts\" list"])
    label = _label(v, role)
    if not label:
        probs.append(f"{p.name}: no \"{role}\" label (each {role} needs the label the operator gave it)")
    pid = packet.get("packet_id")
    if pid and v.get("packet_id") != pid:
        probs.append(f"{p.name}: packet_id {v.get('packet_id')!r} is not this packet's {pid!r} "
                     "(the file judges another packet, or the agent did not copy the id)")
    by_k: dict[int, dict] = {}
    bad_k: set[int] = set()  # 已经报过问题的 k，不再算进「缺判」
    for n, e in enumerate(v["verdicts"], 1):
        if not isinstance(e, dict):
            probs.append(f"{p.name}: entry {n} is not an object")
            continue
        try:
            k = int(e.get("k"))
        except (TypeError, ValueError):
            probs.append(f"{p.name}: entry {n} has no integer k")
            continue
        if k in by_k or k in bad_k:
            probs.append(f"{p.name}: k = {k} judged twice")
            bad_k.add(k)
            continue
        if k not in expected:
            probs.append(f"{p.name}: k = {k} is not an item to judge here"
                         + (" (the adjudicator rules only on the disputed items)" if role == "adjudicator" else ""))
            continue
        verdict = e.get("verdict")
        if verdict not in VERDICTS:
            probs.append(f"{p.name}: k = {k} verdict {verdict!r} is not one of {', '.join(VERDICTS)}")
            bad_k.add(k)
            continue
        reason = str(e.get("reason") or "").strip()
        if not reason:
            probs.append(f"{p.name}: k = {k} has no reason")
            bad_k.add(k)
            continue
        by_k[k] = {"verdict": verdict, "reason": reason}
    missing = sorted(expected - set(by_k) - bad_k)
    if missing:
        probs.append(f"{p.name}: no verdict for k = {', '.join(map(str, missing))}")
    if probs:
        raise VerdictError(probs)
    return {"label": label, "path": str(p), "by_k": by_k}


def item_ks(packet: dict) -> set[int]:
    return {int(i["k"]) for i in packet.get("items", [])}


def load_auditors(paths: list[str], packet: dict) -> list[dict]:
    if len(paths) < MIN_AUDITORS:
        raise VerdictError([f"{len(paths)} verdict file(s) given: every audit needs at least {MIN_AUDITORS} auditors, "
                            "each a separate fresh agent judging the same packet alone"])
    probs, out = [], []
    for path in paths:
        try:
            out.append(load(path, packet, "auditor", item_ks(packet)))
        except VerdictError as e:
            probs += e.problems
    if probs:
        raise VerdictError(probs)
    seen = {}
    for a in out:
        key = a["label"].casefold()
        if key in seen:
            probs.append(f"{Path(a['path']).name} and {Path(seen[key]).name} carry the same auditor label "
                         f"{a['label']!r}: give each auditor its own label (e.g. A and B)")
        seen[key] = a["path"]
    if probs:
        raise VerdictError(probs)
    return out


def disputed(auditors: list[dict]) -> list[int]:
    ks = sorted(auditors[0]["by_k"])
    return [k for k in ks if len({a["by_k"][k]["verdict"] for a in auditors}) > 1]


def adjudication_packet(packet: dict, auditors: list[dict]) -> dict:
    """只含分歧条目的裁决包：每条原样带上审计员看到的内容，再加各审计员的判定与理由。"""
    ks = set(disputed(auditors))
    items = []
    for it in packet["items"]:
        k = int(it["k"])
        if k in ks:
            items.append({**it, "auditor_verdicts": [{"auditor": a["label"], **a["by_k"][k]} for a in auditors]})
    keep = {key: packet[key] for key in ("member", "name", "team", "files", "seed", "packet_id") if key in packet}
    return {**keep, "role": "adjudication", "auditors": [a["label"] for a in auditors],
            "brief": ADJUDICATOR_BRIEF, "auditor_brief": packet.get("brief", ""), "n": len(items), "items": items}


def merge(packet: dict, auditors: list[dict], adjudicator_path: str | None) -> dict:
    """合并：各审计员一致 → 那个判定；不一致 → 裁决人的判定（没有裁决文件、或裁决缺条 → VerdictError）。
    返回 {"by_k": {k: {"verdict", "reason", "auditors": [(label, verdict)], "adjudicated": bool}},
          "auditors": [labels], "adjudicator": label or "", "disputed": [k…]}"""
    dis = disputed(auditors)
    adj = None
    if dis:
        if not adjudicator_path:
            raise VerdictError([f"{len(dis)} item(s) disputed between the auditors (k = {', '.join(map(str, dis))}): "
                                "write the adjudication packet with --disputes, have a third fresh agent judge it, "
                                "then pass its file with --adjudicator"])
        adj = load(adjudicator_path, packet, "adjudicator", set(dis))
        if adj["label"].casefold() in {a["label"].casefold() for a in auditors}:
            raise VerdictError([f"the adjudicator's label {adj['label']!r} is also an auditor's: the adjudicator must be "
                                "a different agent"])
    elif adjudicator_path:
        raise VerdictError(["--adjudicator given, but the auditors agree on every item: there is nothing to adjudicate"])
    by_k = {}
    for k in sorted(item_ks(packet)):
        votes = [(a["label"], a["by_k"][k]["verdict"]) for a in auditors]
        if k in dis:
            d = adj["by_k"][k]
            by_k[k] = {"verdict": d["verdict"], "reason": d["reason"], "auditors": votes, "adjudicated": True}
        else:
            by_k[k] = {"verdict": votes[0][1], "reason": auditors[0]["by_k"][k]["reason"], "auditors": votes,
                       "adjudicated": False}
    return {"by_k": by_k, "auditors": [a["label"] for a in auditors], "adjudicator": adj["label"] if adj else "",
            "disputed": dis}


def counts(merged: dict) -> dict:
    c = {v: 0 for v in VERDICTS}
    for r in merged["by_k"].values():
        c[r["verdict"]] += 1
    return c


def votes_cell(r: dict) -> str:
    """报告表里的一格：各审计员的判定，有裁决时加上裁决结果。"""
    s = " · ".join(f"{lab}: {v}" for lab, v in r["auditors"])
    return s + (" → adjudicated" if r["adjudicated"] else "")


def header_lines(merged: dict, n: int) -> str:
    """报告一节开头关于审计员与裁决的两行。"""
    dis = merged["disputed"]
    return (f"- Auditors: {', '.join(merged['auditors'])} · each zero-context (packet only), judging alone · {n}/{n} items "
            f"judged by each\n"
            f"- Disputed: {len(dis)}" + (f" (k = {', '.join(map(str, dis))}) · adjudicator: {merged['adjudicator']}; "
                                         "the adjudicator's verdict is final for those items" if dis else
                                         " · the auditors agree on every item (no adjudication needed)") + "\n")


def cli_disputes(packet: dict, paths: list[str], out: str | None, script: str, target: str, ppath: str) -> int:
    """--disputes：校验各审计员的判定，列出分歧；有分歧时写裁决包。返回退出码。"""
    try:
        auditors = load_auditors(paths, packet)
    except VerdictError as e:
        for x in e.problems:
            print(f"  ✗ {x}")
        print(f"❌ verdict files not usable: {len(e.problems)} problem(s); nothing written")
        return 2
    dis = disputed(auditors)
    files = " ".join(paths)
    if not dis:
        print(f"✅ {len(auditors)} auditors agree on all {len(item_ks(packet))} items: no adjudication needed. "
              f"Next: python3 scripts/{script} {target} --report {files} --packet {ppath}")
        return 0
    if not out:
        print(f"❌ {len(dis)} disputed item(s) (k = {', '.join(map(str, dis))}): give --out <adjudication.json>")
        return 2
    o = Path(out)
    o.parent.mkdir(parents=True, exist_ok=True)
    o.write_text(json.dumps(adjudication_packet(packet, auditors), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"⚠ {len(dis)} disputed item(s) (k = {', '.join(map(str, dis))}) of {len(item_ks(packet))}; adjudication "
          f"packet: {o}")
    print(f"Next: give a THIRD fresh agent (not an auditor, not the skill's writer) only {o} and a label; it writes the "
          f"adjudicator's JSON. Then: python3 scripts/{script} {target} --report {files} --adjudicator <adjudicator.json> "
          f"--packet {ppath}")
    return 0
