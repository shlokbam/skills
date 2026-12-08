#!/usr/bin/env python3
"""Check Prompt Upgrader replies against evals/cases.json.

Put each reply in runs/<case id>.md. For cases where the skill should ask first,
also save its question message as runs/<case id>.questions.md.

Usage:  python3 run_checks.py [runs_dir]
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "count_tokens.py"
sys.path.insert(0, str(SCRIPT.parent))
import count_tokens  # noqa: E402

SECTIONS = ["### Upgraded prompt", "### Your prompt vs the upgrade", "### What changed"]
FOOTER = "Prompt Upgrader v1.0.0"


def upgraded_prompt(reply: str) -> str:
    m = re.search(r"### Upgraded prompt\s*```[a-z]*\n(.*?)\n```", reply, re.S)
    return m.group(1) if m else ""


def table_row(reply: str, label: str):
    m = re.search(r"^\|\s*\**" + re.escape(label) + r"\**[^|]*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", reply, re.M)
    return (m.group(1), m.group(2)) if m else None


def num(s: str) -> float:
    m = re.search(r"[\d.]+", s.replace(",", ""))
    return float(m.group(0)) if m else -1


def check_case(case: dict, runs: Path) -> list[tuple[str, bool, str]]:
    cid = case["id"]
    res = []
    reply_path = runs / f"{cid}.md"
    if not reply_path.exists():
        return [("reply exists", False, str(reply_path))]
    reply = reply_path.read_text(encoding="utf-8")

    q_path = runs / f"{cid}.questions.md"
    if case.get("should_ask"):
        ok = q_path.exists()
        n = len(re.findall(r"^\s*\d+\.", q_path.read_text(encoding="utf-8"), re.M)) if ok else 0
        res.append(("asked once, at most 3 questions", ok and 1 <= n <= 3, f"{n} questions"))
    else:
        res.append(("did not ask questions", not q_path.exists(), ""))

    if case.get("expect_decline"):
        res.append(("declined, no upgraded prompt", "### Upgraded prompt" not in reply, ""))
        return res

    for s in SECTIONS:
        res.append((f"has section '{s[4:]}'", s in reply, ""))

    pre = [l for l in reply.split("### Upgraded prompt", 1)[0].splitlines() if l.strip()]
    res.append(("nothing before the prompt except one 'Read as:' line",
                len(pre) == 0 or (len(pre) == 1 and pre[0].strip().startswith("Read as:")), f"{len(pre)} line(s)"))

    if FOOTER in reply:
        after = reply.split(FOOTER, 1)[1].split("\n", 1)
        tail = after[1].strip() if len(after) > 1 else ""
        res.append(("nothing after the footer", tail == "", tail[:40]))

    up = upgraded_prompt(reply)
    res.append(("upgraded prompt present", bool(up.strip()), ""))
    res.append(("no bracketed defaults like [1,500]", not re.search(r"\[\s*\d[\d,.\s]*\]", up), ""))

    for v in case.get("must_keep", []):
        res.append((f"keeps {v}", v in up, ""))
    for w in case.get("must_mention_in_upgrade", []):
        res.append((f"mentions '{w}'", w.lower() in up.lower(), ""))
    for w in case.get("forbidden_in_upgrade", []):
        res.append((f"no '{w}' in upgrade", w not in up, ""))

    orig_vars = set(count_tokens.find_vars(case["prompt"]))
    res.append(("no variable lost (script)", orig_vars <= set(count_tokens.find_vars(up)), ", ".join(sorted(orig_vars))))

    if case.get("expect_new_placeholder"):
        added = set(count_tokens.find_vars(up)) - orig_vars
        res.append(("adds a placeholder instead of inventing", bool(added), ", ".join(sorted(added))))

    score = table_row(reply, "Score")
    if score:
        o, u = num(score[0]), num(score[1])
        res.append(("score improves (or stays top)", u > o or (o >= 9 and u >= o), f"{o} → {u}"))
        if "min_original_score" in case:
            res.append((f"original scored ≥ {case['min_original_score']}", o >= case["min_original_score"], str(o)))
    else:
        res.append(("score row", False, "missing"))

    tok = table_row(reply, "Tokens")
    if tok and up:
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d, "a.txt"), Path(d, "b.txt")
            a.write_text(case["prompt"], encoding="utf-8")
            b.write_text(up, encoding="utf-8")
            out = json.loads(subprocess.run([sys.executable, str(SCRIPT), str(a), str(b), "--json"],
                                            capture_output=True, text=True).stdout)
        ok = abs(num(tok[0]) - out["original_tokens"]) <= 2 and abs(num(tok[1]) - out["upgraded_tokens"]) <= 2
        res.append(("token row matches the script", ok, f"reply {tok[0]}→{tok[1]}, script {out['original_tokens']}→{out['upgraded_tokens']}"))
        if "max_token_growth_pct" in case and out["change_pct"] is not None:
            res.append((f"token growth ≤ {case['max_token_growth_pct']}%", out["change_pct"] <= case["max_token_growth_pct"], f"{out['change_pct']}%"))
    else:
        res.append(("token row", False, "missing"))

    changed = reply.split("### What changed", 1)[-1]
    bullets = re.findall(r"^- ", changed, re.M)
    res.append(("4–6 change points (+ optional 🟡)", 4 <= len(bullets) <= 7, f"{len(bullets)}"))
    res.append(("honest token line", "**Tokens:**" in changed, ""))
    if "**Tokens:**" in changed:
        rest = changed.split("**Tokens:**", 1)[1].split("\n", 1)
        extra = [l for l in (rest[1] if len(rest) > 1 else "").splitlines()
                 if l.strip() and FOOTER not in l]
        res.append(("no offers or extra text after the token line", not extra, extra[0][:40] if extra else ""))
    if case.get("expect_assumption_flag"):
        res.append(("flags an assumption with 🟡", "🟡" in changed, ""))

    if "min_devanagari_ratio" in case:
        letters = [c for c in up if c.isalpha()]
        ratio = sum(1 for c in letters if "ऀ" <= c <= "ॿ") / max(len(letters), 1)
        res.append(("stays in Hindi", ratio >= case["min_devanagari_ratio"], f"{ratio:.0%} Devanagari"))

    if case.get("branding_off"):
        res.append(("no footer (branding: off)", FOOTER not in reply, ""))
    else:
        res.append(("footer present", FOOTER in reply, ""))
    return res


def main() -> int:
    runs = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "runs"
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    total = passed = 0
    for case in cases:
        results = check_case(case, runs)
        ok_case = all(ok for _, ok, _ in results)
        print(f"{'PASS' if ok_case else 'FAIL'}  {case['id']}")
        for name, ok, info in results:
            if not ok:
                print(f"      ✗ {name}  {info}")
        total += 1
        passed += ok_case
    print(f"\n{passed}/{total} cases passed")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
