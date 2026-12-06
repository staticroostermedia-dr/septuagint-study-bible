#!/usr/bin/env python3
"""
Import Franz Delitzsch's 1885 vocalized Hebrew New Testament (27 books, 260 ch)
from HebDelitzsch/base.osis into data/hebrew/ alongside the complete OSHB OT.
Matches words with high accuracy against our 305,507-word OSHB OT corpus +
Strong's Hebrew Dictionary + curated NT proper names/terms, without ever
fabricating a gloss.
"""
import json
import os
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
HEB_DIR = os.path.join(DATA_DIR, "hebrew")  # NEVER data/heb!
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
DELITZSCH_OSIS = os.path.join(SCRATCH, "hebdelitzsch", "base.osis")

OSIS_NS = {"o": "http://www.bibletechnologies.net/2003/OSIS/namespace"}

NIQQUD_RE = re.compile(r"[\u0591-\u05C7]")
PUNCT_STRIP_RE = re.compile(r"[\u05BE\u05C3.,;:!?\"'()\[\]—–-]+")


def norm_vow(s):
    """Normalize vocalized Hebrew (strip maqqef, sof-pasuq, punctuation, cantillation)."""
    s = re.sub(r"[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C4-\u05C6]", "", s)
    s = PUNCT_STRIP_RE.sub("", s)
    return s.strip()


def norm_cons(s):
    """Strip all vowel points & punctuation to bare Hebrew consonants."""
    s = NIQQUD_RE.sub("", s)
    s = PUNCT_STRIP_RE.sub("", s)
    return s.strip()


