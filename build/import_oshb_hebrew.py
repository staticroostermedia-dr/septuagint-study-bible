#!/usr/bin/env python3
"""
Stage 2: Import the COMPLETE Biblical Hebrew Old Testament (all 39 books,
Westminster Leningrad Codex / OSHB CC BY 4.0) with Strong's Hebrew Dictionary
glosses into data/hebrew/ (NEVER data/heb/ — macOS case collision with data/Heb/).
"""
import json
import os
import re
import xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
HEB_DIR = os.path.join(DATA_DIR, "hebrew")  # NEVER data/heb!
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
WLC_DIR = os.path.join(SCRATCH, "morphhb", "wlc")
STRONGS_JS = os.path.join(SCRATCH, "strongs", "hebrew", "strongs-hebrew-dictionary.js")

OSIS_NS = {"o": "http://www.bibletechnologies.net/2003/OSIS/namespace"}

# Strip Hebrew cantillation marks (U+0591..U+05AF) and paseq/masora circle, keep vowels (niqqud)
CANTILLATION_RE = re.compile(r"[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C4\u05C5\u05C6]")

# Canonical OT order matching books.json
OSHB_BOOKS = [
    ("Gen", "Gen", "Genesis"),
    ("Exod", "Exod", "Exodus"),
    ("Lev", "Lev", "Leviticus"),
    ("Num", "Num", "Numbers"),
    ("Deut", "Deut", "Deuteronomy"),
    ("Josh", "Josh", "Joshua"),
    ("Judg", "Judg", "Judges"),
    ("Ruth", "Ruth", "Ruth"),
    ("1Sam", "1Sam", "1 Samuel"),
    ("2Sam", "2Sam", "2 Samuel"),
    ("1Kgs", "1Kgs", "1 Kings"),
    ("2Kgs", "2Kgs", "2 Kings"),
    ("1Chr", "1Chr", "1 Chronicles"),
    ("2Chr", "2Chr", "2 Chronicles"),
    ("Ezra", "2Esdr", "Ezra–Nehemiah"),
    ("Neh", "2Esdr", "Ezra–Nehemiah"),
    ("Esth", "Esth", "Esther"),
    ("Ps", "Ps", "Psalms"),
    ("Prov", "Prov", "Proverbs"),
    ("Eccl", "Eccl", "Ecclesiastes"),
    ("Song", "Song", "Song of Songs"),
    ("Job", "Job", "Job"),
    ("Hos", "Hos", "Hosea"),
    ("Amos", "Amos", "Amos"),
    ("Mic", "Mic", "Micah"),
    ("Joel", "Joel", "Joel"),
    ("Obad", "Obad", "Obadiah"),
    ("Jonah", "Jonah", "Jonah"),
    ("Nah", "Nah", "Nahum"),
    ("Hab", "Hab", "Habakkuk"),
    ("Zeph", "Zeph", "Zephaniah"),
    ("Hag", "Hag", "Haggai"),
    ("Zech", "Zech", "Zechariah"),
    ("Mal", "Mal", "Malachi"),
    ("Isa", "Isa", "Isaiah"),
    ("Jer", "Jer", "Jeremiah"),
    ("Lam", "Lam", "Lamentations"),
    ("Ezek", "Ezek", "Ezekiel"),
    ("Dan", "Dan", "Daniel"),
]

