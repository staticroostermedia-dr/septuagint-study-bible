#!/usr/bin/env python3
"""
Pass 2 Ecclesiastical -> Classical Latin linker for remaining untagged
non-proper-name Vulgate tokens (consonant/vowel spelling variants like
sepulchro->sepulcrum, intelligere->intellego, solemn*->sollemnis,
littore->litus, obedierunt->oboedio, clypeos->clipeus, enclitics, etc.).
"""
import glob
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict

ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"


def lnorm(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("æ", "ae").replace("œ", "oe").replace("j", "i").replace("v", "u")
    return re.sub(r"[^a-z]", "", s)


# Ordered prefix -> Classical lemma (checked against normalized lowercase u/i form)
PREFIX_TO_LEMMA = [
    ("intelligentia", "intelligentia"),
    ("intellig", "intellego"),
    ("negligentia", "neglegentia"),
    ("neglig", "neglego"),
    ("sepulchr", "sepulcrum"),
    ("solemnitat", "solemnitas"),
    ("solemn", "sollemnis"),
    ("littor", "litus"),
    ("buccin", "bucina"),
    ("sexcent", "sescenti"),
    ("trigesim", "tricesimus"),
    ("uigesim", "uicesimus"),
    ("abiiss", "abeo"),
    ("rediiss", "redeo"),
    ("transiiss", "transeo"),
    ("exiiss", "exeo"),
    ("circui", "circumeo"),
    ("conspers", "conspergo"),
    ("repulist", "repello"),
    ("repul", "repello"),
    ("custodist", "custodio"),
    ("inclyt", "inclutus"),
    ("obedienti", "oboedientia"),
    ("obedi", "oboedio"),
    ("dition", "dicio"),
    ("ariol", "hariolus"),
    ("aruspic", "haruspex"),
    ("clype", "clipeus"),
    ("myrrh", "murra"),
    ("hyssop", "hyssopum"),
    ("annuntia", "adnuntio"),
    ("contremu", "contremisco"),
    ("spiritual", "spiritalis"),
    ("diuersori", "diuersorium"),
    ("comessation", "comissatio"),
    ("adolescentior", "adulescens"),
    ("adolescenti", "adulescentia"),
    ("insidiat", "insidior"),
    ("ruminat", "rumino"),
    ("retiacul", "retiaculum"),
    ("salsissim", "salsus"),
    ("calend", "kalendae"),
    ("superhumeral", "superhumerale"),
    ("pomari", "pomarium"),
    ("coarct", "coarto"),
    ("lacrym", "lacrima"),
    ("lachrym", "lacrima"),
    ("charitat", "caritas"),
    ("scrutab", "scrutor"),
    ("esurii", "esurio"),
    ("liniui", "lino"),
]

EXACT_TO_LEMMA = {
    "nosse": "nosco",
    "nossent": "nosco",
    "nosset": "nosco",
    "nossetis": "nosco",
    "norunt": "nosco",
    "sanguinum": "sanguis",
    "affuit": "adsum",
    "faucibus": "faux",
    "quorumdam": "quidam",
    "quarumdam": "quidam",
    "ingredimini": "ingredior",
    "egredimini": "egredior",
    "progredimini": "progredior",
    "loquimini": "loquor",
    "sequimini": "sequor",
    "patimini": "patior",
    "mentimini": "mentior",
    "metimini": "metior",
    "ephi": "epha",
    "ephod": "ephod",
    "coro": "corus",
    "coros": "corus",
    "theraphim": "theraphim",
    "sartatecta": "sartatecta",
    "tertiodecimo": "tertiusdecimus",
    "execratione": "exsecratio",
    "execrationem": "exsecratio",
    "execrationis": "exsecratio",
}

# Only used if the lemma is not already in data/latlex.json
MANUAL_NEW_LEMMAS = {
    "superhumerale": ("superhumerāle", "NOUN", "ephod; priestly shoulder garment worn over the tunic"),
    "epha": ("epha", "NOUN", "ephah (ancient Hebrew dry measure, about a bushel)"),
    "ephod": ("ephod", "NOUN", "ephod (sacred vestment worn by the Hebrew high priest)"),
    "corus": ("corus", "NOUN", "kor / homer (large Hebrew dry and liquid measure)"),
    "theraphim": ("theraphim", "NOUN", "teraphim (household idols or images)"),
    "sartatecta": ("sarta tēcta", "NOUN", "repairs and upkeep of buildings (lit. things patched and roofed)"),
    "retiaculum": ("rētiāculum", "NOUN", "small net, latticework, network"),
    "rumino": ("rūmino", "VERB", "to chew the cud, ruminate"),
    "hyssopum": ("hyssōpum", "NOUN", "hyssop (aromatic plant used in ritual sprinkling)"),
    "comissatio": ("cōmissātio", "NOUN", "carousing, revelry, riotous feasting"),
    "diuersorium": ("dīversōrium", "NOUN", "inn, lodging, guest-chamber"),
    "pomarium": ("pōmārium", "NOUN", "orchard, fruit-garden"),
    "tertiusdecimus": ("tertius decimus", "NUM", "thirteenth"),
    "hariolus": ("hariolus", "NOUN", "soothsayer, diviner, fortune-teller"),
    "haruspex": ("haruspex", "NOUN", "diviner, soothsayer (reader of entrails)"),
    "dicio": ("diciō", "NOUN", "dominion, authority, sway, control"),
    "inclutus": ("inclutus", "ADJ", "renowned, famous, celebrated, glorious"),
    "oboedientia": ("oboedientia", "NOUN", "obedience, submission"),
    "spiritalis": ("spīritālis", "ADJ", "spiritual, of the spirit"),
    "coarto": ("coartō", "VERB", "to press together, hem in, constrain, distress"),
}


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

    ls_dirty = set()
    new_lemmas_start = len(latlex)

    def get_or_create_li(lk: str):
        nonlocal max_lsid
        if lk in lem_to_li:
            return lem_to_li[lk]
        if lk in MANUAL_NEW_LEMMAS:
            head, pos, gloss = MANUAL_NEW_LEMMAS[lk]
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
            return li
        return None

    def resolve_base(k: str):
        if k in EXACT_TO_LEMMA:
            li = get_or_create_li(EXACT_TO_LEMMA[k])
            if li is not None:
                return (li, pos_default_mi.get(latlex[li][1], 0))
        if re.search(r"(me|te|se|nos|uos|nobis|uobis|tibi|sibi|mihi)(met)?ips", k):
            li = lem_to_li.get("ipse")
            if li is not None:
                return (li, pos_default_mi.get(latlex[li][1], 0))
        for pref, target in PREFIX_TO_LEMMA:
            if k.startswith(pref):
                li = get_or_create_li(target)
                if li is not None:
                    return (li, pos_default_mi.get(latlex[li][1], 0))
        if k in vul_best:
            return vul_best[k]
        if k in lem_to_li:
            li = lem_to_li[k]
            return (li, pos_default_mi.get(latlex[li][1], 0))
        return None

    def resolve_word(word: str):
        k = lnorm(word)
        if not k:
            return None
        res = resolve_base(k)
        if res is not None:
            return res
        # Enclitic stripping (-que, -ue, -ne)
        for enc in ("que", "ue", "ne"):
            if len(k) > len(enc) + 2 and k.endswith(enc):
                res = resolve_base(k[: -len(enc)])
                if res is not None:
                    return res
        return None

    linked = 0
    files_changed = 0
    lcx_updated = 0
    matched_forms = Counter()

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
                res = resolve_word(w)
                if res is not None:
                    li, mi = res
                    row[3][idx] = [w, li, mi]
                    changed = True
                    linked += 1
                    matched_forms[(w.lower(), latlex[li][0])] += 1
                    if vcx and str(idx) in vcx and vcx[str(idx)][3] == -1:
                        vcx[str(idx)][3] = li
                        lcx_changed = True
                        lcx_updated += 1

        if changed:
            json.dump(rows, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
            files_changed += 1
        if lcx_changed and lcx is not None:
            json.dump(lcx, open(lcx_p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    if len(latlex) > new_lemmas_start:
        json.dump(latlex, open(f"{ROOT}/data/latlex.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for p in ls_dirty:
        json.dump(ls_files[p], open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    print(f"Pass 2: linked {linked} tokens across {files_changed} Vulgate files (updated {lcx_updated} lcx links).")
    print(f"Added {len(latlex) - new_lemmas_start} new lemmas to latlex/ls.")
    print("Top 25 linked pairs:")
    for (w, lem), c in matched_forms.most_common(25):
        print(f"  {w:22s} ({c:3d}x) -> {lem}")


if __name__ == "__main__":
    main()
