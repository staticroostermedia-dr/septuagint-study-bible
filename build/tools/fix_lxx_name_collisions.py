#!/usr/bin/env python3
"""
Split 13 genuine LXX common nouns that collided with NT proper names in data/lexicon.json
(e.g. Ps 22:2 χλόης 'green grass' -> Χλόη 'Chloe'; 1Kgs 5:13 κέδρου 'cedar' -> 'Kidron';
2Sam 2:18 δορκάς 'gazelle' -> 'Dorcas'; etc.).
Leaves capitalized NT/LXX proper names on their original lemma IDs, allocates clean new
lemma IDs for the lowercase common nouns, populates data/dict/ and data/forms/, and
updates offline-files.json hashes.
"""
import glob
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data")

# old_lid -> (lemma, gloss, pos, translit, beta, senses)
SPLITS = {
    2438: ("χλόη", "green grass, young shoots, pasture", "Noun", "chloē", "xlo/h",
           ["green grass, young shoots, tender herbage", "verdure, green pasture"]),
    784:  ("τύραννος", "tyrant, absolute ruler", "Noun", "turannos", "tu/rannos",
           ["absolute ruler, sovereign", "tyrant, despot"]),
    873:  ("κέδρος", "cedar tree, cedar wood", "Noun", "kedros", "ke/dros",
           ["cedar tree", "cedar wood (used in building the Temple)"]),
    2157: ("δορκάς", "gazelle, roe deer", "Noun", "dorkas", "dorka/s",
           ["gazelle, antelope, roe deer"]),
    3233: ("εὐοδία", "prosperous journey, good success", "Noun", "euodia", "eu)odi/a",
           ["good journey, prosperous way", "success, prosperity"]),
    3486: ("δίδυμος", "twin, double", "Adjective", "didumos", "di/dumos",
           ["twin, twofold, double", "(subst.) twins"]),
    2240: ("ῥώμη", "bodily strength, might, force", "Noun", "rhōmē", "r(w/mh",
           ["bodily strength, vigor, might", "force, power"]),
    5457: ("πέτρος", "stone, rock, boulder", "Noun", "petros", "pe/tros",
           ["stone, piece of rock, boulder"]),
    5451: ("λίνον", "flax, linen", "Noun", "linon", "li/non",
           ["flax", "linen cloth, linen thread, wick"]),
    4155: ("κύπρος", "henna, cypress-flower", "Noun", "kupros", "ku/pros",
           ["henna plant (Lawsonia inermis), fragrant blossom"]),
    9945: ("ὑμέναιος", "wedding song, marriage", "Noun", "humenaios", "u(me/naios",
           ["wedding song, bridal hymn", "marriage, wedding"]),
    9699: ("ἐπαινετός", "praised, renowned, praiseworthy", "Adjective", "epainetos", "e)paineto/s",
           ["praised, praised aloud, renowned, praiseworthy"]),
    6796: ("ταρσός", "wing, flat of the wing", "Noun", "tarsos", "tarso/s",
           ["flat of the wing, outspread wing", "wicker frame, sole of the foot"]),
}


def sha16(path):
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    return h