# OSHB Morphology Decoder
STEM_HEB = {
    "q": "Qal", "N": "Niphal", "p": "Piel", "P": "Pual",
    "h": "Hiphil", "H": "Hophal", "t": "Hithpael", "o": "Polel",
    "O": "Polal", "r": "Hithpolel", "m": "Poel", "M": "Poal",
    "k": "Palel", "K": "Pulal", "Q": "Qal pass.", "l": "Pilpel",
    "L": "Polpal", "f": "Hithpalpel", "D": "Nithpael", "j": "Pealal",
    "i": "Pilel", "u": "Hothpaal", "c": "Tiphil", "v": "Hishtaphel",
    "w": "Nithpalel", "y": "Nithpoel", "z": "Hithpoel",
}
STEM_ARAM = {
    "q": "Peal", "Q": "Peil", "u": "Hithpeel", "p": "Pael",
    "P": "Ithpaal", "M": "Hithpaal", "a": "Aphel", "h": "Haphel",
    "s": "Saphel", "e": "Shaphel", "H": "Hophal", "i": "Ithpeel",
    "t": "Hithpeel", "v": "Hishtaphel", "w": "Hithp.", "c": "Tiphil",
}
CONJ_MAP = {
    "p": "perf.", "q": "seq. perf.", "i": "impf.", "w": "wayyiqtol",
    "h": "cohort.", "j": "juss.", "v": "imp.", "r": "ptcp.",
    "s": "pass. ptcp.", "a": "inf. abs.", "c": "inf. cs.",
}
GEN_MAP = {"m": "m.", "f": "f.", "b": "c.", "c": "c."}
NUM_MAP = {"s": "sg.", "p": "pl.", "d": "du."}
STATE_MAP = {"a": "abs.", "c": "cs.", "d": "det."}


def decode_oshb_morph(m):
    if not m:
        return ""
    lang = m[0]  # H or A
    body = m[1:]
    segs = body.split("/")
    out = []
    for seg in segs:
        if not seg:
            continue
        p = seg[0]
        if p == "C":
            out.append("conj.")
        elif p == "R":
            out.append("prep.")
        elif p == "D":
            out.append("adv.")
        elif p == "T":
            sub = seg[1] if len(seg) > 1 else ""
            tmap = {
                "d": "art.", "o": "obj.", "n": "neg.", "i": "interr.",
                "j": "interj.", "m": "dem.", "r": "rel.", "e": "exhort.",
                "a": "aff.", "c": "cond.",
            }
            out.append(tmap.get(sub, "part."))
        elif p == "S":
            # Suffix (e.g. Sp3ms)
            if len(seg) >= 5 and seg[1] == "p":
                out.append(f"+ suf. {seg[2]}{seg[3]}{seg[4]}")
            else:
                out.append("+ suf.")
        elif p == "V":
            stems = STEM_ARAM if lang == "A" else STEM_HEB
            stem = stems.get(seg[1], "") if len(seg) > 1 else ""
            conj = CONJ_MAP.get(seg[2], "") if len(seg) > 2 else ""
            png = ""
            if len(seg) >= 6 and seg[3] in "123":
                png = f"{seg[3]}{seg[4]}{seg[5]}"
            elif len(seg) >= 5 and seg[3] in "mfb" and seg[4] in "spd":
                png = f"{GEN_MAP.get(seg[3], '')} {NUM_MAP.get(seg[4], '')}".strip()
            parts = [x for x in (stem, conj, png) if x]
            out.append(" ".join(parts) if parts else "verb")
        elif p == "N":
            ntype = seg[1] if len(seg) > 1 else ""
            if ntype == "p":
                out.append("proper n.")
            else:
                bits = ["noun"]
                if len(seg) > 2 and seg[2] in GEN_MAP:
                    bits.append(GEN_MAP[seg[2]])
                if len(seg) > 3 and seg[3] in NUM_MAP:
                    bits.append(NUM_MAP[seg[3]])
                if len(seg) > 4 and seg[4] in STATE_MAP:
                    bits.append(STATE_MAP[seg[4]])
                out.append(" ".join(bits))
        elif p == "A":
            bits = ["adj."]
            if len(seg) > 2 and seg[2] in GEN_MAP:
                bits.append(GEN_MAP[seg[2]])
            if len(seg) > 3 and seg[3] in NUM_MAP:
                bits.append(NUM_MAP[seg[3]])
            if len(seg) > 4 and seg[4] in STATE_MAP:
                bits.append(STATE_MAP[seg[4]])
            out.append(" ".join(bits))
        elif p == "P":
            bits = ["pron."]
            if len(seg) >= 5 and seg[2] in "123":
                bits.append(f"{seg[2]}{seg[3]}{seg[4]}")
            out.append(" ".join(bits))
    if lang == "A":
        out.append("(Aram.)")
    return " ".join(out)


