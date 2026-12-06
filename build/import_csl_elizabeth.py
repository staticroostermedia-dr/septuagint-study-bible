#!/usr/bin/env python3
"""
Step 3: Import the COMPLETE 1751/1757 Church Slavonic Elizabeth Bible
(78 books: all 39 OT + full Orthodox Apocrypha + all 27 NT, including Psalm 151)
from scrollmapper/bible_databases CSlElizabeth.json into data/chu/,
matching words against our 57,556-word scholar-tagged PROIEL Codex Marianus
lexicon (normalized from OCS -> modern Church Slavonic orthography).
"""
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
CHU_DIR = os.path.join(DATA_DIR, "chu")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
CSL_JSON = os.path.join(SCRATCH, "CSlElizabeth.json")

BOOK_MAP = {
    "Genesis": ("Gen", "Genesis"),
    "Exodus": ("Exod", "Exodus"),
    "Leviticus": ("Lev", "Leviticus"),
    "Numbers": ("Num", "Numbers"),
    "Deuteronomy": ("Deut", "Deuteronomy"),
    "Joshua": ("Josh", "Joshua"),
    "Judges": ("Judg", "Judges"),
    "Ruth": ("Ruth", "Ruth"),
    "I Samuel": ("1Sam", "1 Samuel"),
    "II Samuel": ("2Sam", "2 Samuel"),
    "I Kings": ("1Kgs", "1 Kings"),
    "II Kings": ("2Kgs", "2 Kings"),
    "I Chronicles": ("1Chr", "1 Chronicles"),
    "II Chronicles": ("2Chr", "2 Chronicles"),
    "Prayer of Manasses": ("PrMan", "Prayer of Manasseh"),
    "Ezra": ("2Esdr", "Ezra–Nehemiah"),
    "Nehemiah": ("2Esdr", "Ezra–Nehemiah"),
    "I Esdras": ("1Esdr", "1 Esdras"),
    "II Esdras": ("4Esdr", "4 Esdras"),
    "Tobit": ("Tob", "Tobit"),
    "Judith": ("Jdt", "Judith"),
    "Esther": ("Esth", "Esther"),
    "Job": ("Job", "Job"),
    "Psalms": ("Ps", "Psalms"),
    "Proverbs": ("Prov", "Proverbs"),
    "Ecclesiastes": ("Eccl", "Ecclesiastes"),
    "Song of Solomon": ("Song", "Song of Songs"),
    "Wisdom": ("Wis", "Wisdom of Solomon"),
    "Sirach": ("Sir", "Sirach"),
    "Isaiah": ("Isa", "Isaiah"),
    "Jeremiah": ("Jer", "Jeremiah"),
    "Lamentations": ("Lam", "Lamentations"),
    "Epistle of Jeremiah": ("EpJer", "Epistle of Jeremiah"),
    "Baruch": ("Bar", "Baruch"),
    "Ezekiel": ("Ezek", "Ezekiel"),
    "Daniel": ("Dan", "Daniel"),
    "Hosea": ("Hos", "Hosea"),
    "Joel": ("Joel", "Joel"),
    "Amos": ("Amos", "Amos"),
    "Obadiah": ("Obad", "Obadiah"),
    "Jonah": ("Jonah", "Jonah"),
    "Micah": ("Mic", "Micah"),
    "Nahum": ("Nah", "Nahum"),
    "Habakkuk": ("Hab", "Habakkuk"),
    "Zephaniah": ("Zeph", "Zephaniah"),
    "Haggai": ("Hag", "Haggai"),
    "Zechariah": ("Zech", "Zechariah"),
    "Malachi": ("Mal", "Malachi"),
    "I Maccabees": ("1Macc", "1 Maccabees"),
    "II Maccabees": ("2Macc", "2 Maccabees"),
    "III Maccabees": ("3Macc", "3 Maccabees"),
    "Matthew": ("Matt", "Matthew"),
    "Mark": ("Mark", "Mark"),
    "Luke": ("Luke", "Luke"),
    "John": ("John", "John"),
    "Acts": ("Acts", "Acts"),
    "James": ("Jas", "James"),
    "I Peter": ("1Pet", "1 Peter"),
    "II Peter": ("2Pet", "2 Peter"),
    "I John": ("1John", "1 John"),
    "II John": ("2John", "2 John"),
    "III John": ("3John", "3 John"),
    "Jude": ("Jude", "Jude"),
    "Romans": ("Rom", "Romans"),
    "I Corinthians": ("1Cor", "1 Corinthians"),
    "II Corinthians": ("2Cor", "2 Corinthians"),
    "Galatians": ("Gal", "Galatians"),
    "Ephesians": ("Eph", "Ephesians"),
    "Philippians": ("Phil", "Philippians"),
    "Colossians": ("Col", "Colossians"),
    "I Thessalonians": ("1Thess", "1 Thessalonians"),
    "II Thessalonians": ("2Thess", "2 Thessalonians"),
    "I Timothy": ("1Tim", "1 Timothy"),
    "II Timothy": ("2Tim", "2 Timothy"),
    "Titus": ("Titus", "Titus"),
    "Philemon": ("Phlm", "Philemon"),
    "Hebrews": ("Heb", "Hebrews"),
    "Revelation of John": ("Rev", "Revelation"),
}

