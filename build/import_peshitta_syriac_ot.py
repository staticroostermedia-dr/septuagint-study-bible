#!/usr/bin/env python3
"""
Step 2: Expand data/syr/ (Syriac Peshitta) from NT-only (27 books) to the
COMPLETE Syriac Peshitta Bible — all 39 OT books + all 15 Apocrypha books
+ all 27 NT books — using ETCBC/peshitta (tf/0.2) + SEDRA 3 lexicon.
"""
import csv
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SYR_DIR = os.path.join(DATA_DIR, "syr")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
TF_DIR = os.path.join(SCRATCH, "peshitta", "tf", "0.2")
SEDRA_DIR = os.path.join(SCRATCH, "sedrajs", "sedra")

# Strip Syriac vowel/diacritic marks (U+0730..U+074A) & punctuation for consonantal matching
SYR_DIAC_RE = re.compile(r"[\u0730-\u074A\u0700-\u070F.,;:!?\"'()\[\]\s]+")

# SEDRA ASCII -> Unicode Syriac consonant mapping (for WORDS.TXT & LEXEMES.TXT)
SEDRA_TO_SYR = {
    "A": "ܐ", "B": "ܒ", "G": "ܓ", "D": "ܕ", "H": "ܗ", "O": "ܘ",
    "Z": "ܙ", "K": "ܚ", "Y": "ܛ", ";": "ܝ", "C": "ܟ", "L": "ܠ",
    "M": "ܡ", "N": "ܢ", "S": "ܣ", "E": "ܥ", "I": "ܦ", "/": "ܨ",
    "X": "ܩ", "R": "ܪ", "W": "ܫ", "T": "ܬ",
}

PESHITTA_BOOK_MAP = {
    "Gn": ("Gen", "Genesis"),
    "Ex": ("Exod", "Exodus"),
    "Lv": ("Lev", "Leviticus"),
    "Nm": ("Num", "Numbers"),
    "Dt": ("Deut", "Deuteronomy"),
    "Jos": ("Josh", "Joshua"),
    "Jd": ("Judg", "Judges"),
    "Ru": ("Ruth", "Ruth"),
    "Sm1": ("1Sam", "1 Samuel"),
    "Sm2": ("2Sam", "2 Samuel"),
    "Rg1": ("1Kgs", "1 Kings"),
    "Rg2": ("2Kgs", "2 Kings"),
    "Chr1": ("1Chr", "1 Chronicles"),
    "Chr2": ("2Chr", "2 Chronicles"),
    "Esr3": ("1Esdr", "1 Esdras"),
    "Esr4": ("4Esdr", "4 Esdras"),
    "Ezr": ("2Esdr", "Ezra–Nehemiah"),
    "Neh": ("2Esdr", "Ezra–Nehemiah"),
    "Est": ("Esth", "Esther"),
    "Jdt": ("Jdt", "Judith"),
    "Tb_A": ("Tob", "Tobit"),
    "Mc1_A": ("1Macc", "1 Maccabees"),
    "Mc2": ("2Macc", "2 Maccabees"),
    "Mc3": ("3Macc", "3 Maccabees"),
    "Mc4": ("4Macc", "4 Maccabees"),
    "Ps": ("Ps", "Psalms"),
    "OrM_A": ("PrMan", "Prayer of Manasseh"),
    "Pr": ("Prov", "Proverbs"),
    "Ec": ("Eccl", "Ecclesiastes"),
    "Ct": ("Song", "Song of Songs"),
    "Jb": ("Job", "Job"),
    "Sap": ("Wis", "Wisdom of Solomon"),
    "Sir": ("Sir", "Sirach"),
    "Hs": ("Hos", "Hosea"),
    "Am": ("Amos", "Amos"),
    "Mi": ("Mic", "Micah"),
    "Jl": ("Joel", "Joel"),
    "Ob": ("Obad", "Obadiah"),
    "Jon": ("Jonah", "Jonah"),
    "Na": ("Nah", "Nahum"),
    "Hb": ("Hab", "Habakkuk"),
    "Zf": ("Zeph", "Zephaniah"),
    "Hg": ("Hag", "Haggai"),
    "Sa": ("Zech", "Zechariah"),
    "Ml": ("Mal", "Malachi"),
    "Is": ("Isa", "Isaiah"),
    "Jr": ("Jer", "Jeremiah"),
    "Bar": ("Bar", "Baruch"),
    "Thr": ("Lam", "Lamentations"),
    "EpJr": ("EpJer", "Epistle of Jeremiah"),
    "Ez": ("Ezek", "Ezekiel"),
    "Sus": ("Sus", "Susanna"),
    "Dn": ("Dan", "Daniel"),
    "BelDr": ("Bel", "Bel and the Dragon"),
}