def infer_pos_from_morph(m):
    if not m:
        return "word"
    segs = m[1:].split("/")
    # Find the main content morpheme (skip leading C, R, Td)
    for seg in segs:
        if not seg:
            continue
        if seg[0] == "V":
            return "verb"
        if seg[0] == "N":
            return "proper noun" if len(seg) > 1 and seg[1] == "p" else "noun"
        if seg[0] == "A":
            return "adjective"
        if seg[0] == "P":
            return "pronoun"
        if seg[0] == "D":
            return "adverb"
    first = segs[0][0] if segs and segs[0] else ""
    return {"C": "conjunction", "R": "preposition", "T": "particle"}.get(first, "word")


def load_strongs():
    raw = open(STRONGS_JS, "r", encoding="utf-8").read()
    m = re.search(r"var strongsHebrewDictionary\s*=\s*(\{.*\})\s*;", raw, re.S)
    return json.loads(m.group(1))


def clean_strongs_gloss(entry):
    sdef = (entry.get("strongs_def") or "").strip()
    kdef = (entry.get("kjv_def") or "").strip()
    # Clean [idiom], [phrase], braces
    sdef = re.sub(r"\[[^\]]+\]", "", sdef)
    sdef = re.sub(r"\{[^}]+\}", "", sdef)
    sdef = re.sub(r"\s+", " ", sdef).strip(" .;:,")
    kdef = re.sub(r"\[[^\]]+\]", "", kdef)
    kdef = re.sub(r"\s+", " ", kdef).strip(" .;:,")
    gloss = sdef if sdef and len(sdef) >= 3 else kdef
    if not gloss:
        gloss = entry.get("xlit", "") or "Hebrew word"
    if len(gloss) > 95:
        gloss = gloss[:92].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return gloss


def extract_strong_num(lemma_attr):
    """Extract the main Strong's integer from OSHB lemma attr like 'b/7225', '1254 a', 'c/d/776'."""
    if not lemma_attr:
        return None
    nums = re.findall(r"\d+", lemma_attr)
    if nums:
        return int(nums[-1])
    return None


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def clean_hebrew_surface(text):
    if not text:
        return ""
    s = text.replace("/", "")
    s = CANTILLATION_RE.sub("", s)
    return s.strip()


# Curated high-frequency gloss overrides so key words read crisply
STRONGS_OVERRIDES = {
    3068: ("יְהוָה", "the LORD (YHWH)", "proper noun", "The covenant name of God (Tetragrammaton); traditionally read Adonai ('Lord')."),
    430: ("אֱלֹהִים", "God, gods", "noun", "Plural of majesty for the supreme God; Strong's H430."),
    853: ("אֵת", "(direct object marker)", "particle", "Marks a definite direct object in Hebrew; untranslated in English. Strong's H853."),
    7225: ("רֵאשִׁית", "beginning, first, chief", "noun", "From rōš ('head'); Gen 1:1 בְּרֵאשִׁית ('in the beginning'). Strong's H7225."),
    1254: ("בָּרָא", "to create, shape, form", "verb", "Used exclusively of divine creation in Qal. Strong's H1254."),
    8064: ("שָׁמַיִם", "heaven, sky, heavens", "noun", "Dual/plural noun; Strong's H8064."),
    776: ("אֶרֶץ", "earth, land, ground", "noun", "Feminine noun; Strong's H776."),
    7307: ("רוּחַ", "spirit, breath, wind", "noun", "Feminine noun; cognate with Aramaic rūḥā, Greek pneuma. Strong's H7307."),
    1697: ("דָּבָר", "word, matter, thing", "noun", "Strong's H1697."),
    7965: ("שָׁלוֹם", "peace, wholeness, well-being", "noun", "From šālēm ('complete, whole'). Strong's H7965."),
    2617: ("חֶסֶד", "steadfast love, mercy, lovingkindness", "noun", "Covenant faithfulness and mercy; LXX eleos. Strong's H2617."),
    8451: ("תּוֹרָה", "law, instruction, teaching (Torah)", "noun", "From yārāh ('to teach, direct'). Strong's H8451."),
}