def main():
    lex_path = os.path.join(DATA, "lexicon.json")
    lex = json.load(open(lex_path, "r", encoding="utf-8"))
    max_id = max(int(k) for k in lex.keys())

    # Check if already run (idempotent)
    existing_by_lemma = {v[0]: int(k) for k, v in lex.items() if v[2] != "Noun (name)"}
    old_to_new = {}
    for old_id, (lem, gloss, pos, tr, beta, senses) in SPLITS.items():
        if lem in existing_by_lemma:
            new_id = existing_by_lemma[lem]
        else:
            max_id += 1
            new_id = max_id
            lex[str(new_id)] = [lem, gloss, pos, tr, beta, "", "LSJ"]
        old_to_new[old_id] = new_id

    changed_files = set()
    # Collect forms per new_id: new_id -> { (surf, mi): [count, first_ref] }
    new_forms = {nid: {} for nid in old_to_new.values()}
    total_repointed = 0

    for p in sorted(glob.glob(os.path.join(DATA, "*", "*.json"))):
        bk = os.path.basename(os.path.dirname(p))
        ch = os.path.basename(p).replace(".json", "")
        raw = json.load(open(p, "r", encoding="utf-8"))
        if not isinstance(raw, list):
            continue
        modified = False
        for v in raw:
            if not isinstance(v, list) or len(v) < 2 or not isinstance(v[1], list):
                continue
            vnum = str(v[0])
            for tok in v[1]:
                if isinstance(tok, list) and len(tok) >= 3 and tok[1] in old_to_new:
                    surf = tok[0]
                    if surf and surf[0].islower():
                        nid = old_to_new[tok[1]]
                        tok[1] = nid
                        modified = True
                        total_repointed += 1
                        fk = (surf, tok[2])
                        if fk not in new_forms[nid]:
                            new_forms[nid][fk] = [1, f"{bk}|{ch}|{vnum}"]
                        else:
                            new_forms[nid][fk][0] += 1
        if modified:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(raw, f, ensure_ascii=False, separators=(",", ":"))
            changed_files.add(os.path.relpath(p, ROOT))

    # Write lexicon.json
    with open(lex_path, "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))
    changed_files.add("data/lexicon.json")

    # Populate data/dict/<b100>.json and data/forms/<b100>.json for each new_id
    dict_buckets = {}
    forms_buckets = {}
    for old_id, (lem, gloss, pos, tr, beta, senses) in SPLITS.items():
        nid = old_to_new[old_id]
        b = nid // 100
        dp = os.path.join(DATA, "dict", f"{b}.json")
        fp = os.path.join(DATA, "forms", f"{b}.json")
        if b not in dict_buckets:
            dict_buckets[b] = json.load(open(dp, "r", encoding="utf-8")) if os.path.exists(dp) else {}
        if b not in forms_buckets:
            forms_buckets[b] = json.load(open(fp, "r", encoding="utf-8")) if os.path.exists(fp) else {}
        dict_buckets[b][str(nid)] = {"g": gloss, "s": senses}
        flist = [[surf, mi, cnt, ref] for (surf, mi), (cnt, ref) in sorted(new_forms[nid].items(), key=lambda x: -x[1][0])]
        forms_buckets[b][str(nid)] = {"f": flist}

    for b, obj in dict_buckets.items():
        dp = os.path.join(DATA, "dict", f"{b}.json")
        with open(dp, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        changed_files.add(f"data/dict/{b}.json")

    for b, obj in forms_buckets.items():
        fp = os.path.join(DATA, "forms", f"{b}.json")
        with open(fp, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        changed_files.add(f"data/forms/{b}.json")

    # Update offline-files.json hashes for modified data files
    off_path = os.path.join(ROOT, "offline-files.json")
    if os.path.exists(off_path):
        off = json.load(open(off_path, "r", encoding="utf-8"))
        files_map = off.get("files", {})
        for rel in sorted(changed_files):
            ap = os.path.join(ROOT, rel)
            files_map[rel] = [os.path.getsize(ap), sha16(ap)]
        with open(off_path, "w", encoding="utf-8") as f:
            json.dump(off, f, ensure_ascii=False, separators=(",", ":"))

    print(f"FIXED {len(SPLITS)} common-noun/proper-name collisions ({total_repointed} LXX tokens repointed, {len(changed_files)} files updated).")
    for old_id, (lem, gloss, *_) in SPLITS.items():
        nid = old_to_new[old_id]
        cnt = sum(v[0] for v in new_forms[nid].values())
        print(f"  {old_id} -> {nid}: {lem} ({gloss}) [{cnt} occurrences]")


if __name__ == "__main__":
    main()
