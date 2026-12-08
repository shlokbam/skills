#!/usr/bin/env python3
"""Compare an original and an upgraded prompt: token counts and variable preservation.

Usage:
    python3 count_tokens.py original.txt upgraded.txt [--model gpt-4o] [--json]

Token counts are exact for OpenAI models when `tiktoken` is installed and its
encoding files can be loaded. Everything else is an estimate and is labelled so.
Exit code 2 means a variable from the original is missing in the upgrade.
"""
import argparse
import json
import re
import sys
from pathlib import Path

# Variable / placeholder patterns, most specific first.
VAR_PATTERNS = [
    r"\{\{\s*[A-Za-z_][\w.\-]*\s*\}\}",      # {{name}}  (Jinja / Handlebars)
    r"\$\{[A-Za-z_][\w.\-]*\}",               # ${name}
    r"(?<!\{)\{[A-Za-z_][\w.\-]*\}(?!\})",    # {name}    (f-string / .format)
    r"<<\s*[A-Za-z_][\w\-]*\s*>>",            # <<name>>
    r"\$[A-Z_][A-Z0-9_]{1,}",                 # $NAME     (shell-style, upper case only)
    r"\[[A-Z][A-Z0-9_ ]{1,40}\]",             # [NAME] / [YOUR PRODUCT]
    r"%\([A-Za-z_]\w*\)[sd]",                 # %(name)s
    r"%[sd]",                                  # %s / %d
]
VAR_RE = re.compile("|".join(f"(?:{p})" for p in VAR_PATTERNS))

OPENAI_HINTS = ("gpt", "o1", "o3", "o4", "text-embedding", "chatgpt")


def find_vars(text: str) -> list[str]:
    """Every placeholder in order of appearance, duplicates kept."""
    return [m.group(0) for m in VAR_RE.finditer(text)]


def count(text: str, model: str) -> tuple[int, str]:
    """Return (tokens, method). Method is 'exact' or 'estimate'."""
    m = (model or "").lower()
    if any(h in m for h in OPENAI_HINTS):
        try:
            import tiktoken
            try:
                enc = tiktoken.encoding_for_model(m)
            except KeyError:
                enc = tiktoken.get_encoding("o200k_base")
            return len(enc.encode(text)), "exact"
        except Exception:
            pass
    # Estimate: ~4 characters per token for English; denser scripts use more tokens.
    non_ascii = sum(1 for ch in text if ord(ch) > 127)
    ascii_chars = len(text) - non_ascii
    est = round(ascii_chars / 4 + non_ascii / 1.5)
    return max(est, 1 if text.strip() else 0), "estimate"


def compare(original: str, upgraded: str, model: str) -> dict:
    t1, m1 = count(original, model)
    t2, m2 = count(upgraded, model)
    v1, v2 = find_vars(original), find_vars(upgraded)
    missing = sorted(set(v1) - set(v2))
    added = sorted(set(v2) - set(v1))
    method = "exact" if m1 == m2 == "exact" else "estimate"
    change = t2 - t1
    pct = round(100 * change / t1) if t1 else None
    return {
        "model": model or "unspecified",
        "method": method,
        "original_tokens": t1,
        "upgraded_tokens": t2,
        "change": change,
        "change_pct": pct,
        "variables_original": sorted(set(v1)),
        "variables_missing": missing,
        "placeholders_added": added,
        "variables_ok": not missing,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original", type=Path)
    ap.add_argument("upgraded", type=Path)
    ap.add_argument("--model", default="")
    ap.add_argument("--json", action="store_true", help="print JSON only")
    a = ap.parse_args()

    r = compare(a.original.read_text(encoding="utf-8"), a.upgraded.read_text(encoding="utf-8"), a.model)
    if a.json:
        print(json.dumps(r, ensure_ascii=False))
    else:
        label = "exact" if r["method"] == "exact" else "≈ estimate"
        sign = "+" if r["change"] >= 0 else ""
        pct = f" ({sign}{r['change_pct']}%)" if r["change_pct"] is not None else ""
        print(f"Tokens ({label}, {r['model']}): {r['original_tokens']} → {r['upgraded_tokens']}  {sign}{r['change']}{pct}")
        if r["variables_original"]:
            print("Variables kept: " + ("all " + str(len(r["variables_original"])) if r["variables_ok"] else "NO"))
        if r["variables_missing"]:
            print("MISSING variables: " + ", ".join(r["variables_missing"]))
        if r["placeholders_added"]:
            print("New placeholders: " + ", ".join(r["placeholders_added"]))
    return 0 if r["variables_ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
