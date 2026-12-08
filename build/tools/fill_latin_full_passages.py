#!/usr/bin/env python3
"""
Populate the FULL continuous Clementine Vulgate text (every verse in each lesson's
stated verse range, 1-to-1 with Greek unit1.json) for all truncated Latin lessons
in workbook/data/latin_unit1.json (L10, L19, L20, L27-50).
"""
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from extend_latin_workbook_21_31 import (
    ROOT,
    DATA_DIR,
    WB_PATH,
    load_latin_lex_helpers,
    build_passages,
)

# Exact continuous verse ranges matching Greek unit1.json
# Format: lesson_id -> [(ch, [vnums]), ...]
def ch_range(ch, start_v, end_v):
    return (ch, list(range(start_v, end_v + 1)))


def full_ch(ch):
    raw = json.load(open(os.path.join(DATA_DIR, "vul", "JHN", f"{ch}.json"), "r", encoding="utf-8"))
    return (ch, [row[0] for row in raw])


def main():
    latlex, latmorph, ls_map = load_latin_lex_helpers()
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))

    # Exact continuous specs for all 27 lessons that had sample-only passages
    FULL_SPECS = {
        "10": [ch_range(1, 1, 19)],
        "19": [ch_range(1, 46, 51)],
        "20": [full_ch(1)],  # John 1:1–51 (all 51 verses matching L20's 180 cumulative words!)
        "27": [ch_range(3, 19, 36)],
        "28": [ch_range(4, 1, 14)],
        "29": [ch_range(4, 15, 42)],
        "30": [ch_range(4, 43, 54)],
        "31": [full_ch(1), full_ch(2), full_ch(3), full_ch(4)],
        "32": [ch_range(5, 1, 23)],
        "33": [ch_range(5, 24, 47)],
        "34": [ch_range(6, 1, 40)],
        "35": [ch_range(6, 41, 72)],  # Vulgate John 6 has 72 verses
        "36": [ch_range(7, 1, 36)],
        "37": [ch_range(7, 37, 53), ch_range(8, 1, 11)],
        "38": [ch_range(8, 12, 59)],
        "39": [full_ch(9)],
        "40": [full_ch(5), full_ch(6), full_ch(7), full_ch(8), full_ch(9)],
        "41": [full_ch(10)],
        "42": [full_ch(11)],
        "43": [full_ch(12)],
        "44": [full_ch(13)],
        "45": [full_ch(14), full_ch(15)],
        "46": [full_ch(16), full_ch(17)],
        "47": [full_ch(18)],
        "48": [full_ch(19)],
        "49": [full_ch(20), full_ch(21)],
        "50": [full_ch(c) for c in range(1, 22)],
    }

    for lid, specs in FULL_SPECS.items():
        passages = build_passages(specs, latlex, latmorph, ls_map)
        assert passages, f"No passages built for L{lid}"
        wb["lessons"][lid]["passages"] = passages

    # Audit every passage & token across all 50 lessons
    total_passages = 0
    total_tokens = 0
    empty_glosses = 0
    for lid in wb["johnLessons"]:
        les = wb["lessons"][lid]
        assert les["passages"], f"L{lid} missing passages"
        for p in les["passages"]:
            total_passages += 1
            for t in p["tokens"]:
                total_tokens += 1
                if not t.get("gloss", "").strip():
                    empty_glosses += 1

    assert empty_glosses == 0, f"Found {empty_glosses} empty glosses!"
    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))

    sz_mb = os.path.getsize(WB_PATH) / (1024 * 1024)
    print(
        f"FULL CONTINUOUS PASSAGES PASSED: 50/50 lessons, "
        f"L10={len(wb['lessons']['10']['passages'])}v, L20={len(wb['lessons']['20']['passages'])}v, "
        f"L50={len(wb['lessons']['50']['passages'])}v | "
        f"{total_passages} total passages, {total_tokens} glossed tokens, 0 empty glosses, {sz_mb:.2f} MB."
    )


if __name__ == "__main__":
    main()
