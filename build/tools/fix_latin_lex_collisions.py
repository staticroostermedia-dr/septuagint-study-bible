#!/usr/bin/env python3
"""
Fix Latin Vulgate lexicon/lemmatization collisions across data/vul/*/*.json,
data/latlex.json, data/ls/*.json, data/lforms/*.json, and offline-files.json:

Part A: Split 7 biblical proper names mislinked to common Latin nouns/adjectives:
  - Josue / Iosue (off ius 'law')
  - Paulus / Pauli / Paule / Paulo / Paulum (off paulus 'little')
  - Levi (off leuis 'light/trivial')
  - Asa / Asaæ, Aram, Ara (off ara 'altar')
  - Abram (off abra 'maid')

Part B: Repair all 81 blank-gloss PROPN entries that occur lowercase (~2,957 tokens):
  - B1: Case-sensitive splits for mixed proper-name/common-word entries
        (Aeneas/aeneus, Media/medius, Gaza/gaza, Cilicia/cilicium)
  - B2: Repoint inflected/duplicate blank PROPNs directly to existing canonical
        latlex entries (preserving full Lewis & Short, paradigms, etymology, descendants)
  - B3: Fix standalone blank PROPN lemmas/POS in place and add concise data/ls/ entries

Idempotent: safe to re-run on both public-main and dev-site.
"""

import glob
import hashlib
import json
import os
from collections import Counter

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LATLEX_PATH = os.path.join(REPO, "data", "latlex.json")
LS_DIR = os.path.join(REPO, "data", "ls")
LFORMS_DIR = os.path.join(REPO, "data", "lforms")
VUL_DIR = os.path.join(REPO, "data", "vul")
OFFLINE_PATH = os.path.join(REPO, "offline-files.json")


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


def find_or_create_latlex(latlex, ls_buckets, state, lemma, pos, headword, gloss, src=2):
    for i, entry in enumerate(latlex):
        if entry[0] == lemma and entry[1] == pos and entry[2] is not None and entry[2] >= 0:
            return i
    lsid = alloc_ls(ls_buckets, state, headword, gloss, src=src)
    latlex.append([lemma, pos, lsid])
    return len(latlex) - 1


def find_existing_latlex(latlex, ls_all_keys, lemma_lower, preferred_pos=None):
    hits = []
    for i, (lem, pos, lsid) in enumerate(latlex):
        if lem.lower() == lemma_lower and lsid is not None and lsid >= 0 and lsid in ls_all_keys:
            if preferred_pos is None or pos == preferred_pos:
                hits.append(i)
    if hits:
        return hits[0]
    for i, (lem, pos, lsid) in enumerate(latlex):
        if lem.lower() == lemma_lower and lsid is not None and lsid >= 0 and lsid in ls_all_keys:
            return i
    return None