# Prefix-only fallback IDs (9001+) if a token has no Strong's number
PREFIX_LEX = {
    "c": (9001, "וְ־", "and, but, now", "conjunction", "Inseparable Hebrew conjunction waw."),
    "b": (9002, "בְּ־", "in, with, by", "preposition", "Inseparable Hebrew preposition beth."),
    "l": (9003, "לְ־", "to, for, toward", "preposition", "Inseparable Hebrew preposition lamed."),
    "k": (9004, "כְּ־", "like, as, according to", "preposition", "Inseparable Hebrew preposition kaph."),
    "d": (9005, "הַ־", "the", "particle", "Hebrew definite article."),
    "m": (9006, "מִן", "from, out of", "preposition", "Hebrew preposition min."),
    "s": (9007, "שֶׁ־", "that, who, which", "particle", "Relative particle še-."),
    "i": (9008, "הֲ־", "(question marker)", "particle", "Interrogative prefix he."),
}


def map_psalm_mt_to_lxx(mt_ch, v_num):
    """Map Hebrew Masoretic Psalm (ch, v) to LXX Psalm (ch, v_label) matching books.json."""
    if mt_ch <= 8:
        return mt_ch, v_num
    if mt_ch == 9:
        return 9, v_num
    if mt_ch == 10:
        return 9, 21 + v_num  # Combined in LXX Ps 9
    if 11 <= mt_ch <= 113:
        return mt_ch - 1, v_num
    if mt_ch == 114:
        return 113, v_num
    if mt_ch == 115:
        return 113, 8 + v_num
    if mt_ch == 116:
        if v_num <= 9:
            return 114, v_num
        return 115, v_num - 9
    if 117 <= mt_ch <= 146:
        return mt_ch - 1, v_num
    if mt_ch == 147:
        if v_num <= 11:
            return 146, v_num
        return 147, v_num - 11
    return mt_ch, v_num  # 148, 149, 150


