#!/usr/bin/env python3
"""
Merge all 5 Harper-style applied Latin exercise batches (batch_1.json .. batch_5.json)
into workbook/data/latin_unit1.json and run a strict 50-lesson pedagogy + integrity audit.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WB_PATH = os.path.join(ROOT, "workbook", "data", "latin_unit1.json")
BATCH_DIR = os.path.join(ROOT, "build", "tools", "harper_latin_batches")

REVIEW_LESSONS = {"10", "20", "31", "40", "50"}
FORBIDDEN_PROMPT_RE = re.compile(
    r"\b(what case|what tense|what mood|what voice|what declension|what conjugation|"
    r"what grammatical|what form is|what type of|classify the|identify the|"
    r"what construction|which construction|what is a |feminine nom\.|masculine acc\.|"
    r"ablative singular|dative plural|perfect passive|pluperfect subjunctive|"
    r"imperfect subjunctive|present subjunctive|future perfect|genitive gerund|"
    r"passive periphrastic|jussive subjunctive|deponent imperative)\b",
    re.IGNORECASE,
)


def main():
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))
    merged = {}
    for i in range(1, 6):
        p = os.path.join(BATCH_DIR, f"batch_{i}.json")
        if not os.path.exists(p):
            print(f"MISSING {p}")
            sys.exit(1)
        data = json.load(open(p, "r", encoding="utf-8"))
        for k, v in data.items():
            assert k not in merged, f"Duplicate lesson key {k}"
            merged[k] = v

    missing = [str(i) for i in range(1, 51) if str(i) not in merged]
    if missing:
        print(f"MISSING LESSONS: {missing}")
        sys.exit(1)

    errors = []
    warnings = []
    seen_ids = set()
    total_choose = 0
    total_tiles = 0

    for i in range(1, 51):
        lid = str(i)
        prac = merged[lid]
        is_rev = lid in REVIEW_LESSONS
        n_choose = sum(1 for ex in prac if ex["kind"] == "choose")
        n_tiles = sum(1 for ex in prac if ex["kind"] == "tiles")

        if is_rev:
            if len(prac) != 12 or n_choose != 5 or n_tiles != 7:
                errors.append(f"Review L{lid}: expected 12 (5 choose + 7 tiles), got {len(prac)} ({n_choose}c + {n_tiles}t)")
        else:
            if not (8 <= len(prac) <= 12):
                errors.append(f"Regular L{lid}: expected 8-12 exercises, got {len(prac)}")
            if n_choose < 4 or n_tiles < 2:
                errors.append(f"Regular L{lid}: unbalanced kinds ({n_choose}c + {n_tiles}t)")

        for ex in prac:
            eid = ex["id"]
            if eid in seen_ids:
                errors.append(f"Duplicate exercise ID: {eid}")
            seen_ids.add(eid)
            prompt = ex.get("prompt", "")
            m = FORBIDDEN_PROMPT_RE.search(prompt)
            if m:
                warnings.append(f"L{lid} {eid}: jargon/hint in prompt ({m.group(0)!r}): {prompt}")

            if ex["kind"] == "choose":
                total_choose += 1
                opts = ex.get("options", [])
                if len(opts) != 4 or len(set(opts)) != 4:
                    errors.append(f"L{lid} {eid}: need 4 unique options, got {opts}")
                if ex.get("answer") not in opts:
                    errors.append(f"L{lid} {eid}: answer not in options")
                if not ex.get("yes") or not ex.get("no"):
                    errors.append(f"L{lid} {eid}: missing yes/no feedback")
            elif ex["kind"] == "tiles":
                total_tiles += 1
                if sorted(ex.get("tiles", [])) != sorted(ex.get("target", [])):
                    errors.append(f"L{lid} {eid}: tiles mismatch target")
                if not ex.get("yes") or not ex.get("no"):
                    errors.append(f"L{lid} {eid}: missing yes/no feedback")
            else:
                errors.append(f"L{lid} {eid}: unexpected kind {ex['kind']}")

    if warnings:
        print(f"PROMPT WARNINGS ({len(warnings)}):")
        for w in warnings[:30]:
            print("  WARN:", w)

    if errors:
        print(f"AUDIT FAILED ({len(errors)} errors):")
        for e in errors[:30]:
            print("  ERR:", e)
        sys.exit(1)

    for lid, prac in merged.items():
        wb["lessons"][lid]["practice"] = prac

    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))

    print(
        f"MASTER HARPER LATIN AUDIT PASSED: 50/50 lessons, "
        f"{total_choose + total_tiles} total exercises ({total_choose} choose + {total_tiles} tiles), "
        f"0 errors, {len(warnings)} prompt warnings!"
    )


if __name__ == "__main__":
    main()
