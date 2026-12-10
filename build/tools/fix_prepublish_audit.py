#!/usr/bin/env python3
"""
Pre-publish audit fixer (idempotent; safe for both public-main and dev-site):
  1. Fill the 3 empty Latin verses in data/votd.json (Jdt 8:27, Sir 45:26, Jdt 8:29)
     and sync to gallicantus-android assets if present.
  2. Tag all 36 untagged forms (105 tokens) in data/vul/JHN/1..21.json with proper
     latlex, data/ls/, data/lforms/, and latmorph indices (bringing Latin John
     Workbook & Reader token resolution to 100.00%).
  3. Repair offline-files.json so EVERY entry uses the exact [byte_size, sha256[:16]]
     tuple format expected by sw.js.
"""

import glob
import hashlib
import json
import os
import shutil

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LATLEX_PATH = os.path.join(REPO, "data", "latlex.json")
LATMORPH_PATH = os.path.join(REPO, "data", "latmorph.json")
LS_DIR = os.path.join(REPO, "data", "ls")
LFORMS_DIR = os.path.join(REPO, "data", "lforms")
VUL_JHN_DIR = os.path.join(REPO, "data", "vul", "JHN")
VOTD_PATH = os.path.join(REPO, "data", "votd.json")
OFFLINE_PATH = os.path.join(REPO, "offline-files.json")
ANDROID_VOTD = "/Users/babble/.gemini/antigravity/scratch/gallicantus-android/app/src/main/assets/votd.json"


def load_ls_buckets():
    buckets = {}
    max_lsid = -1
    for path in sorted(glob.glob(os.path.join(LS_DIR, "*.json"))):
        bnum = int(os.path.basename(path).replace(".json", ""))
        data = json.load(open(path, encoding="utf-8"))
        buckets[bnum] = data
        for k in data:
            ik = int(k)
            if ik > max_lsid:
                max_lsid = ik
    return buckets, max_lsid


def alloc_ls(ls_buckets, state, headword, gloss, src=2):
    state["max_lsid"] += 1
    lsid = state["max_lsid"]
    bnum = lsid // 500
    if bnum not in ls_buckets:
        ls_buckets[bnum] = {}
    ls_buckets[bnum][str(lsid)] = [headword, gloss, src]
    state["dirty_ls"].add(bnum)
    return lsid


def ensure_lemma(latlex, ls_buckets, state, lemma, pos, headword, gloss):
    # Check for existing exact or case-insensitive match with valid ls
    for i, (lem, p, lsid) in enumerate(latlex):
        if lem.lower() == lemma.lower() and lsid is not None and lsid >= 0:
            return i
    # Check for existing blank-ls entry with exact lemma (e.g. Iudas)
    for i, (lem, p, lsid) in enumerate(latlex):
        if lem.lower() == lemma.lower() and (lsid is None or lsid < 0):
            new_lsid = alloc_ls(ls_buckets, state, headword, gloss, src=2)
            latlex[i] = [lemma, pos, new_lsid]
            return i
    new_lsid = alloc_ls(ls_buckets, state, headword, gloss, src=2)
    latlex.append([lemma, pos, new_lsid])
    return len(latlex) - 1


def fix_votd():
    votd = json.load(open(VOTD_PATH, encoding="utf-8"))
    fills = {
        ("Jdt", "8", "27"): "sed reputantes peccatis nostris hæc ipsa supplicia minora esse flagella Domini, quibus quasi servi corripimur ad emendationem, et non ad perditionem nostram evenisse credamus.",
        ("Sir", "45", "26"): "ut daret sapientiam in cor nostrum, judicare gentem suam in justitia, ne abolerentur bona ipsorum: et gloriam ipsorum in gentem eorum æternam fecit.",
        ("Jdt", "8", "29"): "Nunc ergo ora pro nobis, quoniam mulier sancta es, et timens Deum.",
    }
    filled = 0
    for row in votd:
        key = (str(row[0]), str(row[1]), str(row[2]))
        if key in fills and (not row[5] or not str(row[5]).strip()):
            row[5] = fills[key]
            filled += 1
    if filled:
        with open(VOTD_PATH, "w", encoding="utf-8") as f:
            json.dump(votd, f, ensure_ascii=False, separators=(",", ":"))
    if os.path.exists(os.path.dirname(ANDROID_VOTD)):
        shutil.copy2(VOTD_PATH, ANDROID_VOTD)
    print(f"VOTD: filled {filled} empty Latin verses (synced to Android assets).")