SYR_PREFIXES = [
    ("ܘܕ", "conj. + rel."),
    ("ܘܒ", "conj. + prep."),
    ("ܘܠ", "conj. + prep."),
    ("ܕܒ", "rel. + prep."),
    ("ܕܠ", "rel. + prep."),
    ("ܒܕ", "prep. + rel."),
    ("ܠܕ", "prep. + rel."),
    ("ܘ", "conj."),
    ("ܕ", "rel./of"),
    ("ܒ", "prep."),
    ("ܠ", "prep."),
]


def norm_syr(s):
    if not s:
        return ""
    # Strip ALL Unicode combining marks (including U+0308 seyame, U+0307/U+0323 diacritic dots!) + Syriac marks
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return SYR_DIAC_RE.sub("", s).strip()


def sedra_to_syr(s):
    return "".join(SEDRA_TO_SYR.get(ch, "") for ch in s)


def read_tf(name):
    out, in_b, cur = {}, False, 1
    with open(os.path.join(TF_DIR, f"{name}.tf"), "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not in_b:
                if line == "":
                    in_b = True
                continue
            if not line:
                continue
            if "\t" in line:
                k, v = line.split("\t", 1)
                if "-" in k:
                    a, b = map(int, k.split("-"))
                    for i in range(a, b + 1):
                        out[i] = v
                    cur = b + 1
                else:
                    cur = int(k)
                    out[cur] = v
                    cur += 1
            else:
                out[cur] = line
                cur += 1
    return out


def parse_oslots(val):
    out = []
    for part in val.split(","):
        if "-" in part:
            a, b = map(int, part.split("-"))
            out.extend(range(a, b + 1))
        elif part.isdigit():
            out.append(int(part))
    return out


def map_psalm_mt_to_lxx(mt_ch, v_num):
    if mt_ch <= 8:
        return mt_ch, v_num
    if mt_ch == 9:
        return 9, v_num
    if mt_ch == 10:
        return 9, 21 + v_num
    if 11 <= mt_ch <= 113:
        return mt_ch - 1, v_num
    if mt_ch == 114:
        return 113, v_num
    if mt_ch == 115:
        return 113, 8 + v_num
    if mt_ch == 116:
        return (114, v_num) if v_num <= 9 else (115, v_num - 9)
    if 117 <= mt_ch <= 146:
        return mt_ch - 1, v_num
    if mt_ch == 147:
        return (146, v_num) if v_num <= 11 else (147, v_num - 11)
    return mt_ch, v_num


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def main():
    idx = json.load(open(os.path.join(SYR_DIR, "index.json"), "r", encoding="utf-8"))
    lex = json.load(open(os.path.join(SYR_DIR, "lex.json"), "r", encoding="utf-8"))
    max_lid = max((int(k) for k in lex.keys()), default=0)

    # 1. Build surface -> (lid, morph) from existing 109k SEDRA NT words
    nt_books = {
        "Matt", "Mark", "Luke", "John", "Acts", "Rom", "1Cor", "2Cor", "Gal", "Eph",
        "Phil", "Col", "1Thess", "2Thess", "1Tim", "2Tim", "Titus", "Phlm", "Heb",
        "Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude", "Rev",
    }
    surf_votes = defaultdict(Counter)
    for c in idx["chapters"]:
        if c["book"] not in nt_books:
            continue
        p = os.path.join(SYR_DIR, c["book"], f"{c['ch']}.json")
        if not os.path.exists(p):
            continue
        d = json.load(open(p, "r", encoding="utf-8"))
        for v in d["verses"]:
            for surf, lid, morph in v[1]:
                ns = norm_syr(surf)
                if ns:
                    surf_votes[ns][(lid, morph)] += 1
    surf_map = {k: cnt.most_common(1)[0][0] for k, cnt in surf_votes.items()}

    # 2. Also load ALL SEDRA 3 WORDS.TXT + LEXEMES.TXT + ENGLISH.TXT so OT forms not in NT still match!
    eng_by_lex = defaultdict(list)
    with open(os.path.join(SEDRA_DIR, "ENGLISH.TXT"), "r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) >= 3 and row[2].strip():
                g = row[2].strip()
                if g not in eng_by_lex[row[1].strip()]:
                    eng_by_lex[row[1].strip()].append(g)

    lid_by_hw = {}
    for k, entry in lex.items():
        lid_by_hw.setdefault(norm_syr(entry[0]), int(k))

    sedra_lex_to_lid = {}
    with open(os.path.join(SEDRA_DIR, "LEXEMES.TXT"), "r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) < 3:
                continue
            sedra_lid = row[0].strip()
            syr_hw = sedra_to_syr(row[2].strip())
            if not syr_hw:
                continue
            if syr_hw in lid_by_hw:
                sedra_lex_to_lid[sedra_lid] = lid_by_hw[syr_hw]
            elif sedra_lid in eng_by_lex:
                gl = ", ".join(eng_by_lex[sedra_lid][:4])
                if len(gl) > 85:
                    gl = gl[:82].rsplit(" ", 1)[0].rstrip(",;:") + "…"
                max_lid += 1
                lex[str(max_lid)] = [syr_hw, gl, "word", "SEDRA 3 Syriac lexicon (Beth Mardutho)."]
                lid_by_hw[syr_hw] = max_lid
                sedra_lex_to_lid[sedra_lid] = max_lid

    # Add WORDS.TXT inflected forms to surf_map where not already present
    with open(os.path.join(SEDRA_DIR, "WORDS.TXT"), "r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) < 3:
                continue
            sedra_lid = row[1].strip()
            if sedra_lid not in sedra_lex_to_lid:
                continue
            syr_w = sedra_to_syr(row[2].strip())
            if syr_w and syr_w not in surf_map:
                surf_map[syr_w] = (sedra_lex_to_lid[sedra_lid], "")

    for hw, lid in lid_by_hw.items():
        if hw and hw not in surf_map:
            surf_map[hw] = (lid, lex[str(lid)][2])

    HONEST_FB = 9999
    lex[str(HONEST_FB)] = [
        "Syriac OT",
        "Peshitta Syriac form (tap SEDRA or Wiktionary below)",
        "word",
        "ETCBC Leiden Peshitta Old Testament & Apocrypha.",
    ]
    # High-frequency OT homograph / particle overrides
    syr_overrides = [
        (9901, "ܒܪܐ", "son; to create", "noun / verb", "Consonantal form of barā ('son') and bərā ('to create', Gen 1:1)."),
        (9902, "ܒܪ", "son (of)", "noun", "Construct state of barā ('son')."),
        (9903, "ܝܬ", "(direct object marker)", "particle", "Syriac object marker yāt (cognate with Hebrew ʾēṯ)."),
        (9904, "ܥܠ", "upon, on, over, about, against", "preposition", "High-frequency Syriac preposition ʿal."),
    ]
    for olid, ohw, ogl, opos, onote in syr_overrides:
        lex[str(olid)] = [ohw, ogl, opos, onote]
        surf_map[norm_syr(ohw)] = (olid, opos)
    print(f"Syriac lookup ready: {len(surf_map)} forms, {len(lex)} lemmas.")

    SYR_SUFFIXES = [
        ("ܝܗܘܢ", "+ suf. 3mp"), ("ܝܗܝܢ", "+ suf. 3fp"), ("ܝܟܘܢ", "+ suf. 2mp"),
        ("ܗܘܢ", "+ suf. 3mp"), ("ܗܝܢ", "+ suf. 3fp"), ("ܟܘܢ", "+ suf. 2mp"), ("ܟܝܢ", "+ suf. 2fp"),
        ("ܬܐ", "f. pl./emph."), ("ܝܢ", "pl."), ("ܘܢ", "pl."), ("ܗ", "+ suf. 3s"),
        ("ܟ", "+ suf. 2s"), ("ܢ", "+ suf. 1cp"), ("ܝ", "+ suf. 1cs / pl."), ("ܐ", "emph."),
    ]

    def match_syr_stem(stem):
        if stem in surf_map:
            return surf_map[stem]
        for suf, slab in SYR_SUFFIXES:
            if stem.endswith(suf) and len(stem) - len(suf) >= 2:
                base = stem[:-len(suf)]
                for cand in (base, base + "ܐ", base + "ܬܐ"):
                    if cand in surf_map:
                        lid, m = surf_map[cand]
                        return lid, f"{m} {slab}".strip()
        return None

    def lookup_syr(surf):
        ns = norm_syr(surf)
        if not ns:
            return HONEST_FB, ""
        hit = match_syr_stem(ns)
        if hit:
            return hit
        for pref, plab in SYR_PREFIXES:
            if ns.startswith(pref) and len(ns) - len(pref) >= 2:
                stem = ns[len(pref):]
                hit = match_syr_stem(stem)
                if hit:
                    lid, m = hit
                    return lid, f"{plab} {m}".strip()
        return HONEST_FB, "Peshitta"

    # 3. Read ETCBC/peshitta Text-Fabric
    word_tf = read_tf("word")
    book_tf = read_tf("book")
    chap_tf = read_tf("chapter")
    verse_tf = read_tf("verse")
    oslots_tf = read_tf("oslots")

    chapters = defaultdict(lambda: defaultdict(list))
    ch_meta = {}
    matched = fallback = 0

    for vnode, v_str in sorted(verse_tf.items()):
        b_raw = book_tf.get(vnode, "")
        if b_raw not in PESHITTA_BOOK_MAP:
            continue
        t_book, book_name = PESHITTA_BOOK_MAP[b_raw]
        ch_raw = chap_tf.get(vnode, "0")
        if not str(ch_raw).isdigit():
            continue
        mt_ch = int(ch_raw)
        vm = re.match(r"\d+", str(v_str))
        if not vm:
            continue
        mt_v = int(vm.group(0))
        if mt_ch <= 0 or mt_v <= 0:
            continue

        if b_raw == "Neh":
            t_ch, t_v = 10 + mt_ch, mt_v
            sub_label = f"Nehemiah {mt_ch} (2 Esdras {t_ch} · Peshitta)"
        elif b_raw == "Ezr":
            t_ch, t_v = mt_ch, mt_v
            sub_label = f"Ezra {mt_ch} (2 Esdras {t_ch} · Peshitta)"
        elif b_raw == "Ps":
            t_ch, t_v = map_psalm_mt_to_lxx(mt_ch, mt_v)
            sub_label = f"Psalm {mt_ch} (LXX {t_ch} · Peshitta)" if t_ch != mt_ch else f"Psalm {mt_ch} (Peshitta)"
        else:
            t_ch, t_v = mt_ch, mt_v
            sub_label = f"{book_name} {t_ch} (Syriac Peshitta)"

        slots = parse_oslots(oslots_tf.get(vnode, ""))
        wlist = []
        for w in slots:
            surf = word_tf.get(w, "").strip()
            if not surf:
                continue
            lid, m = lookup_syr(surf)
            if lid == HONEST_FB:
                fallback += 1
            else:
                matched += 1
            wlist.append([surf, lid, m])
        if wlist:
            chapters[(t_book, t_ch)][t_v].extend(wlist)
            ch_meta.setdefault((t_book, t_ch), (f"{book_name} {t_ch}", sub_label))

    # Write OT + Apocrypha chapters
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}
    books_max_ch = {b["id"]: len(b["chapters"]) for b in books_json}

    ot_index = []
    ot_verses = 0
    for (t_book, t_ch) in sorted(chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1])):
        if t_ch > books_max_ch.get(t_book, 999):
            continue
        out_dir = os.path.join(SYR_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)
        eng_map = load_english_verses(t_book, t_ch)
        verses = []
        for v_num in sorted(chapters[(t_book, t_ch)].keys()):
            verses.append([v_num, chapters[(t_book, t_ch)][v_num], eng_map.get(str(v_num), "")])
            ot_verses += 1
        title, sub = ch_meta[(t_book, t_ch)]
        ch_obj = {
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
            "note": "Syriac Peshitta Old Testament & Apocrypha (ETCBC Leiden Text-Fabric), matched against the SEDRA 3 Syriac lexicon.",
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{t_ch}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
        ot_index.append({
            "key": f"{t_book}/{t_ch}",
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
        })

    # Merge OT+Apocrypha + NT in canonical order
    nt_index = [c for c in idx["chapters"] if c["book"] in nt_books]
    all_chs = ot_index + nt_index
    all_chs.sort(key=lambda c: (book_rank.get(c["book"], 999), int(c["ch"]) if str(c["ch"]).isdigit() else 999))
    idx["chapters"] = all_chs
    idx["name"] = "Syriac Peshitta (Complete Bible + Apocrypha)"

    with open(os.path.join(SYR_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(SYR_DIR, "lex.json"), "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    tot = matched + fallback
    pct = 100.0 * matched / tot if tot else 0.0
    print("DONE Step 2 (Syriac Peshitta Complete OT + Apocrypha + NT):")
    print(f"  OT+Apoc chapters: {len(ot_index)} ({ot_verses} verses)")
    print(f"  OT+Apoc words:    {tot} (SEDRA matched: {matched} = {pct:.1f}%, honest fallback: {fallback})")
    print(f"  Total Syriac:     {len(all_chs)} chapters, {len(lex)} lemmas")


if __name__ == "__main__":
    main()