def main():
    latlex = json.load(open(LATLEX_PATH, encoding="utf-8"))
    ls_buckets, max_lsid = load_ls_buckets()
    ls_all_keys = {int(k) for b in ls_buckets.values() for k in b}
    state = {"max_lsid": max_lsid, "dirty_ls": set()}

    # ------------------------------------------------------------------
    # PART A: Split 7 biblical proper names off common nouns/adjectives
    # ------------------------------------------------------------------
    # (old_lemma_lower, surf_set) -> (new_lemma, pos, headword, gloss)
    PART_A_SPECS = [
        ("ius", {"Josue", "Iosue"}, "Josue", "PROPN", "Jŏsŭe", "Joshua"),
        ("paulus", {"Paulus", "Pauli", "Paule", "Paulo", "Paulum"}, "Paulus", "PROPN", "Paulus", "Paul"),
        ("leuis", {"Levi"}, "Levi", "PROPN", "Lēvi", "Levi"),
        ("ara", {"Asa", "Asaæ"}, "Asa", "PROPN", "Ăsa", "Asa"),
        ("ara", {"Aram"}, "Aram", "PROPN", "Ăram", "Aram"),
        ("ara", {"Ara"}, "Ara", "PROPN", "Ăra", "Ara; Hara"),
        ("abra", {"Abram"}, "Abram", "PROPN", "Ăbram", "Abram"),
    ]

    # Map old_li -> list of (surf_set, new_li, label)
    surf_repoints = {}
    affected_lis = set()

    for old_lem_lower, surf_set, new_lem, new_pos, headword, gloss in PART_A_SPECS:
        old_li = find_existing_latlex(latlex, ls_all_keys, old_lem_lower)
        if old_li is None:
            print(f"WARNING: Could not find old lemma '{old_lem_lower}' in latlex")
            continue
        new_li = find_or_create_latlex(latlex, ls_buckets, state, new_lem, new_pos, headword, gloss, src=2)
        surf_repoints.setdefault(old_li, []).append((surf_set, new_li, new_lem))
        affected_lis.add(old_li)
        affected_lis.add(new_li)

    # ------------------------------------------------------------------
    # PART B: Repair all 81 blank-gloss PROPN entries with lowercase tokens
    # ------------------------------------------------------------------
    # Helper to find a blank-gloss PROPN entry by exact lemma (case-sensitive)
    def find_blank_propn(exact_lemma):
        for i, (lem, pos, lsid) in enumerate(latlex):
            if lem == exact_lemma and pos == "PROPN" and (lsid is None or lsid < 0):
                return i
        return None

    # B1: Case-sensitive splits for mixed proper-name / common-word entries
    cilicium_li = find_existing_latlex(latlex, ls_all_keys, "cilicium", "NOUN")
    if cilicium_li is None:
        cilicium_li = find_or_create_latlex(
            latlex, ls_buckets, state, "cilicium", "NOUN", "cĭlĭcĭum", "haircloth, sackcloth", src=2
        )

    MIXED_SPECS = [
        ("Aeneas", "aeneus", "ADJ", "Ænēas", "Aeneas"),
        ("Media", "medius", "ADJ", "Mēdia", "Media"),
        ("Gaza", "gaza", "NOUN", "Gāza", "Gaza"),
        ("Cilicia", None, None, "Cĭlĭcia", "Cilicia"),
    ]
    mixed_lower_repoints = {}  # old_li -> target_li for lowercase tokens
    for exact_lem, target_lem, target_pos, cap_hw, cap_gloss in MIXED_SPECS:
        old_li = find_blank_propn(exact_lem)
        if old_li is None:
            continue
        if target_lem is not None:
            tgt_li = find_existing_latlex(latlex, ls_all_keys, target_lem, target_pos)
        else:
            tgt_li = cilicium_li
        if tgt_li is not None:
            mixed_lower_repoints[old_li] = tgt_li
            affected_lis.add(old_li)
            affected_lis.add(tgt_li)
        # Give the capitalized proper name its own clean ls gloss
        lsid = alloc_ls(ls_buckets, state, cap_hw, cap_gloss, src=2)
        latlex[old_li] = [exact_lem, "PROPN", lsid]

    # B2: Direct repoints to existing canonical latlex entries
    DIRECT_REPOINTS = {
        "Praeceptus": ("praeceptum", "NOUN"),
        "Coepit": ("coepi", "VERB"),
        "Audierunt": ("audio", "VERB"),
        "Abierunt": ("abeo", "VERB"),
        "Transierunt": ("transeo", "VERB"),
        "Nosti": ("nosco", "VERB"),
        "Nostis": ("nosco", "VERB"),
        "Hebraei": ("hebraeus", "ADJ"),
        "Hebraeam": ("hebraeus", "ADJ"),
        "Assumens": ("assumo", "VERB"),
        "Caesus": ("caedo", "VERB"),
        "Gazophylacia": ("gazophylacium", "NOUN"),
        "Hypocrita": ("hypocrita", "NOUN"),
        "Uictima": ("uictima", "NOUN"),
        "Quaesiuit": ("quaero", "VERB"),
        "Synagoga": ("synagoga", "NOUN"),
        "Sagitta": ("sagitta", "NOUN"),
        "Insidiae": ("insidiae", "NOUN"),
        "pascuus": ("pascuus", "NOUN"),
        "Iudicasti": ("iudico", "VERB"),
        "Praeualuit": ("praeualeo", "VERB"),
        "Inuenta": ("inuenio", "VERB"),
        "Laetarus": ("laetor", "VERB"),
        "Aestimatus": ("aestimo", "VERB"),
        "Scriptura": ("scriptura", "NOUN"),
        "Laeua": ("laeuus", "ADJ"),
        "Conseruasti": ("conseruo", "VERB"),
        "Electa": ("eligo", "VERB"),
        "Uisitasti": ("uisito", "VERB"),
        "Implestis": ("impleo", "VERB"),
        "Parabolae": ("parabola", "NOUN"),
        "Uulnerasti": ("uulnero", "VERB"),
        "Perius": ("pereo", "VERB"),
        "Ungula": ("ungula", "NOUN"),
        "Increpasti": ("increpo", "VERB"),
        "Sella": ("sella", "NOUN"),
        "Maxilla": ("maxilla", "NOUN"),
        "Stultissimus": ("stultus", "ADJ"),
        "Indisciplinatae": ("indisciplinatus", "ADJ"),
        "Quaesumus": ("quaeso", "VERB"),
        "Elongasti": ("elongo", "VERB"),
        "Eleuasti": ("eleuo", "VERB"),
        "Roborasti": ("roboro", "VERB"),
    }

    full_repoints = {}  # old_li -> new_li
    for exact_lem, (tgt_lem, tgt_pos) in DIRECT_REPOINTS.items():
        old_li = find_blank_propn(exact_lem)
        if old_li is None:
            continue
        tgt_li = find_existing_latlex(latlex, ls_all_keys, tgt_lem, tgt_pos)
        if tgt_li is None:
            print(f"WARNING: Could not find target '{tgt_lem}' for '{exact_lem}'")
            continue
        full_repoints[old_li] = tgt_li
        affected_lis.add(tgt_li)

    # B3: Fix standalone blank PROPN entries in place (updating lemma, POS, and adding ls)
    # exact_old_lemma -> (new_lemma, new_pos, headword, gloss)
    INPLACE_FIXES = {
        "Aeternus": ("aeternus", "ADJ", "æternus", "eternal, everlasting, perpetual"),
        "Praecipio": ("praecipio", "VERB", "præcĭpĭo", "to command, order, instruct, enjoin"),
        "Tecus": ("tecum", "PRON", "tēcum", "with you (sg.)"),
        "Uae": ("uae", "INTJ", "væ", "woe! alas!"),
        "Daemonium": ("daemonium", "NOUN", "dæmŏnĭum", "demon, evil spirit"),
        "Pharisaeus": ("pharisaeus", "NOUN", "Phărĭsæus", "Pharisee"),
        "Epistola": ("epistola", "NOUN", "ĕpistŏla", "letter, epistle"),
        "Nobiscum": ("nobiscum", "PRON", "nōbiscum", "with us"),
        "Huiuscemodi": ("huiuscemodi", "ADJ", "hūjuscĕmŏdi", "of this sort, such, of this kind"),
        "Caecus": ("caecus", "ADJ", "cæcus", "blind; dark, hidden"),
        "Chananaeus": ("Chananaeus", "ADJ", "Chănănæus", "Canaanite"),
        "Uidua": ("uidua", "NOUN", "vĭdŭa", "widow"),
        "uigesimus": ("uigesimus", "ADJ", "vīgēsĭmus", "twentieth"),
        "Setis": ("setim", "NOUN", "sētim", "acacia wood, shittim wood"),
        "Teipsus": ("teipsum", "PRON", "tēipsum", "yourself (acc. sg.)"),
        "Graecus": ("Graecus", "ADJ", "Græcus", "Greek"),
        "quisnam": ("quisnam", "PRON", "quisnam", "who? which? what?"),
        "aegyptius": ("Aegyptius", "ADJ", "Ægyptĭus", "Egyptian"),
        "Uosmetipsos": ("uosmetipsos", "PRON", "vōsmetipsōs", "yourselves (acc. pl.)"),
        "Naziraeus": ("naziraeus", "NOUN", "Năzĭræus", "Nazirite, consecrated one"),
        "Praeceptor": ("praeceptor", "NOUN", "præceptor", "teacher, master, instructor"),
        "Tertiadecima": ("tertiusdecimus", "ADJ", "tertĭusdĕcĭmus", "thirteenth"),
        "Carmel": ("Carmel", "PROPN", "Carmel", "Carmel; fruitful field, orchard"),
        "Sadducaei": ("sadducaeus", "NOUN", "Saddŭcæus", "Sadducee"),
        "Caluaria": ("caluaria", "NOUN", "calvārĭa", "skull; Calvary"),
        "Paulominus": ("paulominus", "ADV", "paulōmĭnus", "a little less, almost, nearly"),
        "Herodianus": ("Herodianus", "NOUN", "Hērōdĭānus", "Herodian, partisan of Herod"),
        "Sufferentia": ("sufferentia", "NOUN", "suffĕrentĭa", "endurance, patience, forbearance"),
    }

    inplace_li_map = {}  # exact_old_lemma -> li
    for exact_lem, (new_lem, new_pos, hw, gloss) in INPLACE_FIXES.items():
        li = find_blank_propn(exact_lem)
        if li is None:
            continue
        lsid = alloc_ls(ls_buckets, state, hw, gloss, src=2)
        latlex[li] = [new_lem, new_pos, lsid]
        inplace_li_map[exact_lem] = li
        affected_lis.add(li)

    # Merge duplicates into the newly fixed B3 entries
    MERGE_INTO_B3 = {
        "Praecepit": "Praecipio",
        "Caecius": "Caecus",
        "pharisaeus": "Pharisaeus",
        "Uigesima": "uigesimus",
        "Uigesimus": "uigesimus",
        "Aegyptius": "aegyptius",
    }
    for dup_lem, target_key in MERGE_INTO_B3.items():
        dup_li = find_blank_propn(dup_lem)
        tgt_li = inplace_li_map.get(target_key)
        if dup_li is not None and tgt_li is not None:
            full_repoints[dup_li] = tgt_li
            affected_lis.add(tgt_li)

    # ------------------------------------------------------------------
    # Walk all data/vul/*/*.json and apply repoints + collect lforms data
    # ------------------------------------------------------------------
    modified_files = set()
    repoint_counts = Counter()
    forms_by_li = {}  # li -> Counter of (surf, mi) -> count, and first ref

    vul_paths = sorted(glob.glob(os.path.join(VUL_DIR, "*", "*.json")))
    for path in vul_paths:
        bk = os.path.basename(os.path.dirname(path))
        ch = os.path.basename(path).replace(".json", "")
        verses = json.load(open(path, encoding="utf-8"))
        changed = False
        for v in verses:
            vnum = v[0]
            for tok in v[3]:
                if len(tok) < 2 or tok[1] is None:
                    continue
                surf, li = tok[0], tok[1]
                new_li = None

                if li in surf_repoints:
                    for sset, target_li, label in surf_repoints[li]:
                        if surf in sset:
                            new_li = target_li
                            repoint_counts[f"PartA:{label}"] += 1
                            break
                elif li in mixed_lower_repoints:
                    if surf and surf[0].islower():
                        new_li = mixed_lower_repoints[li]
                        repoint_counts[f"PartB1:{latlex[new_li][0]}"] += 1
                elif li in full_repoints:
                    new_li = full_repoints[li]
                    repoint_counts[f"PartB2/3:{latlex[new_li][0]}"] += 1

                if new_li is not None and new_li != li:
                    tok[1] = new_li
                    li = new_li
                    changed = True

                if li in affected_lis:
                    mi = tok[2] if len(tok) > 2 else 0
                    entry = forms_by_li.setdefault(li, {})
                    key = (surf, mi)
                    if key not in entry:
                        entry[key] = [0, f"{bk}|{ch}|{vnum}"]
                    entry[key][0] += 1

        if changed:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(verses, f, ensure_ascii=False, separators=(",", ":"))
            modified_files.add(os.path.relpath(path, REPO))

    # Write latlex.json
    with open(LATLEX_PATH, "w", encoding="utf-8") as f:
        json.dump(latlex, f, ensure_ascii=False, separators=(",", ":"))
    modified_files.add("data/latlex.json")

    # Write dirty ls buckets
    for bnum in sorted(state["dirty_ls"]):
        bpath = os.path.join(LS_DIR, f"{bnum}.json")
        with open(bpath, "w", encoding="utf-8") as f:
            json.dump(ls_buckets[bnum], f, ensure_ascii=False, separators=(",", ":"))
        modified_files.add(f"data/ls/{bnum}.json")

    # Update lforms buckets for all affected_lis
    lforms_buckets_dirty = {}
    for li in sorted(affected_lis):
        bnum = li // 500
        if bnum not in lforms_buckets_dirty:
            bpath = os.path.join(LFORMS_DIR, f"{bnum}.json")
            if os.path.exists(bpath):
                lforms_buckets_dirty[bnum] = json.load(open(bpath, encoding="utf-8"))
            else:
                lforms_buckets_dirty[bnum] = {}
        entries = forms_by_li.get(li, {})
        if entries:
            rows = sorted(
                [[surf, mi, cnt, ref] for (surf, mi), (cnt, ref) in entries.items()],
                key=lambda r: (-r[2], r[0]),
            )
            lforms_buckets_dirty[bnum][str(li)] = rows

    for bnum, data in sorted(lforms_buckets_dirty.items()):
        bpath = os.path.join(LFORMS_DIR, f"{bnum}.json")
        with open(bpath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        modified_files.add(f"data/lforms/{bnum}.json")

    # Update offline-files.json hashes
    if os.path.exists(OFFLINE_PATH):
        offline = json.load(open(OFFLINE_PATH, encoding="utf-8"))
        updated_hashes = 0
        if isinstance(offline, dict) and "files" in offline and isinstance(offline["files"], dict):
            files_map = offline["files"]
            for rel in sorted(modified_files):
                abs_p = os.path.join(REPO, rel)
                if os.path.exists(abs_p):
                    h = hashlib.sha256(open(abs_p, "rb").read()).hexdigest()[:16]
                    if files_map.get(rel) != h:
                        files_map[rel] = h
                        updated_hashes += 1
            with open(OFFLINE_PATH, "w", encoding="utf-8") as f:
                json.dump(offline, f, ensure_ascii=False, separators=(",", ":"))
        elif isinstance(offline, list):
            # Some versions store a list of paths
            existing = set(offline)
            for rel in sorted(modified_files):
                if rel not in existing:
                    offline.append(rel)
                    updated_hashes += 1
            if updated_hashes:
                with open(OFFLINE_PATH, "w", encoding="utf-8") as f:
                    json.dump(offline, f, ensure_ascii=False, separators=(",", ":"))
        print(f"Updated offline-files.json ({updated_hashes} entries)")

    print(f"Modified {len(modified_files)} files total.")
    print(f"In-place B3 fixes: {len(inplace_li_map)}")
    print(f"Total repointed tokens: {sum(repoint_counts.values())}")
    for k, v in repoint_counts.most_common(30):
        print(f"  {k:30s}: {v}")


if __name__ == "__main__":
    main()