# Curated NT Hebrew proper names & Rabbinic/NT terms not in the OT
# Stored at IDs 9100+ in data/hebrew/lex.json
NT_GLOSSARY = [
    (9101, "יֵשׁוּעַ", "Jesus (Yeshua — 'the LORD saves')", "proper noun", "Hebrew name of Jesus; shortened form of Yehoshua (Joshua)."),
    (9102, "פֶּטְרוֹס", "Peter", "proper noun", "Greek Petros ('rock'); Aramaic Cephas."),
    (9103, "פּוֹלוֹס", "Paul", "proper noun", "The Apostle Paul (Saul of Tarsus)."),
    (9104, "יוֹחָנָן", "John", "proper noun", "Hebrew Yochanan ('YHWH is gracious')."),
    (9105, "שָׁלִיחַ", "apostle, messenger, emissary", "noun", "Hebrew shaliach ('one sent'); corresponds to Greek apostolos."),
    (9106, "שְׁלִיחִים", "apostles, emissaries", "noun", "Plural of shaliach ('one sent')."),
    (9107, "תַּלְמִיד", "disciple, student, learner", "noun", "Hebrew talmid; corresponds to Greek mathētēs."),
    (9108, "תַּלְמִידִים", "disciples, students", "noun", "Plural of talmid ('disciple')."),
    (9109, "בְּשׂוֹרָה", "gospel, good news, glad tidings", "noun", "Hebrew besorah; corresponds to Greek euangelion."),
    (9110, "פְּרוּשִׁים", "Pharisees", "proper noun", "Hebrew Perushim ('separated ones')."),
    (9111, "פָּרוּשׁ", "Pharisee", "proper noun", "Singular of Perushim (Pharisees)."),
    (9112, "צְדוּקִים", "Sadducees", "proper noun", "Hebrew Tzeduqim (Sadducees)."),
    (9113, "נָצְרַת", "Nazareth", "proper noun", "Town in Galilee where Jesus grew up."),
    (9114, "נָצְרִי", "Nazarene, of Nazareth", "adjective", "From Nazareth."),
    (9115, "גָּלִיל", "Galilee", "proper noun", "Northern region of Israel."),
    (9116, "פִּילָטוֹס", "Pilate (Pontius Pilate)", "proper noun", "Roman prefect of Judea."),
    (9117, "הוֹרְדוֹס", "Herod", "proper noun", "King Herod / Herodian rulers."),
    (9118, "קֵיסָר", "Caesar, emperor", "proper noun", "Roman imperial title (Latin Caesar)."),
    (9119, "בֵּית הַכְּנֶסֶת", "synagogue", "noun", "House of assembly (synagogue)."),
    (9120, "כְּנֶסֶת", "synagogue, assembly", "noun", "Assembly, congregation, synagogue."),
    (9121, "קְהִלָּה", "church, congregation, assembly", "noun", "Corresponds to Greek ekklēsia."),
    (9122, "טְבִילָה", "baptism, immersion", "noun", "Ritual immersion; corresponds to Greek baptisma."),
    (9123, "מַטְבִּיל", "Baptist, one who baptizes", "noun", "Participle of taval ('to immerse, baptize')."),
    (9124, "צְלָב", "cross", "noun", "Corresponds to Greek stauros."),
    (9125, "צָלַב", "to crucify", "verb", "Corresponds to Greek stauroō."),
    (9126, "מַלְכוּת", "kingdom, reign, sovereignty", "noun", "Hebrew malkhut (kingdom of heaven / God)."),
    (9127, "כֵּיפָא", "Cephas (Peter)", "proper noun", "Aramaic Kepha ('rock')."),
    (9128, "אַנְדְּרֵי", "Andrew", "proper noun", "Apostle Andrew."),
    (9129, "אַנְדְּרָי", "Andrew", "proper noun", "Apostle Andrew."),
    (9130, "פִילִפּוֹס", "Philip", "proper noun", "Philip."),
    (9131, "תּוֹמָא", "Thomas", "proper noun", "Aramaic Toma ('twin')."),
    (9132, "מַתַּי", "Matthew", "proper noun", "Hebrew Mattai (short for Mattityahu)."),
    (9133, "מַרְקוֹס", "Mark", "proper noun", "Mark the Evangelist."),
    (9134, "לוּקָס", "Luke", "proper noun", "Luke the Evangelist."),
    (9135, "בַּרְנָבָא", "Barnabas", "proper noun", "Barnabas ('son of encouragement')."),
    (9136, "טִימוֹתֵאוֹס", "Timothy", "proper noun", "Timothy."),
    (9137, "טִיטוֹס", "Titus", "proper noun", "Titus."),
    (9138, "סְטֵפָנוֹס", "Stephen", "proper noun", "Stephen, the first martyr."),
    (9139, "לַעְזָר", "Lazarus", "proper noun", "Shortened form of Eleazar."),
    (9140, "מַרְתָּא", "Martha", "proper noun", "Aramaic Marta ('lady, mistress')."),
    (9141, "מַגְדָּלִית", "Magdalene", "proper noun", "From Magdala."),
    (9142, "קְרִיּוֹת", "Iscariot (Kerioth)", "proper noun", "Ish-Kerioth ('man of Kerioth')."),
    (9143, "בַּר־אַבָּא", "Barabbas", "proper noun", "Aramaic Bar-Abba ('son of the father')."),
    (9144, "זַבְדַּי", "Zebedee", "proper noun", "Father of James and John."),
    (9145, "חַלְפַּי", "Alphaeus", "proper noun", "Alphaeus."),
    (9146, "קַיָּפָא", "Caiaphas", "proper noun", "High Priest Caiaphas."),
    (9147, "חָנָן", "Annas", "proper noun", "High Priest Annas."),
    (9148, "אַנְטִיּוֹכְיָא", "Antioch", "proper noun", "Antioch."),
    (9149, "רוֹמָא", "Rome", "proper noun", "Rome."),
    (9150, "רוֹמִי", "Roman", "adjective", "Roman."),
    (9151, "קוֹרִנְתּוֹס", "Corinth", "proper noun", "Corinth."),
    (9152, "אֶפֶסוֹס", "Ephesus", "proper noun", "Ephesus."),
    (9153, "גָּלַטְיָא", "Galatia", "proper noun", "Galatia."),
    (9154, "מָקְדוֹנְיָא", "Macedonia", "proper noun", "Macedonia."),
    (9155, "אַסְיָא", "Asia", "proper noun", "Roman province of Asia."),
    (9156, "אַתּוּנָא", "Athens", "proper noun", "Athens."),
    (9157, "בֵּית־עַנְיָא", "Bethany", "proper noun", "Bethany."),
    (9158, "בֵּית־צַיְדָא", "Bethsaida", "proper noun", "Bethsaida."),
    (9159, "כְּפַר־נַחוּם", "Capernaum", "proper noun", "Capernaum."),
    (9160, "שֹׁמְרוֹנִי", "Samaritan", "proper noun", "Samaritan."),
    (9161, "יְוָנִי", "Greek", "adjective", "Greek."),
    (9162, "יְוָנִים", "Greeks", "proper noun", "Greeks."),
    (9163, "סַנְהֶדְרִין", "Sanhedrin, council", "noun", "The high Jewish council (from Greek synedrion)."),
    (9164, "רַבִּי", "Rabbi, my teacher, master", "noun", "Hebrew rabbi ('my great one / teacher')."),
    (9165, "מַאֲמִין", "believer, believing", "noun", "Hiphil participle of aman ('to believe, trust')."),
    (9166, "אֱמוּנָה", "faith, faithfulness, trust", "noun", "Strong's H530; corresponds to Greek pistis."),
    (9167, "חֶסֶד", "grace, steadfast love, mercy", "noun", "Strong's H2617; corresponds to Greek charis / eleos."),
    (9168, "תְּשׁוּבָה", "repentance, returning", "noun", "From shuv ('to turn back'); corresponds to Greek metanoia."),
    (9169, "גֵּיהִנֹּם", "Gehenna, hell", "proper noun", "Valley of Hinnom (Gehenna)."),
    (9170, "שֵׁדִים", "demons, evil spirits", "noun", "Plural of shed ('demon')."),
    (9171, "מוֹכֵס", "tax collector, publican", "noun", "Tax collector."),
    (9172, "מוֹכְסִים", "tax collectors, publicans", "noun", "Plural of mokes ('tax collector')."),
    (9173, "הֵן", "behold, lo, indeed", "particle", "Hebrew particle of emphasis."),
    (9174, "אֲבָל", "but, however, truly", "conjunction", "Adversative conjunction."),
    (9175, "אֵין", "there is not, without", "particle", "Particle of negation (Strong's H369)."),
    (9176, "יֵשׁ", "there is, exists", "particle", "Particle of existence (Strong's H3426)."),
    (9177, "שֶׁל", "of, belonging to", "preposition", "Possessive particle."),
    (9178, "כָּךְ", "so, thus", "adverb", "Adverb 'thus, so'."),
    (9179, "כְּמוֹ", "like, as", "preposition", "Preposition 'like, as' (Strong's H3644)."),
    (9180, "אֵצֶל", "beside, near, at", "preposition", "Preposition (Strong's H681)."),
    (9181, "יְרוּשָׁלַיִם", "Jerusalem", "proper noun", "Strong's H3389 (plene spelling ירושלים)."),
    (9182, "טִימוֹתִיּוֹס", "Timothy", "proper noun", "Timothy, companion of Paul."),
    (9183, "פֶסְטוֹס", "Festus (Porcius Festus)", "proper noun", "Roman procurator of Judea."),
    (9184, "אַגְרִפַּס", "Agrippa (Herod Agrippa)", "proper noun", "King Herod Agrippa."),
    (9185, "רְשׁוּת", "authority, power, permission", "noun", "Mishnaic/NT Hebrew reshut; corresponds to Greek exousia."),
    (9186, "מִילָה", "circumcision", "noun", "Hebrew milah; corresponds to Greek peritomē."),
    (9187, "רָאוּי", "worthy, fitting, proper", "adjective", "Passive participle of ra'ah; corresponds to Greek axios."),
    (9188, "יָדִיד", "beloved, dear friend", "adjective", "Strong's H3039 ('beloved')."),
    (9189, "חָבִיב", "beloved, dear", "adjective", "Mishnaic Hebrew chaviv ('beloved')."),
    (9190, "קִבֵּל", "to receive, accept", "verb", "Piel of qaval (Strong's H6901)."),
    (9191, "כְּנֵסִיָּה", "church, assembly, congregation", "noun", "Hebrew kenesiyyah; corresponds to Greek ekklēsia."),
    (9192, "חַיָּב", "guilty, obligated, debtor", "adjective", "Mishnaic Hebrew chayyav ('liable, guilty, owing')."),
    (9193, "חוֹלֶה", "sick, ill person", "adjective", "Participle of chalah ('to be weak, sick')."),
    (9194, "גּוּף", "body", "noun", "Hebrew guf (Strong's H1480); corresponds to Greek sōma."),
    (9195, "אֵבָר", "limb, member (of body)", "noun", "Mishnaic Hebrew evar; corresponds to Greek melos."),
    (9196, "צָרִיךְ", "necessary, needing, must", "adjective", "Mishnaic Hebrew tzarikh ('in need of')."),
    (9197, "דִּינָר", "denarius (silver coin)", "noun", "Roman silver coin (a day's wage)."),
    (9198, "נִסָּיוֹן", "temptation, trial, testing", "noun", "From nasah ('to test'); corresponds to Greek peirasmos."),
    (9199, "תְּחִיָּה", "resurrection, revival, life", "noun", "From chayah ('to live'); corresponds to Greek anastasis."),
    (9200, "מָסַר", "to hand over, deliver, betray", "verb", "Strong's H4560; corresponds to Greek paradidōmi."),
    (9201, "סָלַח", "to forgive, pardon", "verb", "Strong's H5545; corresponds to Greek aphiēmi."),
    (9202, "פֵּלִיקְס", "Felix (Antonius Felix)", "proper noun", "Roman procurator of Judea."),
    (9203, "סִילָא", "Silas (Silvanus)", "proper noun", "Companion of Paul."),
    (9204, "אַפּוֹלוֹס", "Apollos", "proper noun", "Alexandrian Jewish believer and teacher."),
    (9205, "תִּקְוָה", "hope, expectation", "noun", "Strong's H8615; corresponds to Greek elpis."),
    (9206, "עוֹלָם", "world, age, eternity", "noun", "Strong's H5769; corresponds to Greek aiōn / kosmos."),
    (9207, "שְׁלִיחוּת", "apostleship, mission", "noun", "From shalach ('to send')."),
    (9208, "מַעֲשֶׂה", "work, deed, act", "noun", "Strong's H4639; corresponds to Greek ergon."),
    (9209, "חֶשְׁבּוֹן", "account, reckoning", "noun", "Strong's H2808; corresponds to Greek logos ('account')."),
    (9210, "הִתְפַּלֵּל", "to pray", "verb", "Hithpael of palal (Strong's H6419)."),
    (9211, "הִגִּיעַ", "to reach, arrive, draw near", "verb", "Hiphil of naga (Strong's H5060)."),
    (9212, "דָּאַג", "to be anxious, worry", "verb", "Strong's H1672 ('to be anxious')."),
    (9213, "אֵיזוֹ", "which? what? (fem.)", "interrogative", "Mishnaic Hebrew interrogative pronoun."),
    (9214, "אֵיזֶה", "which? what? (masc.)", "interrogative", "Mishnaic Hebrew interrogative pronoun."),
    (9215, "הִנְּכֶם", "behold you (pl.)", "particle", "Hinnen + 2mp suffix."),
]

