#!/usr/bin/env python3
"""
Stage 3: Import the full surviving Gothic New Testament (Wulfila, 4th c. AD)
and full surviving Old Church Slavonic Gospels (Codex Marianus, 11th c. AD)
from syntacticus-treebank-data (PROIEL XML), using PROIEL's token-level
`alignment-id` links into `proiel/greek-nt.xml` + our own `data/lexicon.json`
to generate authentic Greek-aligned English glosses for every lemma.
"""
import json
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
PROIEL_DIR = os.path.join(SCRATCH, "syntacticus", "proiel")

PROIEL_TO_BOOK = {
    "MATT": ("Matt", "Matthew"),
    "MARK": ("Mark", "Mark"),
    "LUKE": ("Luke", "Luke"),
    "JOHN": ("John", "John"),
    "ROM": ("Rom", "Romans"),
    "1COR": ("1Cor", "1 Corinthians"),
    "2COR": ("2Cor", "2 Corinthians"),
    "GAL": ("Gal", "Galatians"),
    "EPH": ("Eph", "Ephesians"),
    "PHIL": ("Phil", "Philippians"),
    "COL": ("Col", "Colossians"),
    "1THESS": ("1Thess", "1 Thessalonians"),
    "2THESS": ("2Thess", "2 Thessalonians"),
    "1TIM": ("1Tim", "1 Timothy"),
    "2TIM": ("2Tim", "2 Timothy"),
    "TIT": ("Titus", "Titus"),
    "PHILEM": ("Phlm", "Philemon"),
}

POS_MAP = {
    "A-": "adjective",
    "C-": "conjunction",
    "Df": "adverb",
    "Dq": "adverb",
    "Du": "adverb",
    "F-": "foreign",
    "G-": "conjunction",
    "I-": "interjection",
    "Ma": "numeral",
    "Mo": "numeral",
    "Nb": "noun",
    "Ne": "proper noun",
    "Pc": "pronoun",
    "Pd": "demonstrative",
    "Pi": "interrogative",
    "Pk": "pronoun",
    "Pp": "pronoun",
    "Pr": "relative",
    "Ps": "possessive",
    "Pt": "pronoun",
    "Px": "pronoun",
    "Py": "pronoun",
    "R-": "preposition",
    "S-": "article",
    "V-": "verb",
    "X-": "word",
}