def main():
    assert os.path.basename(HEB_DIR) == "hebrew", "Safety check: must write to data/hebrew, NEVER data/heb!"
    os.makedirs(HEB_DIR, exist_ok=True)

    strongs = load_strongs()
    print(f"Loaded {len(strongs)} Strong's Hebrew Dictionary entries.")

    lex = {}
    used_pos_counts = defaultdict(lambda: defaultdict(int))

    def ensure_lex(snum, morph, raw_lemma):
        if snum is not None:
            k = str(snum)
            pos = infer_pos_from_morph(morph)
            if k not in lex:
                if snum in STRONGS_OVERRIDES:
                    hw, gl, p, note = STRONGS_OVERRIDES[snum]
                    lex[k] = [hw, gl, p, note]
                else:
                    entry = strongs.get(f"H{snum}")
                    if entry:
                        hw = entry.get("lemma", f"H{snum}")
                        gl = clean_strongs_gloss(entry)
                        deriv = (entry.get("derivation") or "").strip()
                        note = f"Strong's H{snum}" + (f" — {deriv}" if deriv else ".")
                        if len(note) > 140:
                            note = note[:137].rsplit(" ", 1)[0] + "…"
                        lex[k] = [hw, gl, pos, note]
                    else:
                        lex[k] = [f"H{snum}", f"Hebrew word (H{snum})", pos, f"OSHB Strong's H{snum}."]
            return snum
        # Prefix-only token
        key = (raw_lemma or "").strip().split("/")[0].strip()
        if key in PREFIX_LEX:
            pid, hw, gl, p, note = PREFIX_LEX[key]
            lex[str(pid)] = [hw, gl, p, note]
            return pid
        lex["9099"] = ["—", "Hebrew particle", "particle", "OSHB morphological particle."]
        return 9099

    # Accumulate chapters by (target_book, target_ch) -> {v_num: words}
    # And track metadata for index
    all_chapters = defaultdict(lambda: defaultdict(list))
    chapter_meta = {}  # (book, ch) -> (title, sub)
    total_words = 0
    total_verses = 0

    for oshb_id, target_book, book_name in OSHB_BOOKS:
        xml_path = os.path.join(WLC_DIR, f"{oshb_id}.xml")
        if not os.path.exists(xml_path):
            print(f"WARNING: missing {xml_path}")
            continue
        tree = ET.parse(xml_path)
        root = tree.getroot()

        for ch_el in root.findall(".//o:chapter", OSIS_NS):
            ch_osis = ch_el.get("osisID", "")
            mt_ch = int(ch_osis.split(".")[-1])

            for v_el in ch_el.findall("o:verse", OSIS_NS):
                v_osis = v_el.get("osisID", "")
                mt_v = int(v_osis.split(".")[-1])

                # Determine target (book, ch, v)
                if oshb_id == "Neh":
                    t_book, t_ch, t_v = "2Esdr", 10 + mt_ch, mt_v
                    sub_label = f"Nehemiah {mt_ch} (2 Esdras {t_ch})"
                elif oshb_id == "Ezra":
                    t_book, t_ch, t_v = "2Esdr", mt_ch, mt_v
                    sub_label = f"Ezra {mt_ch} (2 Esdras {t_ch})"
                elif oshb_id == "Ps":
                    t_book = "Ps"
                    t_ch, t_v = map_psalm_mt_to_lxx(mt_ch, mt_v)
                    if t_ch == mt_ch:
                        sub_label = f"Psalm {mt_ch} (Hebrew WLC)"
                    else:
                        sub_label = f"Hebrew Psalm {mt_ch} (LXX Psalm {t_ch})"
                else:
                    t_book, t_ch, t_v = target_book, mt_ch, mt_v
                    sub_label = f"{book_name} {t_ch} (Masoretic Hebrew)"

                words = []
                # Walk children in order to attach maqqef / sof-pasuq cleanly
                for child in v_el:
                    tag = child.tag.split("}")[-1]
                    if tag == "w":
                        surf = clean_hebrew_surface(child.text or "")
                        if not surf:
                            continue
                        lemma_attr = child.get("lemma", "")
                        morph_attr = child.get("morph", "")
                        snum = extract_strong_num(lemma_attr)
                        lid = ensure_lex(snum, morph_attr, lemma_attr)
                        mstr = decode_oshb_morph(morph_attr)
                        words.append([surf, lid, mstr])
                        total_words += 1
                    elif tag == "seg" and words:
                        stype = child.get("type", "")
                        if stype == "x-maqqef":
                            words[-1][0] += "־"
                        elif stype == "x-sof-pasuq":
                            words[-1][0] += "׃"

                if words:
                    all_chapters[(t_book, t_ch)][t_v].extend(words)
                    if (t_book, t_ch) not in chapter_meta:
                        chapter_meta[(t_book, t_ch)] = (f"{book_name} {t_ch}", sub_label)

    # Write all chapter files and build index.json in canonical books.json order
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}

    index_chapters = []
    sorted_keys = sorted(all_chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1]))

    for t_book, t_ch in sorted_keys:
        out_dir = os.path.join(HEB_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)
        eng_map = load_english_verses(t_book, t_ch)
        verses = []
        for v_num in sorted(all_chapters[(t_book, t_ch)].keys()):
            eng = eng_map.get(str(v_num), "")
            verses.append([v_num, all_chapters[(t_book, t_ch)][v_num], eng])
            total_verses += 1
        title, sub = chapter_meta[(t_book, t_ch)]
        ch_obj = {
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
            "note": "Westminster Leningrad Codex (Open Scriptures Hebrew Bible, CC BY 4.0) with full vowel points (niqqud), OSHB morphology, and Strong's Hebrew Dictionary glosses.",
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{t_ch}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
        index_chapters.append({
            "key": f"{t_book}/{t_ch}",
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
        })

    idx_obj = {
        "lang": "heb",
        "name": "Biblical Hebrew (WLC)",
        "dir": "rtl",
        "chapters": index_chapters,
    }
    with open(os.path.join(HEB_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx_obj, f, ensure_ascii=False, separators=(",", ":"))

    with open(os.path.join(HEB_DIR, "lex.json"), "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    print("DONE Stage 2 (Biblical Hebrew OT):")
    print(f"  Chapters written: {len(index_chapters)}")
    print(f"  Total verses:     {total_verses}")
    print(f"  Total words:      {total_words}")
    print(f"  Total lemmas:     {len(lex)}")


if __name__ == "__main__":
    main()