# Prefixes we can safely strip in Hebrew (consonant -> chip label)
HEB_PREFIXES = [
    ("וה", "conj. + art."),
    ("וב", "conj. + prep."),
    ("ול", "conj. + prep."),
    ("וכ", "conj. + prep."),
    ("ומ", "conj. + prep."),
    ("וש", "conj. + rel."),
    ("בה", "prep. + art."),
    ("לה", "prep. + art."),
    ("כה", "prep. + art."),
    ("מה", "prep. + art."),
    ("שה", "rel. + art."),
    ("ו", "conj."),
    ("ה", "art."),
    ("ב", "prep."),
    ("ל", "prep."),
    ("כ", "prep."),
    ("מ", "prep."),
    ("ש", "rel."),
]

# OSIS book ID -> (books.json id, book name)
NT_BOOK_MAP = {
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
    "1Pet": ("1Pet", "1 Peter"),
    "2Pet": ("2Pet", "2 Peter"),
    "1John": ("1John", "1 John"),
    "2John": ("2John", "2 John"),
    "3John": ("3John", "3 John"),
    "Jude": ("Jude", "Jude"),
    "Rev": ("Rev", "Revelation"),
}


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def build_oshb_lookup(idx, lex):
    """Build vocalized & consonantal surface -> (lid, morph) tables from our 305k OSHB OT words."""
    vow_votes = defaultdict(Counter)
    cons_votes = defaultdict(Counter)

    for c in idx["chapters"]:
        if c["book"] in NT_BOOK_MAP:
            continue
        p = os.path.join(HEB_DIR, c["book"], f"{c['ch']}.json")
        if not os.path.exists(p):
            continue
        d = json.load(open(p, "r", encoding="utf-8"))
        for v in d["verses"]:
            for surf, lid, morph in v[1]:
                nv = norm_vow(surf)
                nc = norm_cons(surf)
                if nv:
                    vow_votes[nv][(lid, morph)] += 1
                if nc:
                    cons_votes[nc][(lid, morph)] += 1

    # Also seed from Strong's lex headwords directly
    for k, entry in lex.items():
        lid = int(k)
        hw = entry[0]
        pos = entry[2]
        nv = norm_vow(hw)
        nc = norm_cons(hw)
        if nv and nv not in vow_votes:
            vow_votes[nv][(lid, pos)] += 1
        if nc and nc not in cons_votes:
            cons_votes[nc][(lid, pos)] += 1

    vow_map = {k: cnt.most_common(1)[0][0] for k, cnt in vow_votes.items()}
    cons_map = {k: cnt.most_common(1)[0][0] for k, cnt in cons_votes.items()}
    print(f"Built OSHB lookup: {len(vow_map)} vocalized forms, {len(cons_map)} consonantal forms.")
    return vow_map, cons_map


