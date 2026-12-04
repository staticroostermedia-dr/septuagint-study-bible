#!/usr/bin/env python3
"""
Link untagged Clementine/Ecclesiastical Latin tokens containing œ or æ
across data/vul/*/*.json to their Classical Latin lemmas in data/latlex.json
(or add missing non-proper-name Classical lemmas to latlex, ls, and letym),
and sync data/lcx/*/*.json where li == -1.
"""
import glob
import gzip
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"
LAT_DUMP = "/tmp/lat_kaikki.jsonl.gz"

sys.path.insert(0, f"{ROOT}/build/tools")
import build_etym_all as bea

KAIKKI_POS = {
    "noun": "NOUN",
    "verb": "VERB",
    "adj": "ADJ",
    "adv": "ADV",
    "pron": "PRON",
    "det": "DET",
    "num": "NUM",
    "prep": "ADP",
    "conj": "CCONJ",
    "intj": "INTJ",
    "particle": "PART",
    "name": "PROPN",
}

# Explicit Ecclesiastical -> Classical lemma overrides for forms that don't have
# a direct Kaikki form_of entry (e.g. deponent -mini imperatives, o->u shifts, etc.)
MANUAL_FORM_TO_LEMMA = {
    "adolescentiae": "adulescentia",
    "adolescentia": "adulescentia",
    "laetamini": "laetor",
    "aemulamini": "aemulor",
    "poenitemini": "paeniteo",
    "penitemini": "paeniteo",
    "praelium": "proelium",
    "praeliandum": "proelior",
    "praeliandi": "proelior",
    "buccinae": "bucina",
    "pedissequae": "pedisequa",
    "iubilaeo": "iubilaeus",
    "iubilaeum": "iubilaeus",
    "iubilaei": "iubilaeus",
    "iubilaeus": "iubilaeus",
    "haliaeetum": "haliaeetus",
    "incastraturae": "incastratura",
}

SKIP_PROPN = {"paedatura"}

MANUAL_NEW_LEMMAS = {
    "bucina": ("būcina", "NOUN", "trumpet, horn, bugle"),
    "pedisequa": ("pedisequa", "NOUN", "female attendant, waiting-maid"),
    "iubilaeus": ("iūbilaeus", "NOUN", "the year of Jubilee (every fiftieth year)"),
    "haliaeetus": ("haliaeetus", "NOUN", "osprey, sea eagle"),
    "incastratura": ("incastrātūra", "NOUN", "joint, mortise, tenon"),
}


def lnorm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("æ", "ae").replace("œ", "oe").replace("j", "i").replace("v", "u")
    return re.sub(r"[^a-z]", "", s)


def generate_classical_variants(word: str):
    """Generate Classical Latin spelling candidates for a word containing œ or æ."""
    raw = unicodedata.normalize("NFD", word)
    raw = "".join(c for c in raw if unicodedata.category(c) != "Mn").lower()
    raw = raw.replace("j", "i").replace("v", "u")
    raw = re.sub(r"[^a-zæœ]", "", raw)

    cands = [raw.replace("æ", "ae").replace("œ", "oe")]

    def expand(s):
        out = {s}
        if "œ" in s:
            nxt = set()
            for x in out:
                for rep in ("oe", "e", "ae"):
                    nxt.add(x.replace("œ", rep, 1))
            res = set()
            for x in nxt:
                res.update(expand(x))
            return res
        if "æ" in s:
            nxt = set()
            for x in out:
                for rep in ("ae", "e", "oe"):
                    nxt.add(x.replace("æ", rep, 1))
            res = set()
            for x in nxt:
                res.update(expand(x))
            return res
        return out

    for v in sorted(expand(raw)):
        if v not in cands:
            cands.append(v)

    extra = []
    for c in cands:
        if "ceremon" in c:
            extra.append(c.replace("ceremon", "caerimon"))
            extra.append(c.replace("ceremon", "cerimon"))
        if "caeremon" in c:
            extra.append(c.replace("caeremon", "caerimon"))
        if "poenit" in c:
            extra.append(c.replace("poenit", "paenit"))
        if "penit" in c:
            extra.append(c.replace("penit", "paenit"))
    for e in extra:
        if e not in cands:
            cands.append(e)
    return cands


