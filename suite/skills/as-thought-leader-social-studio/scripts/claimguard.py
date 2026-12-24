#!/usr/bin/env python3
"""ClaimGuard CLI — ported from aisocialgeo's canonical EU/US number guard.

Checks every numeric claim in a LinkedIn / newsletter / essay draft against a
verified facts markdown/text file. Locks unbacked numbers with [DOĞRULANMALI]
and exits non-zero (2) when any numeric claim lacks backing evidence.

from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Set

NUMBER_RE = re.compile(r"\d[\d.,]*\d|\d")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
LOCK_MARKER = "[DOĞRULANMALI]"


def canonical_number(number: str) -> str:
    """Normalize EU/US number formats identically to aisocialgeo/claimguard.py.
    - '1.234,5' -> '1234.5'
    - '1,234.5' -> '1234.5'
    - '1.234.567' -> '1234567'
    - '1.234' -> '1234' (thousands separator heuristic)
    - '1,5' -> '1.5'
    - '3.5' -> '3.5'
    """
    has_dot, has_comma = "." in number, "," in number
    if has_dot and has_comma:
        idx = max(number.rfind("."), number.rfind(","))
        int_part = "".join(ch for ch in number[:idx] if ch.isdigit())
        frac_part = number[idx + 1 :]
    elif has_dot or has_comma:
        sep = "." if has_dot else ","
        parts = number.split(sep)
        if len(parts) > 2:
            int_part, frac_part = "".join(parts), ""
        else:
            a, b = parts
            if len(b) == 3 and 1 <= len(a) <= 3 and a != "0":
                int_part, frac_part = a + b, ""
            else:
                int_part, frac_part = a, b
    else:
        int_part, frac_part = number, ""
    int_norm = int_part.lstrip("0") or "0"
    frac_norm = frac_part.rstrip("0")
    return f"{int_norm}.{frac_norm}" if frac_norm else int_norm


def facts_numbers(facts_text: str) -> Set[str]:
    return {canonical_number(m) for m in NUMBER_RE.findall(facts_text)}


def run_guard(body_text: str, facts_text: str) -> Dict:
    backed = facts_numbers(facts_text)
    flagged_sentences: List[str] = []
    verified_sentences: List[str] = []
    unbacked_tokens: List[str] = []

    guarded_sentences: List[str] = []
    for sentence in SENTENCE_SPLIT_RE.split(body_text.strip()):
        if not sentence:
            continue
        matches = list(NUMBER_RE.finditer(sentence))
        if not matches:
            guarded_sentences.append(sentence)
            continue
        unbacked = [m for m in matches if canonical_number(m.group()) not in backed]
        if unbacked:
            offset = 0
            out_s = sentence
            for m in unbacked:
                unbacked_tokens.append(m.group())
                pos = m.end() + offset
                out_s = out_s[:pos] + f" {LOCK_MARKER}" + out_s[pos:]
                offset += len(f" {LOCK_MARKER}")
            flagged_sentences.append(out_s)
            guarded_sentences.append(out_s)
        else:
            verified_sentences.append(sentence)
            guarded_sentences.append(sentence)

    passed = len(flagged_sentences) == 0
    return {
        "status": "PASS" if passed else "FAIL",
        "gate": "CLAIMS_VERIFIED" if passed else "UNBACKED_NUMERIC_CLAIMS",
        "backed_number_count": len(backed),
        "verified_sentence_count": len(verified_sentences),
        "flagged_sentence_count": len(flagged_sentences),
        "unbacked_numbers": unbacked_tokens,
        "flagged_sentences": flagged_sentences,
        "guarded_text": " ".join(guarded_sentences),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lock unbacked numeric claims against a verified facts file.")
    parser.add_argument("--draft", required=True, help="Path to draft markdown/text file")
    parser.add_argument("--facts", required=True, help="Path to verified evidence/facts file")
    args = parser.parse_args()

    draft_p = Path(args.draft)
    facts_p = Path(args.facts)
    if not draft_p.exists() or not facts_p.exists():
        print(json.dumps({"status": "ERROR", "message": "Draft or facts file not found."}, ensure_ascii=False))
        return 1

    res = run_guard(draft_p.read_text(encoding="utf-8"), facts_p.read_text(encoding="utf-8"))
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["status"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
