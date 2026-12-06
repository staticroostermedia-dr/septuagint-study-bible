#!/usr/bin/env python3
"""
Import the COMPLETE Syriac Peshitta New Testament (all 27 books, 260 chapters,
109,640 words) from ETCBC/syrnt (Text-Fabric / George Kiraz SEDRA database)
joined with official SEDRA 3 English glosses (peshitta/sedrajs: LEXEMES.TXT +
ENGLISH.TXT) into data/syr/.
"""
import csv
import json
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SYR_DIR = os.path.join(DATA_DIR, "syr")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
TF_DIR = os.path.join(SCRATCH, "syrnt", "tf", "0.1")
SEDRA_DIR = os.path.join(SCRATCH, "sedrajs", "sedra")

# Map ETCBC/syrnt book IDs to our books.json IDs (check any minor diffs like Titus/Phlm/Jas)
BOOK_MAP = {
    "Matt": ("Matt", "Matthew"),
    "Mark": ("Mark", "Mark"),
    "Luke": ("Luke", "Luke"),
    "John": ("John", "John"),
    "Acts": ("Acts", "Acts"),
    "Rom": ("Rom", "Romans"),
    "1Cor": ("1Cor", "1 Corinthians"),
    "2Cor": ("2Cor", "2 Corinthians"),
    "Gal": ("Gal", "Galatians"),
    "Eph": ("Eph", "Ephesians"),
    "Phil": ("Phil", "Philippians"),
    "Col": ("Col", "Colossians"),
    "1Thess": ("1Thess", "1 Thessalonians"),
    "2Thess": ("2Thess", "2 Thessalonians"),
    "1Tim": ("1Tim", "1 Timothy"),
    "2Tim": ("2Tim", "2 Timothy"),
    "Titus": ("Titus", "Titus"),
    "Phlm": ("Phlm", "Philemon"),
    "Heb": ("Heb", "Hebrews"),
    "Jas": ("Jas", "James"),
    "James": ("Jas", "James"),
    "1Pet": ("1Pet", "1 Peter"),
    "1Peter": ("1Pet", "1 Peter"),
    "2Pet": ("2Pet", "2 Peter"),
    "2Peter": ("2Pet", "2 Peter"),
    "1John": ("1John", "1 John"),
    "2John": ("2John", "2 John"),
    "3John": ("3John", "3 John"),
    "Jude": ("Jude", "Jude"),
    "Rev": ("Rev", "Revelation"),
}

SP_MAP = {
    "noun": "noun",
    "verb": "verb",
    "adjv": "adjective",
    "advb": "adverb",
    "prep": "preposition",
    "conj": "conjunction",
    "pron": "pronoun",
    "intj": "interjection",
    "num": "numeral",
    "ptcl": "particle",
    "prps": "pronoun",
    "prde": "demonstrative",
    "prin": "interrogative",
    "nmpr": "proper noun",
    "idiom": "idiom",
}

ST_MAP = {"abs": "abs.", "cstr": "cs.", "emph": "emph."}
GN_MAP = {"m": "m.", "f": "f.", "c": "c."}
NU_MAP = {"sg": "sg.", "pl": "pl.", "du": "du."}
VT_MAP = {
    "perf": "perf.", "impf": "impf.", "impv": "imp.",
    "ptcp": "ptcp.", "ptca": "act. ptcp.", "ptcp_pass": "pass. ptcp.",
    "inf": "inf.", "infa": "inf.", "infc": "inf.",
}


def read_tf(name):
    out = {}
    in_body = False
    cur = 1
    path = os.path.join(TF_DIR, f"{name}.tf")
    if not os.path.exists(path):
        return out
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not in_body:
                if line == "":
                    in_body = True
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
    """Parse Text-Fabric oslots string like '1-8' or '1-5,7-9' into list of ints."""
    out = []
    for part in val.split(","):
        if "-" in part:
            a, b = map(int, part.split("-"))
            out.extend(range(a, b + 1))
        elif part.isdigit():
            out.append(int(part))
    return out