# Normalize OCS & Church Slavonic Cyrillic to a common modern-Cyrillic lookup key
OCS_TRANS = str.maketrans({
    "ѣ": "е", "ѧ": "я", "ѩ": "я", "ѫ": "у", "ѭ": "ю",
    "і": "и", "ї": "и", "ѵ": "и", "ꙇ": "и", "ѡ": "о", "ѿ": "от",
    "ѕ": "з", "ѳ": "ф", "ѥ": "е", "ꙗ": "я", "є": "е", "ё": "е",
    "ѹ": "у", "ꙋ": "у", "ꙑ": "ы", "ь": "", "ъ": "",
})


def norm_slav(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFD", s.lower().strip())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("ѯ", "кс").replace("ѱ", "пс").replace("щ", "шт")
    s = s.translate(OCS_TRANS)
    s = re.sub(r"[^а-я]", "", s)
    return s


# Curated high-frequency Church Slavonic Bible words (especially OT vocabulary)
SLAV_EXTRA = [
    ("бог", "Бог", "God", "noun"),
    ("господ", "Господь", "Lord", "noun"),
    ("иисус", "Иисус", "Jesus", "proper noun"),
    ("христос", "Христос", "Christ, the Anointed One", "proper noun"),
    ("дух", "дух", "spirit, Spirit, breath", "noun"),
    ("небо", "небо", "heaven, sky", "noun"),
    ("земля", "земля", "earth, land, ground", "noun"),
    ("землю", "земля", "earth, land (acc. sg.)", "noun"),
    ("начале", "начало", "beginning (loc. sg.)", "noun"),
    ("сотвори", "сотворити", "created, made (aor. 3sg.)", "verb"),
    ("свет", "свет", "light", "noun"),
    ("тма", "тьма", "darkness", "noun"),
    ("вода", "вода", "water", "noun"),
    ("ден", "день", "day", "noun"),
    ("ношт", "нощь", "night", "noun"),
    ("человек", "человек", "man, human being", "noun"),
    ("син", "сын", "son", "noun"),
    ("сын", "сын", "son", "noun"),
    ("отец", "отец", "father", "noun"),
    ("мати", "мати", "mother", "noun"),
    ("брат", "брат", "brother", "noun"),
    ("жена", "жена", "woman, wife", "noun"),
    ("цар", "царь", "king", "noun"),
    ("царство", "царство", "kingdom", "noun"),
    ("слово", "слово", "word, Word (Logos)", "noun"),
    ("имя", "имя", "name", "noun"),
    ("закон", "закон", "law, Torah", "noun"),
    ("пророк", "пророк", "prophet", "noun"),
    ("святый", "святый", "holy, saint", "adjective"),
    ("свят", "святый", "holy", "adjective"),
    ("мир", "мир", "peace; world", "noun"),
    ("живот", "живот", "life", "noun"),
    ("смерт", "смерть", "death", "noun"),
    ("грех", "грех", "sin", "noun"),
    ("правда", "правда", "righteousness, truth, justice", "noun"),
    ("истина", "истина", "truth", "noun"),
    ("милост", "милость", "mercy, lovingkindness", "noun"),
    ("слава", "слава", "glory", "noun"),
    ("душа", "душа", "soul, life", "noun"),
    ("сердце", "сердце", "heart", "noun"),
    ("дом", "дом", "house, household", "noun"),
    ("град", "град", "city", "noun"),
    ("пут", "путь", "way, road, path", "noun"),
    ("народ", "народ", "people, nation", "noun"),
    ("кров", "кровь", "blood", "noun"),
    ("хлеб", "хлеб", "bread, loaf", "noun"),
    ("вино", "вино", "wine", "noun"),
    ("море", "море", "sea", "noun"),
    ("гора", "гора", "mountain, hill", "noun"),
    ("огн", "огнь", "fire", "noun"),
    ("камен", "камень", "stone, rock", "noun"),
    ("древо", "древо", "tree, wood", "noun"),
    ("солнце", "солнце", "sun", "noun"),
    ("луна", "луна", "moon", "noun"),
    ("время", "время", "time, season", "noun"),
    ("век", "век", "age, eternity", "noun"),
    ("амин", "аминь", "amen, truly", "particle"),
    ("аллилуиа", "аллилуиа", "Alleluia (praise the LORD)", "interjection"),
    ("и", "и", "and, also, even", "conjunction"),
    ("в", "в / во", "in, into, at", "preposition"),
    ("во", "во", "in, into, at", "preposition"),
    ("на", "на", "on, upon, to, against", "preposition"),
    ("к", "к / ко", "to, toward", "preposition"),
    ("ко", "ко", "to, toward", "preposition"),
    ("от", "от", "from, of, by", "preposition"),
    ("с", "с / со", "with; from", "preposition"),
    ("со", "со", "with", "preposition"),
    ("о", "о / об", "about, concerning, in", "preposition"),
    ("по", "по", "according to, along, after", "preposition"),
    ("за", "за", "for, behind, beyond", "preposition"),
    ("из", "из", "out of, from", "preposition"),
    ("до", "до", "until, unto, as far as", "preposition"),
    ("у", "у", "at, by, with", "preposition"),
    ("при", "при", "near, at, in the time of", "preposition"),
    ("пред", "пред", "before, in front of", "preposition"),
    ("над", "над", "over, above", "preposition"),
    ("под", "под", "under, beneath", "preposition"),
    ("не", "не", "not", "particle"),
    ("ни", "ни", "neither, nor, not even", "conjunction"),
    ("но", "но", "but", "conjunction"),
    ("а", "а", "and, but", "conjunction"),
    ("же", "же", "and, but, indeed (postpositive)", "particle"),
    ("бо", "бо", "for, because (postpositive)", "conjunction"),
    ("яко", "яко", "that, because, as, for", "conjunction"),
    ("аште", "аще", "if", "conjunction"),
    ("да", "да", "that, in order that, let", "conjunction"),
    ("или", "или", "or", "conjunction"),
    ("рече", "рещи", "said, spoke (aor. 3sg.)", "verb"),
    ("глагола", "глаголати", "spoke, said (aor. 3sg.)", "verb"),
    ("быст", "быти", "was, became, came to pass (aor. 3sg.)", "verb"),
    ("ест", "быти", "is (pres. 3sg.)", "verb"),
    ("суть", "быти", "are (pres. 3pl.)", "verb"),
    ("сут", "быти", "are (pres. 3pl.)", "verb"),
    ("аз", "аз", "I", "pronoun"),
    ("ты", "ты", "thou, you (sg.)", "pronoun"),
    ("он", "он", "he", "pronoun"),
    ("мы", "мы", "we", "pronoun"),
    ("вы", "вы", "ye, you (pl.)", "pronoun"),
    ("они", "они", "they", "pronoun"),
    ("его", "он", "him, his (gen./acc. sg.)", "pronoun"),
    ("ему", "он", "to him (dat. sg.)", "pronoun"),
    ("их", "они", "them, their (gen./acc. pl.)", "pronoun"),
    ("им", "они", "to them (dat. pl.)", "pronoun"),
    ("мой", "мой", "my, mine", "possessive"),
    ("твой", "твой", "thy, your (sg.)", "possessive"),
    ("наш", "наш", "our", "possessive"),
    ("ваш", "ваш", "your (pl.)", "possessive"),
    ("свой", "свой", "one's own", "possessive"),
    ("вся", "весь", "all, every, whole", "pronoun"),
    ("вси", "весь", "all (nom. pl.)", "pronoun"),
    ("весь", "весь", "all, whole", "pronoun"),
    ("сей", "сей", "this", "demonstrative"),
    ("той", "той", "that", "demonstrative"),
    ("иже", "иже", "who, which, that (rel.)", "relative"),
    ("еже", "иже", "which, that (neut. rel.)", "relative"),
    ("яже", "иже", "who, which (fem. rel.)", "relative"),
    # Top 50+ Church Slavonic OT/NT high-frequency words & full-spelled nomina sacra
    ("убо", "убо", "therefore, then, indeed", "conjunction"),
    ("сие", "сей", "this (nom./acc. sg. n.)", "demonstrative"),
    ("сия", "сей", "these (pl. n./f.)", "demonstrative"),
    ("сего", "сей", "of this (gen. sg.)", "demonstrative"),
    ("сему", "сей", "to this (dat. sg.)", "demonstrative"),
    ("глаголя", "глаголати", "saying, speaking (ptcp.)", "verb"),
    ("быша", "быти", "were, became (aor. 3pl.)", "verb"),
    ("бяше", "быти", "was (impf. 3sg.)", "verb"),
    ("бяху", "быти", "were (impf. 3pl.)", "verb"),
    ("будет", "быти", "will be (fut. 3sg.)", "verb"),
    ("будут", "быти", "will be (fut. 3pl.)", "verb"),
    ("прииде", "приити", "came, arrived (aor. 3sg.)", "verb"),
    ("приидоша", "приити", "came, arrived (aor. 3pl.)", "verb"),
    ("изыде", "изыти", "went out, departed (aor. 3sg.)", "verb"),
    ("изыдоша", "изыти", "went out (aor. 3pl.)", "verb"),
    ("даде", "дати", "gave (aor. 3sg.)", "verb"),
    ("даша", "дати", "gave (aor. 3pl.)", "verb"),
    ("взя", "взяти", "took, received (aor. 3sg.)", "verb"),
    ("взяша", "взяти", "took (aor. 3pl.)", "verb"),
    ("реша", "рещи", "said, spoke (aor. 3pl.)", "verb"),
    ("сотвориша", "сотворити", "did, made (aor. 3pl.)", "verb"),
    ("елика", "елик", "as many as, whatever, as much as", "pronoun"),
    ("елико", "елик", "as much as, whatever", "pronoun"),
    ("окрест", "окрест", "around, round about", "preposition"),
    ("посреде", "посреде", "in the midst of, among", "preposition"),
    ("между", "между", "between, among", "preposition"),
    ("вслед", "вслед", "after, following behind", "preposition"),
    ("аки", "аки", "as, like, as if", "conjunction"),
    ("ктому", "ктому", "anymore, any longer, further", "adverb"),
    ("кийждо", "кийждо", "each, every one", "pronoun"),
    ("тысяшт", "тысяща", "thousand", "numeral"),
    ("божия", "божий", "of God, divine (adj.)", "adjective"),
    ("божий", "божий", "of God, divine (adj.)", "adjective"),
    ("божию", "божий", "of God, divine (adj.)", "adjective"),
    ("господен", "господень", "of the Lord, the Lord's (adj.)", "adjective"),
    ("господня", "господень", "of the Lord, the Lord's (adj.)", "adjective"),
    ("господню", "господень", "of the Lord, the Lord's (adj.)", "adjective"),
    ("давид", "Давид", "David", "proper noun"),
    ("моисей", "Моисей", "Moses", "proper noun"),
    ("моисея", "Моисей", "Moses (gen./acc.)", "proper noun"),
    ("израил", "Израиль", "Israel", "proper noun"),
    ("израилев", "Израилев", "of Israel, Israelite", "adjective"),
    ("иерусалим", "Иерусалим", "Jerusalem", "proper noun"),
    ("иуда", "Иуда", "Judah, Judas", "proper noun"),
    ("иудей", "Иудей", "Jew, Judean", "proper noun"),
    ("египет", "Египет", "Egypt", "proper noun"),
    ("вавилон", "Вавилон", "Babylon", "proper noun"),
    ("авраам", "Авраам", "Abraham", "proper noun"),
    ("иаков", "Иаков", "Jacob, James", "proper noun"),
    ("исаак", "Исаак", "Isaac", "proper noun"),
    ("саул", "Саул", "Saul", "proper noun"),
    ("соломон", "Соломон", "Solomon", "proper noun"),
    ("аарон", "Аарон", "Aaron", "proper noun"),
    ("иосиф", "Иосиф", "Joseph", "proper noun"),
    ("муж", "муж", "man, husband", "noun"),
    ("рука", "рука", "hand, arm", "noun"),
    ("око", "око", "eye", "noun"),
    ("ухо", "ухо", "ear", "noun"),
    ("глава", "глава", "head", "noun"),
    ("тело", "тело", "body", "noun"),
    ("един", "един", "one, alone", "numeral"),
    ("два", "два", "two", "numeral"),
    ("три", "три", "three", "numeral"),
    ("седм", "седмь", "seven", "numeral"),
    ("десят", "десять", "ten", "numeral"),
]


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def main():
    # 1. Build surface + stem lookup from pristine PROIEL Codex Marianus in Classics (57,556 words)
    lex_path = os.path.join(CHU_DIR, "lex.json")
    old_idx_path = os.path.join(CHU_DIR, "index.json")
    cl_chu_lex = json.load(open("/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/data/lex_chu.json", "r", encoding="utf-8"))
    lex = {}
    for k, e in cl_chu_lex["lex"].items():
        lex[k] = [e["l"], e["g"], e["p"].lower(), e.get("e", "")]
    max_lid = max((int(k) for k in lex.keys()), default=0)

    surf_votes = defaultdict(Counter)
    cm_dir = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/data/works/codex-marianus"
    m_list = cl_chu_lex.get("morph", [""])
    for fn in os.listdir(cm_dir):
        if not fn.endswith(".json"):
            continue
        d = json.load(open(os.path.join(cm_dir, fn), "r", encoding="utf-8"))
        for v in d:
            for surf, _trail, lid, mid in v[1]:
                ns = norm_slav(surf)
                if ns:
                    morph = m_list[mid] if mid < len(m_list) else ""
                    surf_votes[ns][(lid, morph)] += 1

    # Also seed from lex headwords
    for k, entry in lex.items():
        ns = norm_slav(entry[0])
        if ns and ns not in surf_votes:
            surf_votes[ns][(int(k), entry[2])] += 1

    surf_map = {k: cnt.most_common(1)[0][0] for k, cnt in surf_votes.items()}

    # Add curated high-frequency Church Slavonic Bible words (takes precedence for clean OT glosses)
    for nk, hw, gl, pos in SLAV_EXTRA:
        max_lid += 1
        lex[str(max_lid)] = [hw, gl, pos, "Church Slavonic Bible (1751 Elizabeth edition)."]
        surf_map[nk] = (max_lid, pos)

    # Build Slavic stem lookup from all headwords & SLAV_EXTRA (min stem len 4 to avoid false hits)
    SLAV_ENDINGS = (
        "ове", "еве", "ами", "ями", "еви", "ови", "аго", "яго", "ому", "ему", "ыми", "ими",
        "оша", "аша", "иша", "еша", "сте", "ити", "ати", "ети", "яти", "ути", "ыти",
        "ов", "ев", "ом", "ем", "ах", "ях", "ых", "их", "их", "ей", "ий", "ый", "ой", "ая", "яя", "ое", "ее", "ые", "ие", "ую", "юю",
        "ша", "ше", "ху", "ет", "ит", "ут", "ют", "ат", "ят", "ши", "ти",
        "а", "я", "у", "ю", "ы", "и", "е", "о",
    )
    stem_map = {}
    for k, entry in lex.items():
        lid = int(k)
        ns = norm_slav(entry[0])
        if len(ns) >= 4:
            stem_map.setdefault(ns, (lid, entry[2]))
            for end in SLAV_ENDINGS:
                if ns.endswith(end) and len(ns) - len(end) >= 4:
                    stem_map.setdefault(ns[:-len(end)], (lid, entry[2]))
    # Ensure SLAV_EXTRA stems override
    for nk, hw, gl, pos in SLAV_EXTRA:
        lid = surf_map[nk][0]
        if len(nk) >= 4:
            stem_map[nk] = (lid, pos)

    HONEST_FB = 9999
    lex[str(HONEST_FB)] = [
        "Church Slavonic",
        "Church Slavonic form (tap Wiktionary below)",
        "word",
        "1751/1757 Church Slavonic Elizabeth Bible.",
    ]
    print(f"Slavonic lookup ready: {len(surf_map)} surface forms, {len(stem_map)} stems, {len(lex)} lemmas.")

    def lookup_slav(tok):
        ns = norm_slav(tok)
        if not ns:
            return HONEST_FB, ""
        if ns in surf_map:
            return surf_map[ns]
        if len(ns) >= 4:
            if ns in stem_map:
                return stem_map[ns]
            for end in SLAV_ENDINGS:
                if ns.endswith(end) and len(ns) - len(end) >= 4:
                    st = ns[:-len(end)]
                    if st in stem_map:
                        return stem_map[st]
                    if st in surf_map:
                        return surf_map[st]
        return HONEST_FB, "Slav."

    # 2. Parse CSlElizabeth.json
    csl = json.load(open(CSL_JSON, "r", encoding="utf-8"))
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}
    books_max_ch = {b["id"]: len(b["chapters"]) for b in books_json}

    chapters = defaultdict(lambda: defaultdict(list))
    ch_meta = {}
    matched = fallback = 0

    for b_obj in csl["books"]:
        b_name_raw = b_obj["name"]
        if b_name_raw not in BOOK_MAP:
            continue
        t_book, book_name = BOOK_MAP[b_name_raw]
        for ch_obj in b_obj["chapters"]:
            raw_ch = int(ch_obj["chapter"])
            if b_name_raw == "Nehemiah":
                t_ch = 10 + raw_ch
                sub_label = f"Nehemiah {raw_ch} (2 Esdras {t_ch} · Elizabeth 1751)"
            elif b_name_raw == "Ezra":
                t_ch = raw_ch
                sub_label = f"Ezra {raw_ch} (2 Esdras {t_ch} · Elizabeth 1751)"
            else:
                t_ch = raw_ch
                sub_label = f"{book_name} {t_ch} (Church Slavonic 1751)"

            if t_ch > books_max_ch.get(t_book, 999):
                continue

            for v_obj in ch_obj["verses"]:
                v_num = int(v_obj["verse"])
                text = (v_obj.get("text") or "").strip()
                if not text:
                    continue
                wlist = []
                for tok in text.split():
                    lid, m = lookup_slav(tok)
                    if lid == HONEST_FB:
                        fallback += 1
                    else:
                        matched += 1
                    wlist.append([tok, lid, m])
                if wlist:
                    chapters[(t_book, t_ch)][v_num].extend(wlist)
                    ch_meta.setdefault((t_book, t_ch), (f"{book_name} {t_ch}", sub_label))

    # 3. Write all chapters & rebuild data/chu/index.json
    index_chapters = []
    total_verses = 0
    for (t_book, t_ch) in sorted(chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1])):
        out_dir = os.path.join(CHU_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)
        eng_map = load_english_verses(t_book, t_ch)
        verses = []
        for v_num in sorted(chapters[(t_book, t_ch)].keys()):
            verses.append([v_num, chapters[(t_book, t_ch)][v_num], eng_map.get(str(v_num), "")])
            total_verses += 1
        title, sub = ch_meta[(t_book, t_ch)]
        ch_data = {
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
            "note": "Church Slavonic Elizabeth Bible (1751/1757 — full 77-book Orthodox canon following the Septuagint), matched against our PROIEL Codex Marianus lexicon.",
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{t_ch}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_data, f, ensure_ascii=False, separators=(",", ":"))
        index_chapters.append({
            "key": f"{t_book}/{t_ch}",
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
        })

    idx_obj = {
        "lang": "chu",
        "name": "Church Slavonic (1751 Elizabeth Bible)",
        "dir": "ltr",
        "chapters": index_chapters,
    }
    with open(old_idx_path, "w", encoding="utf-8") as f:
        json.dump(idx_obj, f, ensure_ascii=False, separators=(",", ":"))
    with open(lex_path, "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    tot = matched + fallback
    pct = 100.0 * matched / tot if tot else 0.0
    print("DONE Step 3 (Church Slavonic 1751 Full Bible + Apocrypha):")
    print(f"  Chapters written: {len(index_chapters)} ({total_verses} verses)")
    print(f"  Total words:      {tot} (Marianus/Slav matched: {matched} = {pct:.1f}%, honest fallback: {fallback})")
    print(f"  Total lemmas:     {len(lex)}")


if __name__ == "__main__":
    main()