def fix_vul_jhn():
    latlex = json.load(open(LATLEX_PATH, encoding="utf-8"))
    latmorph = json.load(open(LATMORPH_PATH, encoding="utf-8"))
    mi_map = {m: i for i, m in enumerate(latmorph)}
    ls_buckets, max_lsid = load_ls_buckets()
    state = {"max_lsid": max_lsid, "dirty_ls": set()}

    # Define lemmas for all 36 untagged JHN forms
    LEMMAS = {
        "Petrus": ("Petrus", "PROPN", "Petrus", "Peter"),
        "Joannes": ("Joannes", "PROPN", "Jōannes", "John"),
        "Philippus": ("Philippus", "PROPN", "Phĭlippus", "Philip"),
        "Moyses": ("Moyses", "PROPN", "Mōysēs", "Moses"),
        "Didymus": ("Didymus", "PROPN", "Dĭdўmus", "Didymus, Thomas (the Twin)"),
        "Nazareth": ("Nazareth", "PROPN", "Năzărĕth", "Nazareth"),
        "Samaritanus": ("Samaritanus", "PROPN", "Sămărītānus", "Samaritan"),
        "David": ("David", "PROPN", "Dāvīd", "David"),
        "Salim": ("Salim", "PROPN", "Sălim", "Salim, Aenon"),
        "Salomon": ("Salomon", "PROPN", "Sălŏmōn", "Solomon"),
        "Iudas": ("Iudas", "PROPN", "Jūdas", "Judas, Judah"),
        "Lithostrotos": ("Lithostrotos", "PROPN", "Lĭthostrōtos", "Lithostrotos, the Stone Pavement"),
        "nummularius": ("nummularius", "NOUN", "nummŭlārĭus", "money-changer, banker"),
        "probaticus": ("probaticus", "ADJ", "prŏbătĭcus", "of sheep (Sheep Pool / Probatica)"),
        "scrutor": ("scrutor", "VERB", "scrūtor", "to search, examine, investigate"),
        "intingo": ("intingo", "VERB", "intingo", "to dip in, plunge in"),
        "quatriduanus": ("quatriduanus", "ADJ", "quătrĭdŭānus", "of four days, four days dead"),
        "orphanus": ("orphanus", "NOUN", "orphănus", "orphan, one bereaved"),
        "laterna": ("laterna", "NOUN", "lăterna", "lantern, lamp"),
        "prehendo": ("prehendo", "VERB", "prĕhendo", "to seize, grasp, arrest, take"),
    }

    li_by_key = {}
    for k, (lem, pos, hw, gloss) in LEMMAS.items():
        li_by_key[k] = ensure_lemma(latlex, ls_buckets, state, lem, pos, hw, gloss)

    # Exact surface -> (lemma_key, morph_str)
    FORM_SPEC = {
        "Petrus": ("Petrus", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Petri": ("Petrus", "PROPN|Case=Gen|Gender=Masc|Number=Sing"),
        "Petrum": ("Petrus", "PROPN|Case=Acc|Gender=Masc|Number=Sing"),
        "Joannes": ("Joannes", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Joannis": ("Joannes", "PROPN|Case=Gen|Gender=Masc|Number=Sing"),
        "Joannem": ("Joannes", "PROPN|Case=Acc|Gender=Masc|Number=Sing"),
        "Joanne": ("Joannes", "PROPN|Case=Abl|Gender=Masc|Number=Sing"),
        "Philippus": ("Philippus", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Philippum": ("Philippus", "PROPN|Case=Acc|Gender=Masc|Number=Sing"),
        "Philippe": ("Philippus", "PROPN|Case=Voc|Gender=Masc|Number=Sing"),
        "Moyses": ("Moyses", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Moysi": ("Moyses", "PROPN|Case=Gen|Gender=Masc|Number=Sing"),
        "Moysen": ("Moyses", "PROPN|Case=Acc|Gender=Masc|Number=Sing"),
        "Moyse": ("Moyses", "PROPN|Case=Abl|Gender=Masc|Number=Sing"),
        "Didymus": ("Didymus", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Nazareth": ("Nazareth", "PROPN|Case=Nom|Number=Sing"),
        "Samaritanus": ("Samaritanus", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Samaritana": ("Samaritanus", "PROPN|Case=Nom|Gender=Fem|Number=Sing"),
        "Samaritani": ("Samaritanus", "PROPN|Case=Nom|Gender=Masc|Number=Plur"),
        "Samaritanorum": ("Samaritanus", "PROPN|Case=Gen|Gender=Masc|Number=Plur"),
        "Samaritanis": ("Samaritanus", "PROPN|Case=Dat|Gender=Masc|Number=Plur"),
        "David": ("David", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "Salim": ("Salim", "PROPN|Case=Nom|Number=Sing"),
        "Salomonis": ("Salomon", "PROPN|Case=Gen|Gender=Masc|Number=Sing"),
        "Judam": ("Iudas", "PROPN|Case=Acc|Gender=Masc|Number=Sing"),
        "Lithostrotos": ("Lithostrotos", "PROPN|Case=Nom|Gender=Masc|Number=Sing"),
        "numularios": ("nummularius", "NOUN|Case=Acc|Gender=Masc|Number=Plur"),
        "numulariorum": ("nummularius", "NOUN|Case=Gen|Gender=Masc|Number=Plur"),
        "probatica": ("probaticus", "ADJ|Case=Nom|Gender=Fem|Number=Sing"),
        "Scrutamini": ("scrutor", "VERB|Mood=Imp|Number=Plur|Person=2|Tense=Pres|VerbForm=Fin|Voice=Pass"),
        "intinxisset": ("intingo", "VERB|Aspect=Perf|Mood=Sub|Number=Sing|Person=3|Tense=Pqp|VerbForm=Fin|Voice=Act"),
        "quatriduanus": ("quatriduanus", "ADJ|Case=Nom|Gender=Masc|Number=Sing"),
        "orphanos": ("orphanus", "NOUN|Case=Acc|Gender=Masc|Number=Plur"),
        "laternis": ("laterna", "NOUN|Case=Abl|Gender=Fem|Number=Plur"),
        "prendiderunt": ("prehendo", "VERB|Aspect=Perf|Mood=Ind|Number=Plur|Person=3|Tense=Past|VerbForm=Fin|Voice=Act"),
        "prendidistis": ("prehendo", "VERB|Aspect=Perf|Mood=Ind|Number=Plur|Person=2|Tense=Past|VerbForm=Fin|Voice=Act"),
    }

    tagged = 0
    touched_chapters = 0
    affected_lis = set(li_by_key.values())
    for ch in range(1, 22):
        p = os.path.join(VUL_JHN_DIR, f"{ch}.json")
        verses = json.load(open(p, encoding="utf-8"))
        changed = False
        for v in verses:
            for idx, tok in enumerate(v[3]):
                if (len(tok) < 2 or tok[1] is None) and tok[0] in FORM_SPEC:
                    lkey, mstr = FORM_SPEC[tok[0]]
                    li = li_by_key[lkey]
                    mi = mi_map[mstr]
                    v[3][idx] = [tok[0], li, mi]
                    tagged += 1
                    changed = True
        if changed:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(verses, f, ensure_ascii=False, separators=(",", ":"))
            touched_chapters += 1

    # Save latlex.json & dirty ls buckets
    with open(LATLEX_PATH, "w", encoding="utf-8") as f:
        json.dump(latlex, f, ensure_ascii=False, separators=(",", ":"))
    for bnum in sorted(state["dirty_ls"]):
        bpath = os.path.join(LS_DIR, f"{bnum}.json")
        with open(bpath, "w", encoding="utf-8") as f:
            json.dump(ls_buckets[bnum], f, ensure_ascii=False, separators=(",", ":"))

    # Rebuild lforms across entire Vulgate for affected_lis so Declension/Conjugation tabs populate!
    forms_by_li = {}
    for path in sorted(glob.glob(os.path.join(REPO, "data", "vul", "*", "*.json"))):
        bk = os.path.basename(os.path.dirname(path))
        ch = os.path.basename(path).replace(".json", "")
        for v in json.load(open(path, encoding="utf-8")):
            vnum = v[0]
            for tok in v[3]:
                if len(tok) >= 3 and tok[1] in affected_lis:
                    li, mi = tok[1], tok[2]
                    d = forms_by_li.setdefault(li, {})
                    k = (tok[0], mi)
                    if k not in d:
                        d[k] = [0, f"{bk}|{ch}|{vnum}"]
                    d[k][0] += 1

    dirty_lf = {}
    for li in sorted(affected_lis):
        bnum = li // 500
        if bnum not in dirty_lf:
            bp = os.path.join(LFORMS_DIR, f"{bnum}.json")
            dirty_lf[bnum] = json.load(open(bp, encoding="utf-8")) if os.path.exists(bp) else {}
        entries = forms_by_li.get(li, {})
        if entries:
            dirty_lf[bnum][str(li)] = sorted(
                [[s, mi, c, r] for (s, mi), (c, r) in entries.items()],
                key=lambda x: (-x[2], x[0]),
            )
    for bnum, data in sorted(dirty_lf.items()):
        bp = os.path.join(LFORMS_DIR, f"{bnum}.json")
        with open(bp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    print(f"VUL/JHN: tagged {tagged} tokens across {touched_chapters} chapters; updated {len(dirty_lf)} lforms buckets.")


def repair_offline_files():
    offline = json.load(open(OFFLINE_PATH, encoding="utf-8"))
    fmap = offline.get("files", {})
    fixed = 0
    for rel in list(fmap.keys()):
        abs_p = os.path.join(REPO, rel)
        if not os.path.exists(abs_p):
            continue
        raw = open(abs_p, "rb").read()
        size = len(raw)
        h = hashlib.sha256(raw).hexdigest()[:16]
        val = [size, h]
        if fmap[rel] != val:
            fmap[rel] = val
            fixed += 1
    # Also ensure any newly created ls/lforms/dict/forms buckets are in offline-files.json
    for sub in ("data/ls", "data/lforms", "data/dict", "data/forms"):
        for abs_p in sorted(glob.glob(os.path.join(REPO, sub, "*.json"))):
            rel = os.path.relpath(abs_p, REPO)
            raw = open(abs_p, "rb").read()
            val = [len(raw), hashlib.sha256(raw).hexdigest()[:16]]
            if fmap.get(rel) != val:
                fmap[rel] = val
                fixed += 1
    offline["files"] = fmap
    with open(OFFLINE_PATH, "w", encoding="utf-8") as f:
        json.dump(offline, f, ensure_ascii=False, separators=(",", ":"))
    print(f"offline-files.json: repaired/updated {fixed} entries to exact [size, sha16] format.")


if __name__ == "__main__":
    fix_votd()
    fix_vul_jhn()
    repair_offline_files()