def load_sedra_glosses():
    """Join SEDRA 3 LEXEMES.TXT and ENGLISH.TXT -> dict[sedra_lexeme_str] = gloss."""
    eng_by_lex_id = defaultdict(list)
    with open(os.path.join(SEDRA_DIR, "ENGLISH.TXT"), "r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) < 3:
                continue
            lex_id = row[1].strip()
            gloss = row[2].strip()
            if gloss and gloss not in eng_by_lex_id[lex_id]:
                eng_by_lex_id[lex_id].append(gloss)

    gloss_by_sedra = {}
    with open(os.path.join(SEDRA_DIR, "LEXEMES.TXT"), "r", encoding="utf-8", errors="replace") as f:
        for row in csv.reader(f):
            if len(row) < 3:
                continue
            lex_id = row[0].strip()
            sedra_str = row[2].strip()
            glosses = eng_by_lex_id.get(lex_id)
            if sedra_str and glosses:
                joined = ", ".join(glosses[:4])
                if len(joined) > 85:
                    joined = joined[:82].rsplit(" ", 1)[0].rstrip(",;:") + "…"
                if sedra_str not in gloss_by_sedra:
                    gloss_by_sedra[sedra_str] = joined
    print(f"Loaded {len(gloss_by_sedra)} SEDRA 3 Syriac->English lexeme glosses.")
    return gloss_by_sedra


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def format_syriac_morph(sp, vs, vt, ps, gn, nu, st):
    bits = []
    if sp == "verb":
        if vs and vs != "NA":
            bits.append(vs.capitalize())
        if vt and vt != "NA":
            bits.append(VT_MAP.get(vt, vt))
        if ps and ps != "NA" and ps in ("1", "2", "3", "p1", "p2", "p3"):
            pnum = ps[-1]
            g = gn[0] if gn and gn not in ("NA", "unknown") else ""
            n = "s" if nu == "sg" else ("p" if nu == "pl" else "")
            bits.append(f"{pnum}{g}{n}")
        else:
            if gn in GN_MAP:
                bits.append(GN_MAP[gn])
            if nu in NU_MAP:
                bits.append(NU_MAP[nu])
    else:
        short_sp = {
            "noun": "noun", "adjv": "adj.", "advb": "adv.", "prep": "prep.",
            "conj": "conj.", "pron": "pron.", "prps": "pron.", "prde": "dem.",
            "prin": "interr.", "intj": "interj.", "num": "num.", "ptcl": "part.",
            "nmpr": "proper n.",
        }.get(sp, sp)
        if short_sp and short_sp != "NA":
            bits.append(short_sp)
        if gn in GN_MAP:
            bits.append(GN_MAP[gn])
        if nu in NU_MAP:
            bits.append(NU_MAP[nu])
        if st in ST_MAP:
            bits.append(ST_MAP[st])
    return " ".join(bits)


def main():
    os.makedirs(SYR_DIR, exist_ok=True)
    sedra_gloss = load_sedra_glosses()

    # Load existing hand-crafted rich Syriac lex (38 lemmas) to preserve best glosses
    lex_path = os.path.join(SYR_DIR, "lex.json")
    old_lex = json.load(open(lex_path, "r", encoding="utf-8")) if os.path.exists(lex_path) else {}
    old_by_hw = {}
    for entry in old_lex.values():
        hw = entry[0].strip()
        old_by_hw[hw] = entry

    # Load Text-Fabric features
    word_tf = read_tf("word")
    lexeme_tf = read_tf("lexeme")
    lex_sedra_tf = read_tf("lexeme_sedra")
    root_tf = read_tf("root")
    sp_tf = read_tf("sp")
    vs_tf = read_tf("vs")
    vt_tf = read_tf("vt")
    ps_tf = read_tf("ps")
    gn_tf = read_tf("gn")
    nu_tf = read_tf("nu")
    st_tf = read_tf("st")
    book_tf = read_tf("book")
    chap_tf = read_tf("chapter")
    verse_tf = read_tf("verse")
    oslots_tf = read_tf("oslots")

    lex = {}
    lex_id_by_key = {}
    next_lid = 1
    matched_sedra = 0
    unmatched_sedra = 0

    def get_lid(syr_lem, sedra_key, syr_root, sp):
        nonlocal next_lid, matched_sedra, unmatched_sedra
        pos = SP_MAP.get(sp, "word")
        k = (syr_lem, pos)
        if k in lex_id_by_key:
            return lex_id_by_key[k]

        if syr_lem in old_by_hw:
            entry = list(old_by_hw[syr_lem])
            matched_sedra += 1
        elif sedra_key in sedra_gloss:
            gl = sedra_gloss[sedra_key]
            note = f"Root {syr_root}. SEDRA 3 (Beth Mardutho)." if syr_root and syr_root != "NA" else "SEDRA 3 Syriac lexicon (Beth Mardutho)."
            entry = [syr_lem, gl, pos, note]
            matched_sedra += 1
        else:
            # Proper name or rare form without SEDRA 3 gloss
            gl = f"{syr_lem} ({pos})"
            note = f"Root {syr_root}. ETCBC/SEDRA Syriac NT (tap SEDRA link below)." if syr_root and syr_root != "NA" else "ETCBC/SEDRA Syriac NT (tap SEDRA link below)."
            entry = [syr_lem, gl, pos, note]
            unmatched_sedra += 1

        lid = next_lid
        next_lid += 1
        lex[str(lid)] = entry
        lex_id_by_key[k] = lid
        return lid

    # Walk all verse nodes (112966..120922)
    chapters = defaultdict(lambda: defaultdict(list))
    book_names = {}
    unknown_books = set()

    for vnode, v_str in sorted(verse_tf.items()):
        b_raw = book_tf.get(vnode, "")
        if b_raw not in BOOK_MAP:
            unknown_books.add(b_raw)
            continue
        t_book, book_name = BOOK_MAP[b_raw]
        ch_num = int(chap_tf.get(vnode, "0"))
        v_num = int(v_str)
        if ch_num <= 0 or v_num <= 0:
            continue
        slots = parse_oslots(oslots_tf.get(vnode, ""))
        wlist = []
        for w in slots:
            surf = word_tf.get(w, "").strip()
            if not surf:
                continue
            syr_lem = lexeme_tf.get(w, surf).strip() or surf
            sedra_key = lex_sedra_tf.get(w, "").strip()
            syr_root = root_tf.get(w, "").strip()
            sp = sp_tf.get(w, "")
            lid = get_lid(syr_lem, sedra_key, syr_root, sp)
            morph = format_syriac_morph(
                sp,
                vs_tf.get(w, ""),
                vt_tf.get(w, ""),
                ps_tf.get(w, ""),
                gn_tf.get(w, ""),
                nu_tf.get(w, ""),
                st_tf.get(w, ""),
            )
            wlist.append([surf, lid, morph])
        if wlist:
            chapters[(t_book, ch_num)][v_num].extend(wlist)
            book_names[t_book] = book_name

    if unknown_books:
        print("NOTE: unmapped syrnt book IDs:", unknown_books)

    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}

    sorted_keys = sorted(chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1]))
    index_chapters = []
    total_verses = 0
    total_words = 0

    for t_book, ch_num in sorted_keys:
        out_dir = os.path.join(SYR_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)
        eng_map = load_english_verses(t_book, ch_num)
        verses = []
        for v_num in sorted(chapters[(t_book, ch_num)].keys()):
            wlist = chapters[(t_book, ch_num)][v_num]
            eng = eng_map.get(str(v_num), "")
            verses.append([v_num, wlist, eng])
            total_verses += 1
            total_words += len(wlist)
        bname = book_names[t_book]
        ch_obj = {
            "book": t_book,
            "ch": str(ch_num),
            "title": f"{bname} {ch_num}",
            "sub": f"{bname} {ch_num} (Syriac Peshitta)",
            "note": "Syriac Peshitta New Testament (ETCBC / George Kiraz SEDRA database), with full root, stem, morphology, and SEDRA 3 English glosses.",
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{ch_num}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
        index_chapters.append({
            "key": f"{t_book}/{ch_num}",
            "book": t_book,
            "ch": str(ch_num),
            "title": f"{bname} {ch_num}",
            "sub": f"{bname} {ch_num} (Syriac Peshitta)",
        })

    idx_obj = {
        "lang": "syr",
        "name": "Syriac Peshitta (NT)",
        "dir": "rtl",
        "chapters": index_chapters,
    }
    with open(os.path.join(SYR_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx_obj, f, ensure_ascii=False, separators=(",", ":"))
    with open(lex_path, "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    print("DONE Syriac Peshitta NT:")
    print(f"  Chapters: {len(index_chapters)}, Verses: {total_verses}, Words: {total_words}")
    print(f"  Lemmas:   {len(lex)} (SEDRA 3 glossed: {matched_sedra}, fallback: {unmatched_sedra})")


if __name__ == "__main__":
    main()
