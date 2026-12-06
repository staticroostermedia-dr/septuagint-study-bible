#!/usr/bin/env python3
"""
Stage 1: Import all 16 scholar-tagged chapters of the Old English West Saxon
Gospel of Mark from syntacticus-treebank-data (ISWOC wscp.xml) with
Bosworth-Toller (oe_bt.csv) glosses, preserving all existing hand-crafted
Old English chapters and rich lexicon entries.
"""
import csv
import html
import json
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
ANG_DIR = os.path.join(DATA_DIR, "ang")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
WSCP_XML = os.path.join(SCRATCH, "syntacticus", "iswoc", "wscp.xml")
BT_CSV = os.path.join(SCRATCH, "oedict", "oe_bt.csv")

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


def norm_oe(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFD", s.lower().strip())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = s.replace("ð", "þ").replace("æ", "ae").replace("ǣ", "ae")
    s = re.sub(r"[^a-zþ]", "", s)
    return s


def decode_proiel_morph(pos, m):
    """Decode PROIEL 10-char morphology tag into clean readable chips."""
    parts = []
    if not m or len(m) < 10:
        return POS_MAP.get(pos, "")
    person, number, tense, mood, voice, gender, case, degree, strength, infl = list(m[:10])
    # Verb forms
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


GRAM_ITALIC_RE = re.compile(
    r"^(?:m|f|n|pl|sg|adj|adv|prep|conj|pron|interj|num|p|v|wk|st|irreg|imp|gen|dat|acc|nom|instr|comp|sup|indecl|"
    r"lat|goth|o\.h\.g|o\.s|o\.fris|icel|ger|dan|swed|du|grk|cf|vide|see|or|and|also|with|w|in|of|to|a|the|"
    r"i|ii|iii|iv|v|vi|1|2|3|4|5|def|indef|refl|rel|dem|interr|pers|poss|part|pres|pret|past|pp|inf|subj|opt|"
    r"masc|fem|neut|sing|plur|decl|str|weak|anom|impers|trans|intrans|act|pass|absol|fig|lit|poet|prov|dial)\.?$",
    re.I,
)


def clean_bt_def(raw_html):
    """Extract a concise, clean English gloss from Bosworth-Toller <I>...</I> tags."""
    text = html.unescape(raw_html)
    # Cut before citation separator ":--" or "DER."
    head = re.split(r":--|\bDER\.", text, maxsplit=1)[0]
    # Remove headword bold prefix
    head = re.sub(r"^<B>.*?</B>\s*,?\s*", "", head, flags=re.I)

    # Bosworth-Toller puts English glosses inside <I>...</I>!
    italics = re.findall(r"<I>(.*?)</I>", head, flags=re.I | re.S)
    good = []
    for it in italics:
        c = re.sub(r"<[^>]+>", "", it)
        c = re.sub(r"\s+", " ", c).strip(" .,:;-()[]")
        if not c or len(c) < 2:
            continue
        # Skip pure grammar labels like "m.", "f.", "adj.", "v. a.", "prep. dat."
        tokens = [t.strip(".,;:") for t in c.split() if t.strip(".,;:")]
        if tokens and all(GRAM_ITALIC_RE.match(t) for t in tokens):
            continue
        # Strip leading grammar abbreviations from mixed italic spans like "m. A book" or "v. To send"
        c = re.sub(
            r"^(?:(?:indecl|m|f|n|pl|sg|adj|adv|prep|conj|pron|interj|num|p|v|wk|st|irreg|imp|gen|dat|acc|nom|instr|comp|sup|w|with|a|n|act|neut|trans|intrans)\.?[\s,;:/-]+)+",
            "",
            c,
            flags=re.I,
        ).strip(" .,:;-")
        if not c or len(c) < 2:
            continue
        # Skip cross-references like "v. seon"
        if re.match(r"^(?:v\.|vide|cf\.|see)\s", c, re.I):
            continue
        good.append(c)
        if len("; ".join(good)) >= 55 or len(good) >= 2:
            break

    gloss = "; ".join(good)
    if not gloss:
        # Fallback: strip tags and grammar prefix
        plain = re.sub(r"<[^>]+>", " ", head)
        plain = re.sub(r"\s+", " ", plain).strip()
        plain = re.sub(r"^[-a-zæþðáéíóúýǽǣ,\s]+;\s*", "", plain, flags=re.I)
        plain = re.sub(
            r"^(?:(?:indecl|m|f|n|pl|sg|adj|adv|prep|conj|pron|interj|num|p|v|wk|st|irreg|imp|gen|dat|acc|nom|instr|comp|sup|w|with|I|II|III)\.?[\s,;:/()-]*)+",
            "",
            plain,
            flags=re.I,
        )
        gloss = plain.split(";")[0].strip(" .,:;-")

    gloss = re.sub(r"\[.*?\]", "", gloss).strip(" .,:;-")
    gloss = re.sub(r"\s+", " ", gloss)
    if len(gloss) > 85:
        gloss = gloss[:82].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    return gloss


def load_bt_dict():
    """Load Bosworth-Toller CSV into normalized headword -> gloss dict."""
    bt = {}
    with open(BT_CSV, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            parts = line.rstrip("\n").split("@")
            if len(parts) < 2:
                continue
            hw, defn = parts[0].strip(), parts[1].strip()
            # Skip prefix/suffix entries
            if hw.startswith("-") or hw.endswith("-"):
                continue
            gloss = clean_bt_def(defn)
            if not gloss or len(gloss) < 2:
                continue
            k = norm_oe(hw)
            if k and k not in bt:
                bt[k] = (hw, gloss)
            if len(parts) >= 3:
                for var in parts[2].split(","):
                    var = var.strip()
                    if not var or var.startswith("-") or var.endswith("-"):
                        continue
                    vk = norm_oe(var)
                    if vk and vk not in bt:
                        bt[vk] = (hw, gloss)
    return bt


# Curated clean glosses for frequent biblical proper names & West Saxon words
# where Bosworth-Toller might have cross-references or spelling variants
EXTRA_GLOSSES = {
    "iesus": ("Iesus / Hǣlend", "Jesus, the Savior"),
    "haelend": ("Hǣlend", "Savior, Jesus"),
    "crist": ("Crīst", "Christ, the Anointed One"),
    "petrus": ("Petrus", "Peter"),
    "simon": ("Simon", "Simon"),
    "iohann": ("Iohannes", "John"),
    "iohannes": ("Iohannes", "John"),
    "iacob": ("Iacob", "James, Jacob"),
    "iacobus": ("Iacobus", "James, Jacob"),
    "andreas": ("Andreas", "Andrew"),
    "pilatus": ("Pilatus", "Pilate"),
    "herodes": ("Herodes", "Herod"),
    "galilea": ("Galilea", "Galilee"),
    "hierusalem": ("Hierusalem", "Jerusalem"),
    "ierusalem": ("Ierusalem", "Jerusalem"),
    "iudea": ("Iudea", "Judea"),
    "iudeas": ("Iudeas", "Jews, Judeans"),
    "pharisei": ("Pharisei", "Pharisees"),
    "phariseus": ("Phariseus", "Pharisee"),
    "saducei": ("Saducei", "Sadducees"),
    "satanas": ("Satanas", "Satan"),
    "moses": ("Moses", "Moses"),
    "moyses": ("Moyses", "Moses"),
    "elias": ("Elias", "Elijah"),
    "dauid": ("Dauid", "David"),
    "isaia": ("Isaias", "Isaiah"),
    "isaias": ("Isaias", "Isaiah"),
    "nazareth": ("Nazareth", "Nazareth"),
    "nazarenisc": ("Nazarenisc", "Nazarene, of Nazareth"),
    "cafarnaum": ("Cafarnaum", "Capernaum"),
    "capharnaum": ("Capharnaum", "Capernaum"),
    "iordan": ("Iordan", "Jordan"),
    "iordanis": ("Iordanis", "Jordan"),
    "maria": ("Maria", "Mary"),
    "magdalenisc": ("Magdalenisc", "Magdalene"),
    "barabbas": ("Barabbas", "Barabbas"),
    "barrabbas": ("Barrabbas", "Barabbas"),
    "caesar": ("Caesar", "Caesar"),
    "casere": ("Cāsere", "Caesar, emperor"),
    "leui": ("Leui", "Levi"),
    "iudas": ("Iudas", "Judas"),
    "philippus": ("Philippus", "Philip"),
    "bartholomeus": ("Bartholomeus", "Bartholomew"),
    "matheus": ("Matheus", "Matthew"),
    "thomas": ("Thomas", "Thomas"),
    "thaddeus": ("Thaddeus", "Thaddaeus"),
    "cananeus": ("Cananeus", "Canaanite"),
    "scarioth": ("Scarioth", "Iscariot"),
    "iscarioth": ("Iscarioth", "Iscariot"),
    "herodias": ("Herodias", "Herodias"),
    "bethsaida": ("Bethsaida", "Bethsaida"),
    "bethania": ("Bethania", "Bethany"),
    "iericho": ("Iericho", "Jericho"),
    "tyrus": ("Tyrus", "Tyre"),
    "sidon": ("Sidon", "Sidon"),
    "decapolis": ("Decapolis", "Decapolis"),
    "sabbatus": ("sabbatus", "Sabbath"),
    "sabbat": ("sabbat", "Sabbath"),
    "synagoga": ("synagoga", "synagogue"),
    "centurio": ("centurio", "centurion"),
    "legio": ("legio", "legion"),
    "beelzebub": ("Beelzebub", "Beelzebub"),
    "abraham": ("Abraham", "Abraham"),
    "isaac": ("Isaac", "Isaac"),
    "abiatar": ("Abiatar", "Abiathar"),
    "salome": ("Salome", "Salome"),
    "ioseph": ("Ioseph", "Joseph"),
    "arimathia": ("Arimathia", "Arimathea"),
    "golgotha": ("Golgotha", "Golgotha"),
    "gethsemani": ("Gethsemani", "Gethsemane"),
    "oliueti": ("Oliueti", "Mount of Olives"),
    "cyrenisc": ("Cyrenisc", "Cyrenian"),
    "alexander": ("Alexander", "Alexander"),
    "rufus": ("Rufus", "Rufus"),
    "bartimeus": ("Bartimeus", "Bartimaeus"),
    "timeus": ("Timeus", "Timaeus"),
    "iairus": ("Iairus", "Jairus"),
    "zebedeus": ("Zebedeus", "Zebedee"),
    "alpheus": ("Alpheus", "Alphaeus"),
    "boanerges": ("Boanerges", "Boanerges"),
    "talitha": ("Talitha", "Talitha (little girl)"),
    "cumi": ("Cumi", "arise!"),
    "effeta": ("Effeta", "Ephphatha (be opened)"),
    "corban": ("Corban", "Corban (offering)"),
    "abba": ("Abba", "Abba (Father)"),
    "eloi": ("Eloi", "Eloi (my God)"),
    "lama": ("lama", "why"),
    "sabacthani": ("sabacthani", "have you forsaken me"),
    "osanna": ("Osanna", "Hosanna"),
    "rabbi": ("Rabbi", "Rabbi, teacher"),
    "rabboni": ("Rabboni", "Rabboni, master"),
    "pascha": ("Pascha", "Passover"),
    "eastron": ("Ēastron", "Passover, Easter"),
    "apostol": ("apostol", "apostle"),
    "discipul": ("discipul", "disciple"),
    "leorningcniht": ("leorningcniht", "disciple, learner"),
    "bocere": ("bōcere", "scribe, scholar"),
    "sacerd": ("sācerd", "priest"),
    "ealdorsacerd": ("ealdorsācerd", "chief priest"),
    "heahsacred": ("hēahsācerd", "high priest"),
    "heahsacerd": ("hēahsācerd", "high priest"),
    "witega": ("wītega", "prophet"),
    "engel": ("engel", "angel, messenger"),
    "deofol": ("dēofol", "devil, demon"),
    "deofolseoc": ("dēofolsēoc", "demon-possessed"),
    "gast": ("gāst", "spirit, ghost"),
    "godspel": ("godspel", "gospel, good news"),
    "heofon": ("heofon", "heaven, sky"),
    "rice": ("rīce", "kingdom, realm"),
    "sunu": ("sunu", "son"),
    "dohtor": ("dohtor", "daughter"),
    "modor": ("mōdor", "mother"),
    "broþor": ("brōþor", "brother"),
    "sweostor": ("sweostor", "sister"),
    "cwethan": ("cweþan", "to say, speak"),
    "cweþan": ("cweþan", "to say, speak"),
    "secgan": ("secgan", "to say, tell"),
    "andswarian": ("andswarian", "to answer"),
    "andwyrdan": ("andwyrdan", "to answer"),
    "þa": ("þā", "then, when; those"),
    "þe": ("þe", "who, which, that"),
    "se": ("sē", "the, that, he"),
    "seo": ("sēo", "the, that, she"),
    "þaet": ("þæt", "that, the, which"),
    "he": ("hē", "he"),
    "hit": ("hit", "it"),
    "hi": ("hī", "they, them"),
    "ic": ("ic", "I"),
    "þu": ("þū", "thou, you (sg.)"),
    "we": ("wē", "we"),
    "ge": ("gē", "ye, you (pl.)"),
    "min": ("mīn", "my, mine"),
    "þin": ("þīn", "thy, your (sg.)"),
    "ure": ("ūre", "our"),
    "eower": ("ēower", "your (pl.)"),
    "his": ("his", "his, its"),
    "hire": ("hire", "her"),
    "hira": ("hira", "their"),
    "heora": ("heora", "their"),
    "and": ("and", "and"),
    "ac": ("ac", "but"),
    "ne": ("ne", "not, nor"),
    "na": ("nā", "no, not, never"),
    "naht": ("nāht", "nothing, not"),
    "soþlice": ("sōþlīce", "truly, verily, indeed"),
    "witodlice": ("witodlīce", "truly, indeed, certainly"),
    "eac": ("ēac", "also, likewise"),
    "eft": ("eft", "again, afterward"),
    "sona": ("sōna", "immediately, straightway"),
    "þaer": ("þǣr", "there, where"),
    "her": ("hēr", "here"),
    "nu": ("nū", "now"),
    "swa": ("swā", "so, as, thus"),
    "gif": ("gif", "if"),
    "forþam": ("forþām", "because, therefore, for"),
    "forþon": ("forþon", "because, therefore, for"),
    "oþ": ("oþ", "until, unto"),
    "oþþe": ("oþþe", "or"),
    "on": ("on", "in, on, into"),
    "to": ("tō", "to, toward, for"),
    "of": ("of", "of, from, out of"),
    "mid": ("mid", "with, among"),
    "fram": ("fram", "from, by"),
    "be": ("be", "by, about, concerning"),
    "bi": ("bī", "by, near"),
    "wiþ": ("wiþ", "against, toward, with"),
    "ofer": ("ofer", "over, above, across"),
    "under": ("under", "under, beneath"),
    "beforan": ("beforan", "before, in front of"),
    "aefter": ("æfter", "after, according to"),
    "þurh": ("þurh", "through, by means of"),
    "betwux": ("betwux", "between, among"),
    "ymbe": ("ymbe", "about, around"),
    "butan": ("būtan", "without, except, outside"),
    "innan": ("innan", "within, inside"),
    "utan": ("ūtan", "outside, without"),
    "up": ("up", "up"),
    "ut": ("ūt", "out"),
    "in": ("in", "in, into"),
    "wesan": ("wesan / bēon", "to be"),
    "beon": ("bēon / wesan", "to be"),
    "habban": ("habban", "to have"),
    "nabban": ("nabban", "not to have"),
    "willan": ("willan", "to will, wish, want"),
    "nyllan": ("nyllan", "to be unwilling, not want"),
    "magan": ("magan", "to be able, can, may"),
    "sculan": ("sculan", "shall, must, ought"),
    "motan": ("mōtan", "may, be allowed, must"),
    "cunnan": ("cunnan", "to know, know how, can"),
    "witan": ("witan", "to know"),
    "nytan": ("nytan", "not to know"),
    "gan": ("gān", "to go, walk"),
    "cuman": ("cuman", "to come"),
    "don": ("dōn", "to do, make"),
    "seon": ("sēon", "to see"),
    "geseon": ("gesēon", "to see, behold"),
    "hyran": ("hȳran", "to hear, obey"),
    "gehyran": ("gehȳran", "to hear, listen"),
    "niman": ("niman", "to take, seize"),
    "geniman": ("geniman", "to take, receive"),
    "sellan": ("sellan", "to give, hand over, betray"),
    "syllan": ("syllan", "to give, hand over, betray"),
    "gyfan": ("gyfan", "to give"),
    "forgyfan": ("forgyfan", "to forgive, grant"),
    "lufian": ("lufian", "to love"),
    "gelyfan": ("gelȳfan", "to believe, trust"),
    "fyligan": ("fyligan", "to follow"),
    "folgian": ("folgian", "to follow"),
    "biddan": ("biddan", "to ask, pray, entreat"),
    "halian": ("hǣlan", "to heal, save"),
    "haelan": ("hǣlan", "to heal, save"),
    "gehaelan": ("gehǣlan", "to heal, save"),
    "laeran": ("lǣran", "to teach"),
    "bodian": ("bodian", "to preach, proclaim"),
    "fullian": ("fullian", "to baptize"),
    "awritan": ("āwrītan", "to write"),
    "writan": ("wrītan", "to write"),
    "arisan": ("ārīsan", "to arise, rise up"),
    "standan": ("standan", "to stand"),
    "sittan": ("sittan", "to sit"),
    "licgan": ("licgan", "to lie, recline"),
    "etan": ("etan", "to eat"),
    "drincan": ("drincan", "to drink"),
    "slapan": ("slǣpan", "to sleep"),
    "wacian": ("wacian", "to watch, stay awake"),
    "sweltan": ("sweltan", "to die"),
    "ofslean": ("ofslēan", "to slay, kill"),
    "ahohon": ("āhōn", "to hang, crucify"),
    "ahon": ("āhōn", "to hang, crucify"),
    "sendan": ("sendan", "to send"),
    "bringan": ("bringan", "to bring"),
    "beran": ("beran", "to bear, carry"),
    "findan": ("findan", "to find"),
    "secan": ("sēcan", "to seek, look for"),
    "clypian": ("clypian", "to call, cry out"),
    "sprecan": ("sprecan", "to speak"),
    "axian": ("āxian", "to ask"),
    "acsian": ("ācsian", "to ask"),
    "frignan": ("frignan", "to ask, inquire"),
    "ondraedan": ("ondrǣdan", "to fear, dread"),
    "wundrian": ("wundrian", "to wonder, marvel"),
    "blissian": ("blissian", "to rejoice"),
    "wepan": ("wēpan", "to weep"),
    "eall": ("eall", "all, every, whole"),
    "micel": ("micel", "great, much, large"),
    "lytel": ("lȳtel", "little, small"),
    "god": ("gōd / God", "good; God"),
    "yfel": ("yfel", "evil, bad"),
    "halig": ("hālig", "holy"),
    "niwe": ("nīwe", "new"),
    "eald": ("eald", "old"),
    "soþ": ("sōþ", "true, truth"),
    "an": ("ān", "one, a certain, alone"),
    "twegen": ("twēgen", "two"),
    "þry": ("þrȳ", "three"),
    "feower": ("fēower", "four"),
    "fif": ("fīf", "five"),
    "syx": ("syx", "six"),
    "seofon": ("seofon", "seven"),
    "twelf": ("twelf", "twelve"),
    "mann": ("mann", "man, person, human"),
    "man": ("man", "man, person; one (indef.)"),
    "wif": ("wīf", "woman, wife"),
    "cild": ("cild", "child"),
    "folc": ("folc", "people, crowd, nation"),
    "menigu": ("menigu", "multitude, crowd"),
    "word": ("word", "word, saying"),
    "nama": ("nama", "name"),
    "daeg": ("dæg", "day"),
    "niht": ("niht", "night"),
    "tid": ("tīd", "time, hour"),
    "hus": ("hūs", "house"),
    "tempel": ("tempel", "temple"),
    "ceaster": ("ceaster", "city, town"),
    "burh": ("burh", "city, fortress, town"),
    "land": ("land", "land, country"),
    "eorþe": ("eorþe", "earth, ground"),
    "sae": ("sǣ", "sea, lake"),
    "waeter": ("wæter", "water"),
    "scip": ("scip", "ship, boat"),
    "weg": ("weg", "way, road, path"),
    "munt": ("munt", "mountain, hill"),
    "hlaf": ("hlāf", "bread, loaf"),
    "fisc": ("fisc", "fish"),
    "win": ("wīn", "wine"),
    "blod": ("blōd", "blood"),
    "lichama": ("līchama", "body"),
    "heafod": ("hēafod", "head"),
    "eage": ("ēage", "eye"),
    "eare": ("ēare", "ear"),
    "hand": ("hand", "hand"),
    "fot": ("fōt", "foot"),
    "heorte": ("heorte", "heart"),
    "sawol": ("sāwol", "soul, life"),
    "lif": ("līf", "life"),
    "deaþ": ("dēaþ", "death"),
    "synn": ("synn", "sin"),
    "geleafa": ("gelēafa", "faith, belief"),
    "sib": ("sibb", "peace"),
    "sibb": ("sibb", "peace"),
    "miht": ("miht", "power, might"),
    "anweald": ("anweald", "authority, power"),
    "tacn": ("tācn", "sign, token, miracle"),
    "bigspel": ("bīgspel", "parable, proverb"),
    "cyning": ("cyning", "king"),
    "dryhten": ("Dryhten", "Lord"),
    "hlaford": ("hlāford", "lord, master"),
    "þeow": ("þēow", "servant, slave"),
    "reaf": ("rēaf", "garment, cloak, robe"),
    "stan": ("stān", "stone, rock"),
    "treow": ("trēow", "tree, wood"),
    "fyr": ("fȳr", "fire"),
    "leoht": ("lēoht", "light"),
    "þeostru": ("þēostru", "darkness"),
    "wind": ("wind", "wind"),
    "scur": ("scūr", "storm, shower"),
    # Homograph disambiguation & Mark-specific vocabulary
    "boc": ("bōc", "book, scripture"),
    "stefn": ("stefn", "voice, sound"),
    "syn": ("synn", "sin"),
    "siþ": ("sīþ", "path, way, journey"),
    "eal": ("eall", "all, every, whole"),
    "feran": ("fēran", "to go, travel, depart"),
    "gefullian": ("gefullian", "to baptize"),
    "andettan": ("andettan", "to confess, acknowledge"),
    "gescrydan": ("gescrȳdan", "to clothe, dress"),
    "olfend": ("olfend", "camel"),
    "forgifness": ("forgifness", "forgiveness, pardon"),
    "utgan": ("ūtgān", "to go out, depart"),
    "þar": ("þǣr", "there, where"),
    "hweþer": ("hwæþer", "whether, which of two"),
    "ofþringan": ("ofþringan", "to press upon, throng, crowd"),
    "upstigan": ("upstīgan", "to ascend, go up"),
    "upcuman": ("upcuman", "to come up, spring up, rise"),
    "him": ("him", "to him, to them"),
    "thalimthacumi": ("Talitha cumi", "Little girl, arise! (Aramaic)"),
    "tunece": ("tunece", "tunic, coat"),
    "wiliga": ("wilige", "basket"),
    "ongeton": ("ongietan", "to perceive, understand, realize"),
    "besmitenum": ("besmītan", "to defile, make unclean"),
    "liccetere": ("līccetere", "hypocrite"),
    "manega": ("manig", "many"),
    "ungleaf": ("ungelēaf", "unbelieving, faithless"),
    "þaere": ("þǣre", "the, that (dat./gen. sg. f.)"),
    "geopenode": ("geopenian", "to open"),
    "nanum": ("nān", "no, none, not any"),
    "geseald": ("gesellan", "to give, deliver, hand over"),
    "þusendum": ("þūsend", "thousand"),
    "heahsacherd": ("hēahsācerd", "high priest"),
    "godes": ("God", "God (gen. sg. Godes)"),
    "onsundran": ("onsundran", "apart, privately, by themselves"),
    "fuller": ("fullere", "fuller, bleacher of cloth"),
    "sprecende": ("sprecan", "to speak"),
    "meahtelic": ("meahtelic", "possible, mighty"),
    "twelfe": ("twelf", "twelve"),
    "minre": ("mīn", "my, mine"),
    "þaem": ("þǣm", "the, that; therefore"),
    "towear": ("tōweard", "coming, future, about to be"),
    "twicene": ("twicene", "crossroads, meeting of two ways"),
    "elþeodignis": ("elþēodigness", "journey abroad, pilgrimage, foreign land"),
    "leofost": ("lēofost", "dearest, most beloved"),
    "earfednume": ("yrfenuma", "heir"),
    "sadducaei": ("Sadducaei", "Sadducees"),
    "wifian": ("wīfian", "to marry, take a wife"),
    "gelufod": ("gelufian", "to love"),
    "gecorenum": ("gecēosan", "to choose, elect"),
    "steorra": ("steorra", "star"),
    "azimorum": ("azymorum", "of Unleavened Bread (Latin/Greek)"),
    "gaesthus": ("gæsthūs", "guest-house, inn, guest room"),
    "tune": ("tūn", "village, town, enclosure"),
    "midlene": ("midlen", "middle, midst"),
    "þignen": ("þīnen", "maidservant, handmaid"),
    "mansliht": ("mansliht", "murder, manslaughter"),
    "werod": ("werod", "company, troop, band of soldiers"),
    "rode": ("rōd", "cross, rood"),
    "heloi": ("Eloi", "My God (Aramaic)"),
    "lema": ("lama", "why (Aramaic)"),
    "sabbattani": ("sabachthani", "have you forsaken me (Aramaic)"),
    "parasceue": ("Parasceve", "Day of Preparation (before Sabbath)"),
    "stane": ("stān", "stone, rock"),
    "upaspringan": ("upāspringan", "to spring up, rise"),
    "naman": ("nama", "name"),
    "utdrifan": ("ūtdrīfan", "to drive out, cast out"),
    "deadbaerlic": ("dēadbǣrlic", "deadly, mortal"),
    "midwyrcan": ("midwyrcan", "to work together with, cooperate"),
    "aefterfylgan": ("æfterfylgan", "to follow after"),
    "hierosolimaware": ("Hierosolimaware", "inhabitants of Jerusalem"),
    "iordane": ("Iordane", "Jordan River"),
}


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    out = {}
    for row in data:
        if len(row) >= 3:
            out[str(row[0])] = row[2]
    return out


def main():
    # 1. Load existing lex & index
    lex = json.load(open(os.path.join(ANG_DIR, "lex.json"), "r", encoding="utf-8"))
    idx = json.load(open(os.path.join(ANG_DIR, "index.json"), "r", encoding="utf-8"))
    bt = load_bt_dict()
    print(f"Loaded {len(lex)} existing OE lemmas, {len(bt)} Bosworth-Toller entries.")

    # Build lookup from existing lex by (norm_headword, pos) and norm_headword
    existing_by_norm_pos = {}
    existing_by_norm = {}
    max_id = max(int(k) for k in lex.keys())
    for k, entry in lex.items():
        lid = int(k)
        hw, gloss, pos = entry[0], entry[1], entry[2]
        for part in hw.split("/"):
            nk = norm_oe(part)
            if nk:
                existing_by_norm_pos.setdefault((nk, pos), lid)
                existing_by_norm.setdefault(nk, lid)

    def get_or_create_lid(lemma_raw, pos_code, form_raw):
        nonlocal max_id
        pos = POS_MAP.get(pos_code, "word")
        # Clean PROIEL lemma suffix like "#1"
        lemma = re.sub(r"#\d+$", "", lemma_raw or form_raw or "").strip()
        nk = norm_oe(lemma)
        if not nk:
            if lemma == "&" or form_raw == "&":
                nk = "and"
                lemma = "and"
            else:
                nk = norm_oe(form_raw)
                lemma = form_raw

        # 1. Exact match in existing rich lex (prefer same POS)
        if (nk, pos) in existing_by_norm_pos:
            return existing_by_norm_pos[(nk, pos)]
        if nk in existing_by_norm and pos not in ("verb", "noun"):
            return existing_by_norm[nk]

        # 2. Check if we already created one for this (nk, pos)
        # (handled because we insert into existing_by_norm_pos below)

        # 3. Lookup gloss: EXTRA_GLOSSES -> existing_by_norm -> Bosworth-Toller -> ge- stripped BT -> proper noun fallback
        hw = lemma
        gloss = ""
        note = "West Saxon Gospels (ISWOC/PROIEL)."

        if nk in EXTRA_GLOSSES:
            hw, gloss = EXTRA_GLOSSES[nk]
        elif nk in existing_by_norm:
            ref = lex[str(existing_by_norm[nk])]
            gloss = ref[1]
            note = ref[3] if len(ref) > 3 else note
        elif nk in bt:
            bt_hw, gloss = bt[nk]
            note = "Bosworth-Toller Anglo-Saxon Dictionary."
        elif nk.startswith("ge") and len(nk) > 4 and nk[2:] in bt:
            bt_hw, gloss = bt[nk[2:]]
            note = f"Bosworth-Toller (root {bt_hw} with ge- prefix)."
        elif nk.startswith("a") and len(nk) > 4 and nk[1:] in bt:
            bt_hw, gloss = bt[nk[1:]]
            note = f"Bosworth-Toller (root {bt_hw} with ā- prefix)."
        elif nk.startswith("be") and len(nk) > 4 and nk[2:] in bt:
            bt_hw, gloss = bt[nk[2:]]
            note = f"Bosworth-Toller (root {bt_hw} with be- prefix)."
        elif nk.startswith("for") and len(nk) > 5 and nk[3:] in bt:
            bt_hw, gloss = bt[nk[3:]]
            note = f"Bosworth-Toller (root {bt_hw} with for- prefix)."
        elif nk.startswith("un") and len(nk) > 4 and nk[2:] in bt:
            bt_hw, gloss = bt[nk[2:]]
            gloss = f"un- / not {gloss}"
            note = f"Bosworth-Toller (negative of {bt_hw})."
        elif pos_code == "Ne":
            gloss = lemma.capitalize() + " (proper name)"
            note = "Biblical proper name in the West Saxon Gospels."
        else:
            # Try y <-> i spelling variation common in Late West Saxon!
            alt = nk.replace("y", "i")
            alt2 = nk.replace("i", "y")
            if alt in bt:
                bt_hw, gloss = bt[alt]
                note = "Bosworth-Toller Anglo-Saxon Dictionary."
            elif alt2 in bt:
                bt_hw, gloss = bt[alt2]
                note = "Bosworth-Toller Anglo-Saxon Dictionary."
            elif alt in EXTRA_GLOSSES:
                hw, gloss = EXTRA_GLOSSES[alt]
            else:
                # Fallback: clean grammatical label so it's never blank
                gloss = f"{lemma} ({pos})"
                note = "West Saxon Gospels (ISWOC/PROIEL corpus)."

        max_id += 1
        lex[str(max_id)] = [hw, gloss, pos, note]
        existing_by_norm_pos[(nk, pos)] = max_id
        existing_by_norm.setdefault(nk, max_id)
        return max_id

    # 2. Parse wscp.xml for all MARK chapters
    tree = ET.parse(WSCP_XML)
    root = tree.getroot()
    # chapters[ch_int][v_int] = list of [surface, lid, morph]
    mark_chapters = defaultdict(lambda: defaultdict(list))
    tok_count = 0
    fallback_lemmas = set()

    for tok in root.findall(".//token"):
        if tok.get("empty-token-sort"):
            continue
        cite = tok.get("citation-part", "")
        if not cite.startswith("MARK "):
            continue
        ref = cite.split()[1]
        if "." not in ref:
            continue
        ch_s, v_s = ref.split(".", 1)
        if not ch_s.isdigit():
            continue
        # Strip any letter suffix on verse like 14a
        v_num = int(re.match(r"\d+", v_s).group(0))
        ch_num = int(ch_s)

        form = tok.get("form", "")
        if not form:
            continue
        pre = tok.get("presentation-before", "")
        post = tok.get("presentation-after", "")
        # Attach punctuation cleanly (excluding spaces)
        surf = (pre.strip() + form + post.strip()).strip()
        lemma = tok.get("lemma", form)
        pos_code = tok.get("part-of-speech", "X-")
        morph_code = tok.get("morphology", "")
        morph_str = decode_proiel_morph(pos_code, morph_code)
        lid = get_or_create_lid(lemma, pos_code, form)
        if lex[str(lid)][1].endswith(f"({lex[str(lid)][2]})"):
            fallback_lemmas.add((lemma, pos_code))
        mark_chapters[ch_num][v_num].append([surf, lid, morph_str])
        tok_count += 1

    # 3. Write all 16 Mark chapters
    os.makedirs(os.path.join(ANG_DIR, "Mark"), exist_ok=True)
    mark_subs = {
        1: "The Gospel of Mark begins — John the Baptist, Jesus’ baptism & Galilean ministry",
        2: "Healing of the paralytic, call of Levi, Lord of the Sabbath",
        3: "The twelve apostles & the kingdom divided",
        4: "Parable of the Sower & calming the storm",
        5: "The Gerasene demoniac & Jairus’s daughter",
        6: "Rejection at Nazareth & feeding the five thousand",
        7: "Tradition of the elders & the Syrophoenician woman",
        8: "Feeding the four thousand & Peter’s confession",
        9: "The Transfiguration & healing the boy",
        10: "Marriage, the rich young man & blind Bartimaeus",
        11: "Triumphal entry into Jerusalem & cleansing the Temple",
        12: "Parable of the tenants & the Greatest Commandment",
        13: "The Olivet Discourse — signs of the end",
        14: "The Last Supper, Gethsemane & Peter’s denial",
        15: "Trial before Pilate, Crucifixion & burial",
        16: "The Resurrection & the Great Commission",
    }

    written_mark = []
    for ch_num in sorted(mark_chapters.keys()):
        eng_map = load_english_verses("Mark", ch_num)
        verses = []
        for v_num in sorted(mark_chapters[ch_num].keys()):
            eng = eng_map.get(str(v_num), "")
            verses.append([v_num, mark_chapters[ch_num][v_num], eng])
        ch_obj = {
            "book": "Mark",
            "ch": str(ch_num),
            "title": f"Mark {ch_num}",
            "sub": mark_subs.get(ch_num, f"West Saxon Gospel of Mark, chapter {ch_num}"),
            "note": "Complete Late West Saxon text (c. 990 AD, Corpus Christi MS 140), morphologically tagged from the ISWOC/PROIEL treebank with Bosworth-Toller glosses.",
            "verses": verses,
        }
        out_path = os.path.join(ANG_DIR, "Mark", f"{ch_num}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(ch_obj, f, ensure_ascii=False, separators=(",", ":"))
        written_mark.append({
            "key": f"Mark/{ch_num}",
            "book": "Mark",
            "ch": str(ch_num),
            "title": f"Mark {ch_num}",
            "sub": mark_subs.get(ch_num, f"Mark {ch_num} (West Saxon)"),
        })

    # 4. Rebuild data/ang/index.json preserving non-Mark chapters in canonical order
    non_mark = [c for c in idx["chapters"] if c["book"] != "Mark"]
    book_order = {"Gen": 1, "Ps": 2, "Matt": 3, "Mark": 4, "Luke": 5, "John": 6, "Prayers": 7}
    all_chapters = non_mark + written_mark
    all_chapters.sort(key=lambda c: (book_order.get(c["book"], 99), int(c["ch"]) if str(c["ch"]).isdigit() else 999))
    idx["chapters"] = all_chapters
    with open(os.path.join(ANG_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)

    # 5. Write updated lex.json
    with open(os.path.join(ANG_DIR, "lex.json"), "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    print(f"DONE Stage 1 (Old English):")
    print(f"  Mark chapters written: {len(written_mark)} ({tok_count} tokens)")
    print(f"  Total OE chapters in index: {len(all_chapters)}")
    print(f"  Total OE lemmas in lex.json: {len(lex)}")
    print(f"  Fallback (unmatched BT) lemmas: {len(fallback_lemmas)}")
    if fallback_lemmas:
        print("  Sample fallbacks:", sorted(list(fallback_lemmas))[:25])


if __name__ == "__main__":
    main()