def main():
    latlex = json.load(open(f"{ROOT}/data/latlex.json", encoding="utf-8"))
    latmorph = json.load(open(f"{ROOT}/data/latmorph.json", encoding="utf-8"))

    ls_files = {}
    ls_all = {}
    max_lsid = 0
    for p in sorted(glob.glob(f"{ROOT}/data/ls/*.json")):
        d = json.load(open(p, encoding="utf-8"))
        ls_files[p] = d
        ls_all.update(d)
        for k in d:
            if int(k) > max_lsid:
                max_lsid = int(k)

    letym_files = {}
    for p in sorted(glob.glob(f"{ROOT}/data/letym/*.json")):
        letym_files[p] = json.load(open(p, encoding="utf-8"))

    lem_to_li = {}
    for li, (lem, pos, lsid) in enumerate(latlex):
        k = lnorm(lem)
        if not k:
            continue
        prev = lem_to_li.get(k)
        if prev is None or (latlex[prev][1] == "PROPN" and pos != "PROPN"):
            lem_to_li[k] = li
        if lsid != -1 and str(lsid) in ls_all:
            hk = lnorm(re.sub(r"[-^]", "", ls_all[str(lsid)][0]))
            if hk and hk not in lem_to_li:
                lem_to_li[hk] = li

    pos_default_mi = {}
    for mi, code in enumerate(latmorph):
        pos = code.split("|")[0]
        if pos not in pos_default_mi or len(code) < len(latmorph[pos_default_mi[pos]]):
            pos_default_mi[pos] = mi

    vul_files = sorted(glob.glob(f"{ROOT}/data/vul/*/*.json"))
    form_counts = defaultdict(Counter)
    for p in vul_files:
        for row in json.load(open(p, encoding="utf-8")):
            for t in row[3] or ():
                if len(t) >= 3:
                    k = lnorm(t[0])
                    if k:
                        form_counts[k][(t[1], t[2])] += 1
    vul_best = {k: cnt.most_common(1)[0][0] for k, cnt in form_counts.items()}

    # Load Kaikki Latin form_of/alt_of chains + lemma glosses & etymologies
    print("Scanning Kaikki Latin...")
    form_to_refs = defaultdict(list)
    lemma_info = {}
    with gzip.open(LAT_DUMP, "rt", encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
            except Exception:
                continue
            w = d.get("word", "")
            wk = lnorm(w)
            if not wk:
                continue
            pos = KAIKKI_POS.get(d.get("pos", ""), "NOUN")
            senses = d.get("senses") or ()
            refs = []
            first_gloss = ""
            for s in senses:
                if not first_gloss and s.get("glosses"):
                    g = s["glosses"][0]
                    if not re.match(
                        r"^(inflection|form|alternative|dative|ablative|genitive|accusative|nominative|vocative|plural|singular|feminine|masculine|neuter|first|second|third|present|past|future|perfect|imperfect|pluperfect|subjunctive|imperative|passive|active|participle)\b",
                        g,
                        re.I,
                    ):
                        first_gloss = g
                for key in ("form_of", "alt_of"):
                    for ref in s.get(key) or ():
                        rw = ref.get("word") if isinstance(ref, dict) else ""
                        rk = lnorm(rw)
                        if rk and rk != wk and rk not in refs:
                            refs.append(rk)
            if refs:
                form_to_refs[wk].extend(r for r in refs if r not in form_to_refs[wk])
            if first_gloss:
                raw_e = d.get("etymology_text") or ""
                etym = bea.clean_etym(raw_e, "Latin", w, is_greek=False) if raw_e else ""
                prev = lemma_info.get(wk)
                if prev is None or (prev["pos"] == "PROPN" and pos != "PROPN") or (not prev["etym"] and etym):
                    lemma_info[wk] = {
                        "word": w,
                        "pos": pos,
                        "gloss": first_gloss[:140],
                        "etym": etym,
                    }

    ls_dirty = set()
    letym_dirty = set()
    new_lemmas_start = len(latlex)

    def get_or_create_li(lk: str):
        nonlocal max_lsid
        if lk in lem_to_li:
            return lem_to_li[lk]
        if lk in MANUAL_NEW_LEMMAS:
            head, pos, gloss = MANUAL_NEW_LEMMAS[lk]
            etym = lemma_info.get(lk, {}).get("etym", "")
        else:
            info = lemma_info.get(lk)
            if not info or info["pos"] == "PROPN" or not info["gloss"]:
                return None
            head, pos, gloss, etym = info["word"], info["pos"], info["gloss"], info["etym"]

        max_lsid += 1
        lsid = max_lsid
        bpath = f"{ROOT}/data/ls/{lsid // 500}.json"
        if bpath not in ls_files:
            ls_files[bpath] = {}
        ls_files[bpath][str(lsid)] = [head, gloss, 0]
        ls_dirty.add(bpath)

        li = len(latlex)
        latlex.append([lk, pos, lsid])
        lem_to_li[lk] = li

        if etym:
            epath = f"{ROOT}/data/letym/{li // 500}.json"
            if epath not in letym_files:
                letym_files[epath] = {}
            letym_files[epath][str(li)] = {"t": etym, "d": []}
            letym_dirty.add(epath)
        return li

    def resolve_candidate(c: str):
        # 0. Explicit Ecclesiastical override
        if c in MANUAL_FORM_TO_LEMMA:
            target = MANUAL_FORM_TO_LEMMA[c]
            li = get_or_create_li(target)
            if li is not None:
                return (li, pos_default_mi.get(latlex[li][1], 0))
        # 1. Exact Vulgate tagged form
        if c in vul_best:
            return vul_best[c]
        # 2. Direct latlex lemma
        if c in lem_to_li:
            li = lem_to_li[c]
            return (li, pos_default_mi.get(latlex[li][1], 0))
        # 3. 1-3 hop Kaikki form_of/alt_of -> existing latlex
        seen = {c}
        ordered = [c]
        frontier = [c]
        for _ in range(3):
            nxt = []
            for x in frontier:
                for r in form_to_refs.get(x, ()):
                    if r in lem_to_li:
                        li = lem_to_li[r]
                        return (li, pos_default_mi.get(latlex[li][1], 0))
                    if r not in seen:
                        seen.add(r)
                        ordered.append(r)
                        nxt.append(r)
            frontier = nxt
        # 4. Create new non-PROPN Classical lemma from Kaikki (prefer deepest lemma target)
        for x in reversed(ordered):
            if x in lemma_info and lemma_info[x]["pos"] != "PROPN":
                li = get_or_create_li(x)
                if li is not None:
                    return (li, pos_default_mi.get(latlex[li][1], 0))
        return None

    def resolve_word(word: str):
        if lnorm(word) in SKIP_PROPN:
            return None
        for c in generate_classical_variants(word):
            res = resolve_candidate(c)
            if res is not None:
                return res
            for enc in ("que", "ue", "ne"):
                if len(c) > len(enc) + 2 and c.endswith(enc):
                    res = resolve_candidate(c[: -len(enc)])
                    if res is not None:
                        return res
        return None

    # Apply across data/vul/*/*.json for untagged tokens containing œ or æ
    linked = 0
    still = 0
    files_changed = 0
    lcx_updated = 0
    remaining = Counter()

    for p in vul_files:
        rows = json.load(open(p, encoding="utf-8"))
        changed = False
        parts = p.split("/")
        vb, ch = parts[-2], parts[-1][:-5]
        lcx_p = f"{ROOT}/data/lcx/{vb}/{ch}.json"
        lcx = json.load(open(lcx_p, encoding="utf-8")) if os.path.exists(lcx_p) else None
        lcx_changed = False

        for row in rows:
            v = str(row[0])
            vcx = lcx.get(v) if lcx else None
            for idx, t in enumerate(row[3] or ()):
                if len(t) >= 3:
                    continue
                w = t[0]
                if "œ" not in w.lower() and "æ" not in w.lower():
                    continue
                res = resolve_word(w)
                if res is not None:
                    li, mi = res
                    row[3][idx] = [w, li, mi]
                    changed = True
                    linked += 1
                    if vcx and str(idx) in vcx and vcx[str(idx)][3] == -1:
                        vcx[str(idx)][3] = li
                        lcx_changed = True
                        lcx_updated += 1
                else:
                    still += 1
                    remaining[w.lower()] += 1

        if changed:
            json.dump(rows, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
            files_changed += 1
        if lcx_changed and lcx is not None:
            json.dump(lcx, open(lcx_p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    if len(latlex) > new_lemmas_start:
        json.dump(latlex, open(f"{ROOT}/data/latlex.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for p in ls_dirty:
        json.dump(ls_files[p], open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for p in letym_dirty:
        json.dump(letym_files[p], open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    print(f"Linked {linked} Ecclesiastical œ/æ tokens across {files_changed} Vulgate files (updated {lcx_updated} lcx links).")
    print(f"Added {len(latlex) - new_lemmas_start} new Classical Latin lemmas to latlex/ls/letym.")
    print(f"Remaining untagged œ/æ tokens (mostly proper names): {still} ({len(remaining)} unique forms)")
    print("Top 15 remaining:", remaining.most_common(15))

    # Spot-check 1 Esdras 3:1 (ES3/3.json)
    es3 = json.load(open(f"{ROOT}/data/vul/ES3/3.json", encoding="utf-8"))
    for t in es3[0][3]:
        if "œ" in t[0].lower():
            li = t[1] if len(t) >= 3 else None
            lsid = latlex[li][2] if li is not None else -1
            ls_entry = ls_files.get(f"{ROOT}/data/ls/{lsid // 500}.json", {}).get(str(lsid)) if lsid != -1 else None
            print("Spot-check 1 Esdras 3:1:", t, "->", latlex[li] if li is not None else None, "LS:", ls_entry)


if __name__ == "__main__":
    main()