def norm_gk(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFD", s.lower().strip())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("ς", "σ")
    s = re.sub(r"[^α-ω]", "", s)
    return s


def norm_word(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFD", s.lower().strip())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.strip()


def decode_proiel_morph(pos, m):
    parts = []
    if not m or len(m) < 10:
        return POS_MAP.get(pos, "")
    person, number, tense, mood, voice, gender, case, degree, strength, infl = list(m[:10])
    if pos == "V-":
        tense_map = {"p": "pres.", "i": "impf.", "r": "perf.", "s": "pret.", "a": "aor.", "u": "pret.", "l": "plup.", "f": "fut.", "t": "fut. perf."}
        mood_map = {"i": "ind.", "s": "subj.", "m": "imp.", "o": "opt.", "n": "inf.", "p": "ptcp.", "d": "ger.", "g": "ger.", "u": "sup."}
        voice_map = {"p": "pass.", "m": "mid."}
        if tense in tense_map:
            parts.append(tense_map[tense])
        if mood in mood_map:
            parts.append(mood_map[mood])
        if voice in voice_map:
            parts.append(voice_map[voice])
        if person in "123" and number in "sdp":
            num_s = {"s": "sg.", "d": "du.", "p": "pl."}[number]
            parts.append(f"{person}{num_s}")
        elif number in "sdp":
            parts.append({"s": "sg.", "d": "du.", "p": "pl."}[number])
    else:
        case_map = {"n": "nom.", "g": "gen.", "d": "dat.", "a": "acc.", "b": "abl.", "v": "voc.", "i": "inst.", "l": "loc."}
        num_map = {"s": "sg.", "d": "du.", "p": "pl."}
        gen_map = {"m": "m.", "f": "f.", "n": "n."}
        deg_map = {"c": "comp.", "s": "superl."}
        if case in case_map:
            parts.append(case_map[case])
        if number in num_map:
            parts.append(num_map[number])
        if gender in gen_map:
            parts.append(gen_map[gender])
        if degree in deg_map:
            parts.append(deg_map[degree])
        if person in "123" and not parts:
            parts.append(f"{person}p.")
    if not parts:
        short_pos = {
            "C-": "conj.", "G-": "conj.", "Df": "adv.", "Dq": "adv.", "Du": "adv.",
            "R-": "prep.", "I-": "interj.", "S-": "art.", "Ne": "proper n.",
            "Nb": "noun", "A-": "adj.", "V-": "verb", "Ma": "num.", "Mo": "num.",
        }
        return short_pos.get(pos, POS_MAP.get(pos, ""))
    return " ".join(parts)


def load_greek_alignment_table():
    """Load Greek NT token id -> (gk_lemma, gk_gloss) using proiel/greek-nt.xml + data/lexicon.json."""
    lex_json = json.load(open(os.path.join(DATA_DIR, "lexicon.json"), "r", encoding="utf-8"))
    gk_gloss_by_norm = {}
    for entry in lex_json.values():
        if not entry or len(entry) < 2:
            continue
        lem, gl = entry[0], entry[1]
        if not gl or not gl.strip():
            continue
        nk = norm_gk(lem)
        if nk and nk not in gk_gloss_by_norm:
            gk_gloss_by_norm[nk] = (lem, gl.strip())

    tree = ET.parse(os.path.join(PROIEL_DIR, "greek-nt.xml"))
    root = tree.getroot()
    gk_by_id = {}
    for tok in root.findall(".//token"):
        tid = tok.get("id")
        if not tid:
            continue
        glem = re.sub(r"#\d+$", "", tok.get("lemma", "")).strip()
        if not glem:
            continue
        nk = norm_gk(glem)
        hit = gk_gloss_by_norm.get(nk)
        if hit:
            gk_by_id[tid] = hit  # (gk_headword, english_gloss)
        else:
            gk_by_id[tid] = (glem, "")
    print(f"Loaded {len(gk_by_id)} Greek NT alignment tokens ({len(gk_gloss_by_norm)} Greek glosses).")
    return gk_by_id


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def import_proiel_pack(lang_id, pack_name, xml_filename, source_note, gk_by_id, books_max_ch, book_rank):
    pack_dir = os.path.join(DATA_DIR, lang_id)
    os.makedirs(pack_dir, exist_ok=True)

    # Preserve existing hand-crafted rich lexicon
    lex_path = os.path.join(pack_dir, "lex.json")
    lex = json.load(open(lex_path, "r", encoding="utf-8")) if os.path.exists(lex_path) else {}
    existing_by_norm_pos = {}
    existing_by_norm = {}
    max_id = max((int(k) for k in lex.keys()), default=0)
    for k, entry in lex.items():
        lid = int(k)
        hw, gl, pos = entry[0], entry[1], entry[2]
        for part in hw.split("/"):
            nk = norm_word(part)
            if nk:
                existing_by_norm_pos.setdefault((nk, pos), lid)
                existing_by_norm.setdefault(nk, lid)

    tree = ET.parse(os.path.join(PROIEL_DIR, xml_filename))
    root = tree.getroot()

    # Pass 1: collect Greek alignment votes per (lemma, pos_code)
    align_votes = defaultdict(Counter)
    raw_tokens = []

    for tok in root.findall(".//token"):
        if tok.get("empty-token-sort"):
            continue
        cite = tok.get("citation-part", "")
        if not cite:
            continue
        parts = cite.split()
        if len(parts) < 2 or parts[0] not in PROIEL_TO_BOOK:
            continue
        t_book, book_name = PROIEL_TO_BOOK[parts[0]]
        ref = parts[1]
        if "." not in ref:
            continue
        ch_s, v_s = ref.split(".", 1)
        if not ch_s.isdigit():
            continue
        ch_num = int(ch_s)
        if ch_num < 1 or ch_num > books_max_ch.get(t_book, 999):
            continue
        vm = re.match(r"\d+", v_s)
        if not vm:
            continue
        v_num = int(vm.group(0))

        form = tok.get("form", "").strip()
        if not form:
            continue
        pre = tok.get("presentation-before", "").strip()
        post = tok.get("presentation-after", "").strip()
        # Keep standard punctuation, skip "..." lacuna markers on surface
        if pre == "...":
            pre = ""
        if post == "...":
            post = ""
        surf = (pre + form + post).strip()
        lemma = re.sub(r"#\d+$", "", tok.get("lemma", form)).strip() or form
        pos_code = tok.get("part-of-speech", "X-")
        morph_code = tok.get("morphology", "")
        aid = tok.get("alignment-id", "")

        if aid and aid in gk_by_id:
            glem, ggl = gk_by_id[aid]
            if ggl:
                align_votes[(lemma, pos_code)][(glem, ggl)] += 1

        raw_tokens.append((t_book, book_name, ch_num, v_num, surf, lemma, pos_code, morph_code))

    # Pass 2: build lexicon & chapters
    chapters = defaultdict(lambda: defaultdict(list))
    book_names = {}
    aligned_count = 0
    fallback_count = 0

    def get_or_create_lid(lemma, pos_code):
        nonlocal max_id, aligned_count, fallback_count
        pos = POS_MAP.get(pos_code, "word")
        nk = norm_word(lemma)
        if (nk, pos) in existing_by_norm_pos:
            return existing_by_norm_pos[(nk, pos)]
        if nk in existing_by_norm and pos not in ("verb", "noun"):
            return existing_by_norm[nk]

        votes = align_votes.get((lemma, pos_code))
        if votes:
            (glem, ggl), _ = votes.most_common(1)[0]
            gloss = ggl
            note = f"Translates Greek {glem}. {source_note}"
            aligned_count += 1
        elif pos_code == "Ne":
            gloss = lemma.capitalize() + " (proper name)"
            note = f"Biblical proper name. {source_note}"
        elif nk in existing_by_norm:
            ref = lex[str(existing_by_norm[nk])]
            gloss = ref[1]
            note = ref[3] if len(ref) > 3 else source_note
        else:
            gloss = f"{lemma} ({pos})"
            note = source_note
            fallback_count += 1

        max_id += 1
        lex[str(max_id)] = [lemma, gloss, pos, note]
        existing_by_norm_pos[(nk, pos)] = max_id
        existing_by_norm.setdefault(nk, max_id)
        return max_id

    for t_book, book_name, ch_num, v_num, surf, lemma, pos_code, morph_code in raw_tokens:
        lid = get_or_create_lid(lemma, pos_code)
        mstr = decode_proiel_morph(pos_code, morph_code)
        chapters[(t_book, ch_num)][v_num].append([surf, lid, mstr])
        book_names[t_book] = book_name

    # Write chapter JSONs & index.json
    sorted_keys = sorted(chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1]))
    index_chapters = []
    total_verses = 0
    total_words = 0

    for t_book, ch_num in sorted_keys:
        out_dir = os.path.join(pack_dir, t_book)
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
            "sub": f"{bname} {ch_num} ({pack_name})",
            "note": source_note,
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{ch_num}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
        index_chapters.append({
            "key": f"{t_book}/{ch_num}",
            "book": t_book,
            "ch": str(ch_num),
            "title": f"{bname} {ch_num}",
            "sub": f"{bname} {ch_num} ({pack_name})",
        })

    idx_obj = {
        "lang": lang_id,
        "name": pack_name,
        "dir": "ltr",
        "chapters": index_chapters,
    }
    with open(os.path.join(pack_dir, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx_obj, f, ensure_ascii=False, separators=(",", ":"))
    with open(lex_path, "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    print(f"DONE {pack_name} ({lang_id}):")
    print(f"  Chapters: {len(index_chapters)}, Verses: {total_verses}, Words: {total_words}")
    print(f"  Lemmas: {len(lex)} (Greek-aligned new: {aligned_count}, fallback: {fallback_count})")


def main():
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    books_max_ch = {b["id"]: len(b["chapters"]) for b in books_json}
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}

    gk_by_id = load_greek_alignment_table()

    import_proiel_pack(
        "got",
        "Gothic (Wulfila)",
        "gothic-nt.xml",
        "Wulfila's 4th-century Gothic Bible (Codex Argenteus & Ambrosian manuscripts), morphologically tagged from the PROIEL treebank with Greek-aligned glosses.",
        gk_by_id,
        books_max_ch,
        book_rank,
    )
    import_proiel_pack(
        "chu",
        "Old Church Slavonic (Codex Marianus)",
        "marianus.xml",
        "11th-century Old Church Slavonic Gospels (Codex Marianus, Glagolitic/Cyrillic), morphologically tagged from the PROIEL/TOROT treebank with Greek-aligned glosses.",
        gk_by_id,
        books_max_ch,
        book_rank,
    )


if __name__ == "__main__":
    main()
