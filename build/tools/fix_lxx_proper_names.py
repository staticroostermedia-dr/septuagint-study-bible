#!/usr/bin/env python3
"""
Split 12 Greek LXX proper names that were mislinked to lowercase common nouns
(e.g. Οὐρίας 'Uriah' -> οὔριος 'rotten egg'; Λάβαν 'Laban' -> λαβή 'handle';
Λεία 'Leah' -> λεῖος 'smooth'; Ἀμμών 'Ammon' -> ἄμμος 'sand'; etc.).
Only repoints capitalized surface tokens matching each name's stem so genuine
common-noun occurrences remain untouched.
"""
import glob
import hashlib
import json
import os
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "data")


def norm_grc(s):
    return "".join(
        c for c in unicodedata.normalize("NFD", str(s))
        if unicodedata.category(c) != "Mn"
    ).lower().replace("ς", "σ")


# old_lid -> (lemma, gloss, translit, beta, norm_prefixes_to_match)
GREEK_NAME_SPLITS = {
    1119: ("Οὐρίας", "Uriah", "Ourias", "Ou)ri/as", ("ουρι",)),
    829:  ("Λάβαν", "Laban", "Laban", "La/ban", ("λαβαν",)),
    1185: ("Λεία", "Leah", "Leia", "Lei/a", ("λεια",)),
    435:  ("Ἀμμών", "Ammon", "Ammōn", "A)mmw/n", ("αμμων",)),
    537:  ("Λίβανος", "Lebanon", "Libanos", "Li/banos", ("λιβαν",)),
    874:  ("Κορέ", "Korah", "Kore", "Kore/", ("κορε",)),
    859:  ("Γαΐ", "Ai", "Gai", "Gai/", ("γαι",)),
    1098: ("Χούς", "Cush", "Chous", "Xou/s", ("χουσ",)),
    849:  ("Ἀρνών", "Arnon", "Arnōn", "A)rnw/n", ("αρνων",)),
    1378: ("Γάζα", "Gaza", "Gaza", "Ga/za", ("γαζ",)),
    824:  ("Αἰλάμ", "Elam", "Ailam", "Ai)la/m", ("αιλαμ",)),
    728:  ("Καϊνάν", "Cainan", "Kainan", "Kai+na/n", ("καιναν",)),
}


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def main():
    lex_path = os.path.join(DATA, "lexicon.json")
    lex = json.load(open(lex_path, "r", encoding="utf-8"))
    max_id = max(int(k) for k in lex.keys())

    existing = {v[0]: int(k) for k, v in lex.items() if v[2] == "Noun (name)"}
    old_to_new = {}
    for old_id, (lem, gloss, tr, beta, _) in GREEK_NAME_SPLITS.items():
        if lem in existing:
            new_id = existing[lem]
        else:
            max_id += 1
            new_id = max_id
            lex[str(new_id)] = [lem, gloss, "Noun (name)", tr, beta, "", "LXX"]
        old_to_new[old_id] = new_id

    skip_dirs = {
        "vul", "ls", "lsj", "dict", "forms", "lforms", "etym", "letym",
        "desc", "ldesc", "occ", "occnt", "latocc", "bw", "cx", "lcx", "lx", "vp", "wk",
    }
    changed_files = set()
    new_forms = {nid: {} for nid in old_to_new.values()}
    total_repointed = 0

    for p in sorted(glob.glob(os.path.join(DATA, "*", "*.json"))):
        bk = os.path.basename(os.path.dirname(p))
        if bk in skip_dirs:
            continue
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
                    if not surf or not surf[0].isupper():
                        continue
                    prefixes = GREEK_NAME_SPLITS[tok[1]][4]
                    ns = norm_grc(surf)
                    if not any(ns.startswith(pref) for pref in prefixes):
                        continue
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

    with open(lex_path, "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))
    changed_files.add("data/lexicon.json")

    dict_buckets = {}
    forms_buckets = {}
    for old_id, (lem, gloss, tr, beta, _) in GREEK_NAME_SPLITS.items():
        nid = old_to_new[old_id]
        b = nid // 100
        dp = os.path.join(DATA, "dict", f"{b}.json")
        fp = os.path.join(DATA, "forms", f"{b}.json")
        if b not in dict_buckets:
            dict_buckets[b] = json.load(open(dp, "r", encoding="utf-8")) if os.path.exists(dp) else {}
        if b not in forms_buckets:
            forms_buckets[b] = json.load(open(fp, "r", encoding="utf-8")) if os.path.exists(fp) else {}
        dict_buckets[b][str(nid)] = {"g": gloss, "s": [gloss]}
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

    off_path = os.path.join(ROOT, "offline-files.json")
    if os.path.exists(off_path):
        off = json.load(open(off_path, "r", encoding="utf-8"))
        files_map = off.get("files", {})
        for rel in sorted(changed_files):
            ap = os.path.join(ROOT, rel)
            files_map[rel] = [os.path.getsize(ap), sha16(ap)]
        with open(off_path, "w", encoding="utf-8") as f:
            json.dump(off, f, ensure_ascii=False, separators=(",", ":"))

    print(f"FIXED 12 Greek LXX proper names ({total_repointed} tokens repointed, {len(changed_files)} files updated).")
    for old_id, (lem, gloss, *_) in GREEK_NAME_SPLITS.items():
        nid = old_to_new[old_id]
        cnt = sum(v[0] for v in new_forms[nid].values())
        print(f"  {old_id} -> {nid}: {lem} ({gloss}) [{cnt} occurrences]")


if __name__ == "__main__":
    main()
