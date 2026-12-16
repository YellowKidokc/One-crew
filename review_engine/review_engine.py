"""review_engine.py — the checkbox that argues back.

David's design (2026-12-15): a reviewer categorizes a claim; the engine hands
over the components for that categorization and asks the questions that
categorization owes. Socratic method as encoded question-and-response logs —
per the Thinking Systems Atlas (03.06): "encode question and response logs,
not an automatic truth verdict." The engine never says true or false. It makes
sure the right questions were answered on the record.

    python review_engine.py "claim text" --category bridge_claim --by kimi-code
    python review_engine.py --claim-file claim.md --category formal_result --by codex
    python review_engine.py --list
    (non-interactive: --answers "a1||a3 answer..."  — empty segment = skipped)

Receipts land in reviews\\ as dated, signed markdown. POF 2828. David Lowe
with Kimi (kimi-code), 2026-12-15. Stdlib only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTOCOLS = HERE / "protocols.json"
REVIEWS = HERE / "reviews"


def load_protocols() -> dict:
    return json.loads(PROTOCOLS.read_text(encoding="utf-8"))


def slug(s: str, n: int = 40) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return (s[:n].strip("-") or "claim")


def run(claim: str, category: str, by: str, answers: list[str] | None) -> Path:
    cfg = load_protocols()
    cat = cfg["categories"].get(category)
    if not cat:
        raise SystemExit(f"unknown category '{category}'. Try --list.")
    questions = [(f"[{category} · {cat['method']}]", None)]
    for q in cat["questions"]:
        questions.append((q, None))
    universal = cfg["universal_block"]["questions"]
    for q in universal:
        questions.append((q, None))

    print(f"\n== REVIEW: {category} ({cat['method']}) ==")
    print(f"claim: {claim}\n")
    log: list[dict] = []
    ai = iter(answers) if answers is not None else None
    for q, _ in questions:
        if q.startswith("["):
            print(q)
            log.append({"section": q})
            continue
        print(f"Q: {q}")
        if ai is not None:
            a = next(ai, "")
            print(f"A: {a or '(skipped)'}")
        else:
            try:
                a = input("A> ").strip()
            except (EOFError, KeyboardInterrupt):
                a = ""
        log.append({"q": q, "a": a})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out = REVIEWS / f"REVIEW_{stamp}_{slug(claim)}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# Review receipt — {category} ({cat['method']})",
        "",
        f"- **Claim:** {claim}",
        f"- **Category:** `{category}` · protocol v{cfg.get('version')}",
        f"- **Reviewer:** {by}",
        f"- **When (UTC):** {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"- **Atlas refs:** {', '.join(cat.get('atlas_refs', []))}",
        "- **Status:** CANDIDATE_DRAFT — a receipt, not a verdict. Truth decides, not consensus.",
        "",
        "## Question and response log",
        "",
    ]
    for item in log:
        if "section" in item:
            lines += [f"### {item['section']}", ""]
        else:
            lines += [f"**Q:** {item['q']}", "", f"**A:** {item['a'] or '_(skipped)_'}", ""]
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nreceipt -> {out}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="category-driven Socratic review engine")
    ap.add_argument("claim", nargs="?", help="the claim under review (or use --claim-file)")
    ap.add_argument("--claim-file", help="file containing the claim text")
    ap.add_argument("--category", required=False, help="claim category (see --list)")
    ap.add_argument("--by", default="unknown-station", help="reviewer station name")
    ap.add_argument("--answers", help="non-interactive: '||'-separated answers (empty = skipped)")
    ap.add_argument("--list", action="store_true", help="list categories")
    a = ap.parse_args()

    cfg = load_protocols()
    if a.list:
        for name, cat in cfg["categories"].items():
            print(f"{name:24s} {cat['method']}  ({len(cat['questions'])} questions)")
        print(f"{'<universal block>':24s} every review ends with {len(cfg['universal_block']['questions'])} more")
        return
    claim = a.claim or (Path(a.claim_file).read_text(encoding="utf-8").strip() if a.claim_file else "")
    if not claim:
        ap.error("a claim is required (positional or --claim-file)")
    if not a.category:
        ap.error("--category is required (see --list)")
    answers = a.answers.split("||") if a.answers is not None else None
    run(claim, a.category, a.by.strip().lower(), answers)


if __name__ == "__main__":
    main()