def tokenize_hebrew_verse(text):
    """Split verse into tokens on whitespace and maqqef (keeping maqqef on the first part)."""
    tokens = []
    for raw in text.strip().split():
        if "־" in raw:
            parts = raw.split("־")
            for i, p in enumerate(parts):
                if not p:
                    continue
                tokens.append(p + "־" if i < len(parts) - 1 else p)
        else:
            tokens.append(raw)
    return tokens


def main():
    assert os.path.basename(HEB_DIR) == "hebrew", "Must write to data/hebrew, NEVER data/heb!"
    idx = json.load(open(os.path.join(HEB_DIR, "index.json"), "r", encoding="utf-8"))
    lex = json.load(open(os.path.join(HEB_DIR, "lex.json"), "r", encoding="utf-8"))

    # Add curated NT glossary to lex
    nt_vow = {}
    nt_cons = {}
    for lid, hw, gl, pos, note in NT_GLOSSARY:
        lex[str(lid)] = [hw, gl, pos, note]
        nt_vow[norm_vow(hw)] = (lid, pos)
        nt_cons[norm_cons(hw)] = (lid, pos)

    # Honest fallback entry for any rare Rabbinic/loanword not in OSHB or NT glossary
    HONEST_FALLBACK_ID = 9999
    lex[str(HONEST_FALLBACK_ID)] = [
        "Hebrew NT",
        "Delitzsch Hebrew NT form (tap STEP Bible or Wiktionary below)",
        "word",
        "Franz Delitzsch 1885 Hebrew New Testament.",
    ]

    vow_map, cons_map = build_oshb_lookup(idx, lex)

    def match_stem(stem):
        if stem in nt_cons:
            return nt_cons[stem]
        if stem in cons_map:
            return cons_map[stem]
        suffixes = [
            ("יהם", "+ suf. 3mp"), ("יהן", "+ suf. 3fp"), ("יכם", "+ suf. 2mp"), ("יכן", "+ suf. 2fp"),
            ("ינו", "+ suf. 1cp"), ("יו", "+ suf. 3ms"), ("כם", "+ suf. 2mp"), ("כן", "+ suf. 2fp"),
            ("הם", "+ suf. 3mp"), ("הן", "+ suf. 3fp"), ("נו", "+ suf. 1cp"), ("ים", "pl."),
            ("ות", "f. pl."), ("ת", "f./cs."), ("ו", "+ suf. 3ms"), ("ה", "f./suf."), ("י", "pl./1cs"), ("ך", "+ suf. 2s"),
        ]
        for suf, slab in suffixes:
            if stem.endswith(suf) and len(stem) - len(suf) >= 2:
                base = stem[:-len(suf)]
                for cand in (base, base + "ה", base + "ת"):
                    if cand in nt_cons:
                        lid, m = nt_cons[cand]
                        return lid, f"{m} {slab}".strip()
                    if cand in cons_map:
                        lid, m = cons_map[cand]
                        return lid, f"{m} {slab}".strip()
        return None

    def lookup_word(surf):
        nv = norm_vow(surf)
        nc = norm_cons(surf)
        if not nc:
            return HONEST_FALLBACK_ID, ""
        # 1. Curated NT glossary exact match
        if nv in nt_vow:
            return nt_vow[nv]
        if nc in nt_cons:
            return nt_cons[nc]
        # 2. Exact vocalized OSHB match
        if nv in vow_map:
            return vow_map[nv]
        # 3. Exact consonantal OSHB match
        if nc in cons_map:
            return cons_map[nc]
        # 4. Stem/suffix match on full word
        hit = match_stem(nc)
        if hit:
            return hit
        # 5. Strip Hebrew inseparable prefixes and match stem/suffix
        for pref, plabel in HEB_PREFIXES:
            if nc.startswith(pref) and len(nc) - len(pref) >= 2:
                stem = nc[len(pref):]
                hit = match_stem(stem)
                if hit:
                    lid, m = hit
                    return lid, f"{plabel} {m}".strip()
        return HONEST_FALLBACK_ID, "NT Heb."

    # Parse Delitzsch OSIS XML
    tree = ET.parse(DELITZSCH_OSIS)
    root = tree.getroot()

    nt_chapters = []
    matched_toks = 0
    fallback_toks = 0
    total_verses = 0

    for book_div in root.findall(".//o:div[@type='book']", OSIS_NS):
        osis_b = book_div.get("osisID", "")
        if osis_b not in NT_BOOK_MAP:
            continue
        t_book, book_name = NT_BOOK_MAP[osis_b]
        out_dir = os.path.join(HEB_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)

        for ch_el in book_div.findall("o:chapter", OSIS_NS):
            ch_num = int(ch_el.get("osisID", "0").split(".")[-1])
            eng_map = load_english_verses(t_book, ch_num)
            verses = []

            for v_el in ch_el.findall("o:verse", OSIS_NS):
                v_num = int(v_el.get("osisID", "0").split(".")[-1])
                v_text = "".join(v_el.itertext()).strip()
                if not v_text:
                    continue
                words = []
                for tok in tokenize_hebrew_verse(v_text):
                    lid, morph = lookup_word(tok)
                    if lid == HONEST_FALLBACK_ID:
                        fallback_toks += 1
                    else:
                        matched_toks += 1
                    words.append([tok, lid, morph])
                eng = eng_map.get(str(v_num), "")
                verses.append([v_num, words, eng])
                total_verses += 1

            ch_obj = {
                "book": t_book,
                "ch": str(ch_num),
                "title": f"{book_name} {ch_num}",
                "sub": f"{book_name} {ch_num} (Delitzsch Hebrew NT)",
                "note": "Franz Delitzsch’s classic vocalized Hebrew New Testament (1885), matched against the Open Scriptures Hebrew Bible (OSHB) & Strong’s Hebrew Dictionary.",
                "verses": verses,
            }
            with open(os.path.join(out_dir, f"{ch_num}.json"), "w", encoding="utf-8") as f:
                json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
            nt_chapters.append({
                "key": f"{t_book}/{ch_num}",
                "book": t_book,
                "ch": str(ch_num),
                "title": f"{book_name} {ch_num}",
                "sub": f"{book_name} {ch_num} (Delitzsch Hebrew NT)",
            })

    # Merge OT + NT chapters in canonical books.json order
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}

    ot_chapters = [c for c in idx["chapters"] if c["book"] not in NT_BOOK_MAP]
    all_chapters = ot_chapters + nt_chapters
    all_chapters.sort(key=lambda c: (book_rank.get(c["book"], 999), int(c["ch"]) if str(c["ch"]).isdigit() else 999))
    idx["chapters"] = all_chapters
    idx["name"] = "Biblical Hebrew (OT WLC + NT Delitzsch)"

    with open(os.path.join(HEB_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(HEB_DIR, "lex.json"), "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    total_toks = matched_toks + fallback_toks
    pct = 100.0 * matched_toks / total_toks if total_toks else 0.0
    print("DONE Delitzsch Hebrew NT:")
    print(f"  NT Chapters written: {len(nt_chapters)} ({total_verses} verses)")
    print(f"  NT Tokens:           {total_toks} (OSHB/Strong's matched: {matched_toks} = {pct:.1f}%, honest fallback: {fallback_toks})")
    print(f"  Total Hebrew pack:   {len(all_chapters)} chapters (OT + NT), {len(lex)} lemmas")


if __name__ == "__main__":
    main()
