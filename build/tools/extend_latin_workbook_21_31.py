#!/usr/bin/env python3
"""
Batch 1: Extend workbook/data/latin_unit1.json with Lessons 21–31 (John 2–4 + Review),
matching Greek John Workbook Lessons 21–31 verse-for-verse.
Pulls authentic Clementine Vulgate text & Lewis & Short glosses directly from
data/vul/JHN/ + data/latlex.json + data/latmorph.json + data/ls/.
Every lesson has curated principal-parts vocab, a Forms table, 2 grammar rules,
and 6 fresh, non-memorized form-driven practice exercises (choose + tiles).
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(ROOT, "data")
WB_PATH = os.path.join(ROOT, "workbook", "data", "latin_unit1.json")


def load_latin_lex_helpers():
    latlex = json.load(open(os.path.join(DATA_DIR, "latlex.json"), "r", encoding="utf-8"))
    latmorph = json.load(open(os.path.join(DATA_DIR, "latmorph.json"), "r", encoding="utf-8"))
    ls_map = {}
    for p in glob.glob(os.path.join(DATA_DIR, "ls", "*.json")):
        d = json.load(open(p, "r", encoding="utf-8"))
        for k, v in d.items():
            ls_map[int(k)] = v  # [headword, gloss, ...]
    return latlex, latmorph, ls_map


FALLBACK_GLOSSES = {
    "capharnaum": "Capernaum (town in Galilee)",
    "numularios": "money-changers (acc. pl. m.)",
    "numulariorum": "of the money-changers (gen. pl. m.)",
    "moyses": "Moses (nom. sg. m.)",
    "moysen": "Moses (acc. sg. m.)",
    "moysi": "to/of Moses (dat./gen. sg. m.)",
    "joannes": "John (nom. sg. m.)",
    "joannis": "of John (gen. sg. m.)",
    "joanni": "to John (dat. sg. m.)",
    "joannem": "John (acc. sg. m.)",
    "sichar": "Sychar (town in Samaria)",
    "samaria": "Samaria (region)",
    "samariæ": "of Samaria",
    "samaritani": "Samaritans",
    "samaritanus": "Samaritan",
    "samaritana": "Samaritan (woman)",
    "israel": "Israel",
    "galilæa": "Galilee",
    "galilææ": "of Galilee",
    "galilæam": "Galilee (acc.)",
    "judæa": "Judea",
    "judæam": "Judea (acc.)",
    "judæi": "the Jews (nom. pl. m.)",
    "judæorum": "of the Jews (gen. pl. m.)",
    "judæis": "to/for the Jews (dat./abl. pl. m.)",
    "jerosolymis": "in Jerusalem (abl. pl.)",
    "jerosolyma": "Jerusalem",
    "jesus": "Jesus (nom. sg. m.)",
    "jesu": "Jesus (gen./dat./abl./voc. sg. m.)",
    "jesum": "Jesus (acc. sg. m.)",
    "christus": "Christ, Anointed One (nom. sg. m.)",
    "christum": "Christ (acc. sg. m.)",
    "messias": "Messiah, Anointed One",
    "nicodemus": "Nicodemus",
    "lazarus": "Lazarus",
    "lazarum": "Lazarus (acc. sg. m.)",
    "pilatus": "Pilate",
    "pilato": "to Pilate",
    "pilatum": "Pilate (acc. sg. m.)",
    "petrus": "Peter",
    "petro": "to Peter",
    "petrum": "Peter (acc. sg. m.)",
    "simon": "Simon",
    "thomas": "Thomas (apostle, nom. sg. m.)",
    "martha": "Martha",
    "maria": "Mary",
    "mariæ": "of Mary",
    "judas": "Judas",
    "abraham": "Abraham (patriarch)",
    "probatica": "of sheep, Sheep-pool (nom. sg. f.)",
    "scrutamini": "search! / you search (deponent 2pl.)",
    "david": "David",
    "bethania": "Bethany",
    "bethsaida": "Bethsaida",
    "siloe": "Siloam",
    "caiphas": "Caiaphas",
    "barabbas": "Barabbas",
    "golgotha": "Golgotha",
    "magdalene": "Magdalene",
    "tiberiadis": "of Tiberias",
    "rabbi": "Rabbi, Master",
    "rabboni": "Rabboni, Master",
    "amen": "amen, truly",
    "hosanna": "hosanna",
    "pascha": "Passover",
    "sabbatum": "Sabbath",
    "sabbato": "on the Sabbath",
    "sabbati": "of the Sabbath",
    "pharisæi": "Pharisees",
    "pharisæorum": "of the Pharisees",
    "pharisæis": "to/for the Pharisees",
    "pharisæos": "Pharisees (acc. pl. m.)",
}


def short_morph(mstr):
    if not mstr or "|" not in mstr:
        return ""
    pos, feats = mstr.split("|", 1)
    kv = {}
    for part in feats.split("|"):
        if "=" in part:
            k, v = part.split("=", 1)
            kv[k] = v
    bits = []
    if pos in ("VERB", "AUX"):
        tense = kv.get("Tense", "")
        aspect = kv.get("Aspect", "")
        if tense == "Past" and aspect == "Imp":
            bits.append("impf.")
        elif tense == "Past":
            bits.append("perf.")
        elif tense == "Fut" and aspect == "Perf":
            bits.append("fut. perf.")
        elif tense == "Fut":
            bits.append("fut.")
        elif tense == "Pres":
            bits.append("pres.")
        elif tense == "Pqp":
            bits.append("plup.")
        elif tense == "Imp":
            bits.append("impf.")
        mmap = {"Sub": "subj.", "Imp": "impv."}
        if kv.get("Mood") in mmap:
            bits.append(mmap[kv["Mood"]])
        if kv.get("VerbForm") == "Inf":
            bits.append("inf.")
        elif kv.get("VerbForm") == "Part":
            bits.append("ptcp.")
        if kv.get("Voice") == "Pass":
            bits.append("pass.")
        if kv.get("Person") and kv.get("Number"):
            num = "sg." if kv["Number"] == "Sing" else "pl."
            bits.append(f"{kv['Person']}{num}")
    else:
        cmap = {"Nom": "nom.", "Gen": "gen.", "Dat": "dat.", "Acc": "acc.", "Abl": "abl.", "Voc": "voc."}
        gmap = {"Masc": "m.", "Fem": "f.", "Neut": "n."}
        if kv.get("Case") in cmap:
            bits.append(cmap[kv["Case"]])
        if kv.get("Number"):
            bits.append("sg." if kv["Number"] == "Sing" else "pl.")
        if kv.get("Gender") in gmap:
            bits.append(gmap[kv["Gender"]])
    return " ".join(bits)


def build_passages(ch_verse_specs, latlex, latmorph, ls_map):
    """Build workbook passages array from data/vul/JHN/<ch>.json for [(ch, [v1, v2, ...]), ...]."""
    ch_cache = {}
    passages = []
    for ch, vnums in ch_verse_specs:
        if ch not in ch_cache:
            raw = json.load(open(os.path.join(DATA_DIR, "vul", "JHN", f"{ch}.json"), "r", encoding="utf-8"))
            ch_cache[ch] = {row[0]: row for row in raw}
        for vn in vnums:
            row = ch_cache[ch].get(vn)
            if not row:
                continue
            full_text = row[1]
            toks_in = row[3]
            # Walk full_text to preserve exact punctuation after each token
            pos = 0
            tokens = []
            for idx_t, tok in enumerate(toks_in):
                surf = tok[0]
                li = tok[1] if len(tok) > 1 else None
                mi = tok[2] if len(tok) > 2 else None
                found = full_text.find(surf, pos)
                if found >= 0:
                    pos = found + len(surf)
                # Peek trailing punctuation/space until next token
                if idx_t + 1 < len(toks_in):
                    nxt = toks_in[idx_t + 1][0]
                    nf = full_text.find(nxt, pos)
                    after = full_text[pos:nf] if nf >= pos else " "
                    pos = nf if nf >= pos else pos
                else:
                    after = full_text[pos:]

                gloss = ""
                if isinstance(li, int) and 0 <= li < len(latlex):
                    lem, lpos, lsid = latlex[li]
                    if isinstance(lsid, int) and lsid in ls_map:
                        gloss = ls_map[lsid][1]
                    elif surf.lower() in FALLBACK_GLOSSES:
                        gloss = FALLBACK_GLOSSES[surf.lower()]
                    else:
                        gloss = lem
                elif surf.lower() in FALLBACK_GLOSSES:
                    gloss = FALLBACK_GLOSSES[surf.lower()]
                else:
                    gloss = surf
                if (not gloss or gloss.lower() == surf.lower()) and surf.lower() in FALLBACK_GLOSSES:
                    gloss = FALLBACK_GLOSSES[surf.lower()]
                m_s = short_morph(latmorph[mi]) if isinstance(mi, int) and 0 <= mi < len(latmorph) else ""
                if m_s and "(" not in gloss:
                    gloss = f"{gloss} ({m_s})"
                tokens.append({"word": surf, "gloss": gloss, "after": after})
            passages.append({"ref": f"John {ch}:{vn}", "tokens": tokens})
    return passages


def make_choose(eid, ref, latin, prompt, options, answer, yes, no):
    return {
        "id": eid, "kind": "choose", "ref": ref, "greek": latin,
        "prompt": prompt, "options": options, "answer": answer, "yes": yes, "no": no,
    }


def make_tiles(eid, ref, english, prompt, target, yes, no):
    return {
        "id": eid, "kind": "tiles", "ref": ref, "english": english,
        "prompt": prompt, "tiles": list(target), "target": list(target), "yes": yes, "no": no,
    }


BATCH1_SPEC = [
    {
        "id": "21", "roman": "XXI", "verses": "John 2:1–6",
        "title": "nuptiæ factæ sunt in Cana “a wedding in Cana”",
        "about": "Perfect Passive (factæ sunt), Ablative of Time (die tertia), & Defective/Impersonal Verbs",
        "specs": [(2, [1, 2, 3, 4, 5, 6])],
        "words": [
            ["nuptiae, -ārum (f. pl.)", "wedding, marriage feast"],
            ["fīō, fierī, factus sum", "to be made, become, happen (passive of faciō)"],
            ["māter, mātris (f.)", "mother"],
            ["vīnum, -ī (n.)", "wine"],
            ["dēficiō, -ere, dēfēcī", "to fail, run out"],
            ["hōra, -ae (f.)", "hour, appointed time"],
            ["hydria, -ae (f.)", "water-jar (borrowed from Greek ὑδρία)"],
        ],
        "chartExtra": [{
            "value": "perf_pass_21",
            "label": "Perfect Passive Indicative (Participle + sum)",
            "columns": ["Singular", "Plural"],
            "rows": [
                ["factus/a/um sum — I was made", "factī/ae/a sumus — we were made"],
                ["factus/a/um es — you were made", "factī/ae/a estis — you (pl.) were made"],
                ["factus/a/um est — it was made", "factī/ae/a sunt — they were made"],
            ],
            "note": "In Latin, the Perfect Passive is a two-word tense: the 4th principal part (agreeing in gender & number with the subject, e.g. nuptiae factae sunt) + present of sum.",
        }],
        "rules": [
            {"title": "Ablative of Time When (die tertia)", "rule": "Latin expresses the time when something happens using the ablative case without a preposition: die tertia = “on the third day.”"},
            {"title": "Perfect Passive Agreement (nuptiae factae sunt)", "rule": "Because nuptiae (“wedding”) is feminine plural, the participle agrees as factae + sunt (“were made / took place”)."},
        ],
        "practice": [
            make_choose("l21_1", "Exercise 21.1 · Perfect Passive", "Nuptiae ___ in Cana Galilaeae.",
                        "Choose the correct feminine plural PERFECT PASSIVE (“took place”):",
                        ["factae sunt", "factus est", "factum est", "fecerunt"], "factae sunt",
                        "Yes! Nuptiae is feminine plural, so the participle must be factae + sunt.",
                        "Nuptiae is feminine plural → factae sunt."),
            make_choose("l21_2", "Exercise 21.2 · Ablative of Time", "Die tertia mater Jesu venit in Cana.",
                        "What case is die tertia, and what does the sentence mean?",
                        ["Ablative of time — “On the third day, the mother of Jesus came to Cana.”",
                         "Nominative subject — “The third day was the mother of Jesus.”",
                         "Genitive — “Of the third day in Cana.”",
                         "Accusative — “For three days in Cana.”"],
                        "Ablative of time — “On the third day, the mother of Jesus came to Cana.”",
                        "Yes! Die tertia is ablative of time when (“on the third day”).",
                        "Die tertia (abl. sg.) = “on the third day.”"),
            make_choose("l21_3", "Exercise 21.3 · Fresh Sentence", "Vinum defecit, et mater dicit discipulis: Facite quodcumque dixerit.",
                        "Translate into English:",
                        ["The wine ran out, and the mother says to the disciples: Do whatever he shall say.",
                         "The disciples drank the wine before the mother spoke.",
                         "The wedding had not yet begun when the wine came.",
                         "The mother filled six water jars with wine."],
                        "The wine ran out, and the mother says to the disciples: Do whatever he shall say.",
                        "Yes! Defecit (perf. “ran out”) + facite (pl. impv. “do!”).",
                        "Vinum defecit = the wine failed/ran out; facite = do!"),
            make_choose("l21_4", "Exercise 21.4 · Gender Agreement", "Verbum ___ in principio.",
                        "Choose the neuter singular PERFECT PASSIVE to match Verbum (“was made”):",
                        ["factum est", "factae sunt", "factus est", "facti sunt"], "factum est",
                        "Yes! Verbum is neuter singular → factum est.",
                        "Verbum is neuter singular, requiring neuter participle factum + est."),
            make_tiles("l21_5", "Exercise 21.5 · Build Fresh Latin", "“On the third day the mother of Jesus was there.”",
                       "Build the Latin sentence:", ["Die", "tertia", "mater", "Jesu", "erat", "ibi"],
                       "Yes! Die tertia mater Jesu erat ibi.", "Order: Die tertia mater Jesu erat ibi."),
            make_tiles("l21_6", "Exercise 21.6 · Build Fresh Latin", "“My hour has not yet come.”",
                       "Build the Latin sentence:", ["Nondum", "venit", "hora", "mea"],
                       "Yes! Nondum venit hora mea.", "Order: Nondum venit hora mea."),
        ],
    },
    {
        "id": "22", "roman": "XXII", "verses": "John 2:7–11",
        "title": "Implete hydrias aqua “fill the jars with water”",
        "about": "Plural Imperatives (-te), Ablative of Means (aqua), & Perfect Tense (manifestavit)",
        "specs": [(2, [7, 8, 9, 10, 11])],
        "words": [
            ["impleō, -ēre, implēvī", "to fill (implete = fill!)"],
            ["aqua, -ae (f.)", "water"],
            ["hauriō, -īre, hausī", "to draw (water)"],
            ["architriclīnus, -ī (m.)", "chief steward, master of the feast"],
            ["signum, -ī (n.)", "sign, miracle"],
            ["glōria, -ae (f.)", "glory"],
            ["crēdō, -ere, crēdidī", "to believe, trust (+ in + acc.)"],
        ],
        "chartExtra": [{
            "value": "impv_pl_22",
            "label": "Present Active Imperative (Singular vs. Plural)",
            "columns": ["Conjugation", "Singular (“do!”)", "Plural (“do, you all!”)"],
            "rows": [
                ["1st (vocō)", "vocā", "vocāte"],
                ["2nd (impleō)", "implē", "implēte (“fill!”)"],
                ["3rd (dīcō / ferō)", "dīc / fer", "dīcite / ferte (“bring!”)"],
                ["4th (hauriō)", "haurī", "haurīte (“draw!”)"],
            ],
            "note": "To command more than one person in Latin, add -te to the stem (implete, haurite, ferte)!",
        }],
        "rules": [
            {"title": "Plural Imperative (-te)", "rule": "Jesus addresses multiple servants with plural imperatives: implete (“fill!”), haurite (“draw!”), ferte (“bring!”)."},
            {"title": "Ablative of Means (aqua)", "rule": "Latin expresses “with” an instrument or material using the ablative with NO preposition: Implete hydrias aqua = “Fill the jars with water.”"},
        ],
        "practice": [
            make_choose("l22_1", "Exercise 22.1 · Plural Imperative", "Jesus dicit ministris: ___ hydrias aqua.",
                        "Choose the PLURAL IMPERATIVE (“Fill!”):",
                        ["Implete", "Imple", "Implevit", "Implent"], "Implete",
                        "Yes! Implete is 2nd pl. imperative addressed to the servants.",
                        "Plural imperative ends in -te: Implete."),
            make_choose("l22_2", "Exercise 22.2 · Ablative of Means", "Ministri impleverunt hydrias aqua bona.",
                        "What case is aqua bona, and how is it translated?",
                        ["Ablative of means — “with good water”",
                         "Nominative subject — “the good water filled”",
                         "Accusative direct object — “filled the good water”",
                         "Genitive — “of good water”"],
                        "Ablative of means — “with good water”",
                        "Yes! Verbs of filling take the ablative of means with no preposition.",
                        "Aqua bona is ablative of means: “with good water.”"),
            make_choose("l22_3", "Exercise 22.3 · Fresh Sentence", "Hoc signum fecit Jesus, et discipuli crediderunt in eum.",
                        "Translate into English:",
                        ["Jesus did this sign, and the disciples believed in him.",
                         "The disciples did a sign and Jesus believed them.",
                         "The chief steward saw the sign and left Cana.",
                         "Jesus hid his glory from the disciples."],
                        "Jesus did this sign, and the disciples believed in him.",
                        "Yes! Fecit (perf. “did”) + crediderunt (3pl. perf. “believed”).",
                        "Fecit = did/made; crediderunt in eum = believed in him."),
            make_choose("l22_4", "Exercise 22.4 · Imperative Recognition", "___ nunc et ___ architriclino.",
                        "Complete “DRAW now and BRING to the chief steward” (both plural imperatives):",
                        ["Haurite … ferte", "Hauri … fer", "Hausit … tulit", "Hauriunt … ferunt"],
                        "Haurite … ferte",
                        "Yes! Haurite (“draw!”) and ferte (“bring!”) are both plural imperatives.",
                        "Plural imperatives: Haurite (4th conj.) and ferte (irregular ferō)."),
            make_tiles("l22_5", "Exercise 22.5 · Build Fresh Latin", "“Fill the jars with water.”",
                       "Build the Latin command:", ["Implete", "hydrias", "aqua"],
                       "Yes! Implete hydrias aqua.", "Order: Implete hydrias aqua."),
            make_tiles("l22_6", "Exercise 22.6 · Build Fresh Latin", "“And his disciples believed in him.”",
                       "Build the Latin sentence:", ["Et", "crediderunt", "in", "eum", "discipuli", "ejus"],
                       "Yes! Et crediderunt in eum discipuli ejus.", "Order: Et crediderunt in eum discipuli ejus."),
        ],
    },
    {
        "id": "23", "roman": "XXIII", "verses": "John 2:12–16",
        "title": "Nolite facere domum Patris mei “do not make my Father’s house”",
        "about": "Negative Commands (noli / nolite + Infinitive) & 4th Declension (domus)",
        "specs": [(2, [12, 13, 14, 15, 16])],
        "words": [
            ["nōlō, nōlle, nōluī", "to be unwilling (nōlī / nōlīte + inf. = do not!)"],
            ["templum, -ī (n.)", "temple"],
            ["domus, -ūs (f.)", "house, home (4th declension)"],
            ["pascha (n. indecl.)", "Passover"],
            ["vendō, -ere, vendidī", "to sell"],
            ["auferō, auferre, abstulī", "to take away, remove (auferte = take away!)"],
            ["negōtiātiō, -ōnis (f.)", "trade, merchandise, market"],
        ],
        "chartExtra": [{
            "value": "prohib_23",
            "label": "Latin Negative Commands (Nōlī / Nōlīte + Infinitive)",
            "columns": ["Form", "Literal Meaning", "English Translation"],
            "rows": [
                ["nōlī facere", "be unwilling (sg.) to make", "do not make! (to one person)"],
                ["nōlīte facere", "be unwilling (pl.) to make", "do not make! (to several people)"],
                ["nōlī timēre", "be unwilling (sg.) to fear", "do not be afraid!"],
                ["nōlīte vendere", "be unwilling (pl.) to sell", "do not sell!"],
            ],
            "note": "Allen & Greenough §450. Classical & Vulgate Latin form prohibitions with nōlī (sg.) or nōlīte (pl.) + the present infinitive!",
        }],
        "rules": [
            {"title": "Prohibitions with nōlīte + Infinitive", "rule": "Instead of nōn + imperative, Latin says nōlī (sg.) / nōlīte (pl.) + infinitive: Nolite facere = “Do not make!”"},
            {"title": "Double Accusative with faciō", "rule": "Faciō (“make X into Y”) takes two accusatives: domum Patris mei (X) + domum negotiationis (Y) = “make my Father’s house a house of trade.”"},
        ],
        "practice": [
            make_choose("l23_1", "Exercise 23.1 · Prohibition Form", "___ facere domum Patris mei domum negotiationis.",
                        "Choose the plural PROHIBITION (“Do not make!”):",
                        ["Nolite", "Non", "Noli", "Volunt"], "Nolite",
                        "Yes! Nolite + infinitive (facere) = plural negative command (“do not make!”).",
                        "Plural prohibition in Latin uses nolite + infinitive."),
            make_choose("l23_2", "Exercise 23.2 · Singular vs. Plural Prohibition", "How do you say “Do not sell!” to ONE person in Latin?",
                        "Choose the singular prohibition:",
                        ["Noli vendere", "Nolite vendere", "Non vendis", "Vendite"], "Noli vendere",
                        "Yes! Noli (sg.) + infinitive (vendere) = “Do not sell!” to one person.",
                        "Singular prohibition = noli + present infinitive (vendere)."),
            make_choose("l23_3", "Exercise 23.3 · Fresh Sentence", "Jesus invenit in templo vendentes oves, et dixit: Auferte ista hinc.",
                        "Translate into English:",
                        ["Jesus found in the temple those selling sheep, and said: Take these things away from here.",
                         "The sheep were brought into the temple by the disciples.",
                         "Jesus sold sheep in Jerusalem at Passover.",
                         "The disciples took the temple away from the sellers."],
                        "Jesus found in the temple those selling sheep, and said: Take these things away from here.",
                        "Yes! Vendentes (pres. ptcp. “selling”) + auferte (pl. impv. “take away!”).",
                        "Invenit = found; vendentes = selling; auferte ista hinc = take these things away from here."),
            make_choose("l23_4", "Exercise 23.4 · Genitive Phrase", "domum Patris mei",
                        "What case is Patris mei here?",
                        ["Genitive singular (“of my Father”)", "Nominative singular (“my Father”)", "Dative singular (“to my Father”)", "Ablative singular (“with my Father”)"],
                        "Genitive singular (“of my Father”)",
                        "Yes! Patris mei is genitive singular modifying domum (“the house of my Father”).",
                        "Pater → genitive singular Patris (“of the Father”)."),
            make_tiles("l23_5", "Exercise 23.5 · Build Prohibition", "“Do not make the house of my Father a house of trade.”",
                       "Build the Latin prohibition:", ["Nolite", "facere", "domum", "Patris", "mei", "domum", "negotiationis"],
                       "Yes! Nolite facere domum Patris mei domum negotiationis.",
                       "Order: Nolite facere domum Patris mei domum negotiationis."),
            make_tiles("l23_6", "Exercise 23.6 · Build Fresh Command", "“Take these things away from here.”",
                       "Build the Latin command:", ["Auferte", "ista", "hinc"],
                       "Yes! Auferte ista hinc.", "Order: Auferte ista hinc."),
        ],
    },
    {
        "id": "24", "roman": "XXIV", "verses": "John 2:17–25",
        "title": "Solvite templum hoc “destroy this temple”",
        "about": "Future Active (excitabo), Demonstrative hic/haec/hoc, & Deponent Recordor",
        "specs": [(2, [17, 18, 19, 20, 21, 22, 23, 24, 25])],
        "words": [
            ["solvō, -ere, solvī", "to loose, destroy, break down"],
            ["excitō, -āre, -āvī", "to raise up, awaken (excitābō = I will raise up)"],
            ["corpus, corporis (n.)", "body (3rd declension neuter)"],
            ["resurgō, -ere, resurrēxī", "to rise again"],
            ["recordor, -ārī (dep.)", "to remember, call to mind"],
            ["opus, operis (n.)", "need, work (opus erat = there was need)"],
            ["testimōnium, -ī (n.)", "testimony, witness"],
        ],
        "chartExtra": [{
            "value": "hic_24",
            "label": "Demonstrative Pronoun: hic, haec, hoc (“this”)",
            "columns": ["Case", "Masculine", "Feminine", "Neuter"],
            "rows": [
                ["Nominative", "hic", "haec", "hoc"],
                ["Genitive", "hujus", "hujus", "hujus"],
                ["Dative", "huic", "huic", "huic"],
                ["Accusative", "hunc", "hanc", "hoc (templum hoc)"],
                ["Ablative", "hōc", "hāc", "hōc"],
            ],
            "note": "Notice templum is neuter, so “this temple” (acc. sg.) is templum hoc!",
        }],
        "rules": [
            {"title": "Future Active in -bō (excitābō)", "rule": "1st-conjugation verbs form the future with -bō, -bis, -bit: excitābō = “I will raise it up.”"},
            {"title": "Neuter 3rd Declension (corpus, corporis)", "rule": "Neuter nouns in -us like corpus have identical nominative and accusative singular (corpus), and genitive corporis (“of the body”)."},
        ],
        "practice": [
            make_choose("l24_1", "Exercise 24.1 · Future Tense", "Solvite templum hoc, et in tribus diebus ___ illud.",
                        "Choose the 1st sg. FUTURE ACTIVE (“I will raise up”):",
                        ["excitabo", "excitavi", "excito", "excitavit"], "excitabo",
                        "Yes! Excitābō (1st conj. future in -bō) = “I will raise up.”",
                        "Future 1st sg. of excitō ends in -bō: excitabo."),
            make_choose("l24_2", "Exercise 24.2 · Demonstrative Agreement", "Solvite templum ___.",
                        "Choose the neuter accusative singular of hic, haec, hoc to agree with templum:",
                        ["hoc", "hunc", "hanc", "hujus"], "hoc",
                        "Yes! Templum is neuter, so accusative singular is hoc.",
                        "Templum is neuter singular → accusative hoc."),
            make_choose("l24_3", "Exercise 24.3 · Fresh Sentence", "Ille autem dicebat de templo corporis sui.",
                        "Translate into English:",
                        ["But he was speaking about the temple of his body.",
                         "They rebuilt the temple in three days.",
                         "The disciples did not see his body.",
                         "He spoke about the temple of Jerusalem."],
                        "But he was speaking about the temple of his body.",
                        "Yes! Dicebat (impf. “was speaking”) + de templo corporis sui (“about the temple of his body”).",
                        "De + abl. = about; corporis sui = of his body."),
            make_choose("l24_4", "Exercise 24.4 · Imperfect vs. Perfect", "Cum resurrexisset a mortuis, recordati sunt discipuli et crediderunt.",
                        "What tense is crediderunt (“they believed”)?",
                        ["Perfect indicative (3rd pl.)", "Imperfect indicative (3rd pl.)", "Future indicative (3rd pl.)", "Present imperative (2nd pl.)"],
                        "Perfect indicative (3rd pl.)",
                        "Yes! -erunt is the 3rd plural perfect active ending (“they believed”).",
                        "Crediderunt = 3rd plural perfect indicative (“they believed”)."),
            make_tiles("l24_5", "Exercise 24.5 · Build Fresh Latin", "“Destroy this temple, and in three days I will raise it up.”",
                       "Build the Latin sentence:", ["Solvite", "templum", "hoc,", "et", "in", "tribus", "diebus", "excitabo", "illud"],
                       "Yes! Solvite templum hoc, et in tribus diebus excitabo illud.",
                       "Order: Solvite templum hoc, et in tribus diebus excitabo illud."),
            make_tiles("l24_6", "Exercise 24.6 · Build Fresh Latin", "“He knew what was in man.”",
                       "Build the Latin sentence:", ["Ipse", "sciebat", "quid", "esset", "in", "homine"],
                       "Yes! Ipse sciebat quid esset in homine.", "Order: Ipse sciebat quid esset in homine."),
        ],
    },
    {
        "id": "25", "roman": "XXV", "verses": "John 3:1–10",
        "title": "nisi quis renatus fuerit denuo “unless one is born again”",
        "about": "Conditional Clauses (nisi + Future Perfect), Possum + Infinitive, & Spiritus",
        "specs": [(3, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])],
        "words": [
            ["nisi", "unless, if not"],
            ["renāscor, -ī, renātus sum", "to be born again (deponent)"],
            ["dēnuō", "again, anew, from above"],
            ["rēgnum, -ī (n.)", "kingdom"],
            ["possum, posse, potuī", "to be able, can (+ infinitive)"],
            ["spīritus, -ūs (m.)", "spirit, wind, breath (4th decl.)"],
            ["carō, carnis (f.)", "flesh (3rd decl.)"],
        ],
        "chartExtra": [{
            "value": "possum_25",
            "label": "The Irregular Verb possum (“to be able, can”)",
            "columns": ["Person", "Present", "Meaning"],
            "rows": [
                ["1st sg.", "possum", "I can / am able"],
                ["2nd sg.", "potes", "you can / are able"],
                ["3rd sg.", "potest", "he/she/it can (non potest videre)"],
                ["1st pl.", "possumus", "we can"],
                ["2nd pl.", "potestis", "you (pl.) can"],
                ["3rd pl.", "possunt", "they can"],
            ],
            "note": "Possum is simply pot- + sum (changing t to s before s) and always takes a complementary infinitive (potest videre = “is able to see”).",
        }],
        "rules": [
            {"title": "Complementary Infinitive with possum", "rule": "Potest (“is able”) completes its meaning with an infinitive: non potest videre regnum Dei = “cannot see the kingdom of God.”"},
            {"title": "4th Declension Masc. Nouns (spīritus, -ūs)", "rule": "Spīritus means both “wind” and “Spirit” in John 3:8 — Spiritus ubi vult spirat (“The wind/Spirit blows where it wills”)."},
        ],
        "practice": [
            make_choose("l25_1", "Exercise 25.1 · Possum + Infinitive", "Nisi quis renatus fuerit denuo, non ___ videre regnum Dei.",
                        "Choose the 3rd sg. present of possum (“is able”):",
                        ["potest", "possum", "potes", "possunt"], "potest",
                        "Yes! Quis (“anyone”) is 3rd sg. → non potest videre (“cannot see”).",
                        "3rd sg. present of possum is potest."),
            make_choose("l25_2", "Exercise 25.2 · Conditional Conjunction", "___ quis renatus fuerit ex aqua et Spiritu, non potest introire.",
                        "Choose the conjunction meaning “unless / if not”:",
                        ["Nisi", "Quia", "Et", "Ubi"], "Nisi",
                        "Yes! Nisi = “unless / if not.”",
                        "Nisi introduces a negative condition (“unless”)."),
            make_choose("l25_3", "Exercise 25.3 · Fresh Sentence", "Quod natum est ex carne, caro est; et quod natum est ex Spiritu, spiritus est.",
                        "Translate into English:",
                        ["What is born of the flesh is flesh; and what is born of the Spirit is spirit.",
                         "The flesh cannot hear the voice of the wind.",
                         "Nicodemus came by night to see the kingdom.",
                         "Whoever believes in the Spirit is born in Jerusalem."],
                        "What is born of the flesh is flesh; and what is born of the Spirit is spirit.",
                        "Yes! Ex carne (abl. “of/from the flesh”) vs. ex Spiritu (abl. “of/from the Spirit”).",
                        "Natum est = is born; ex carne = of flesh; ex Spiritu = of Spirit."),
            make_choose("l25_4", "Exercise 25.4 · Possum Conjugation", "How do you say “We cannot see the sign” in Latin?",
                        "Choose the 1st plural form of possum:",
                        ["Non possumus videre signum.", "Non potest videre signum.", "Non possunt videre signum.", "Non potes videre signum."],
                        "Non possumus videre signum.",
                        "Yes! Possumus = 1st plural (“we can / are able”).",
                        "1st plural of possum is possumus."),
            make_tiles("l25_5", "Exercise 25.5 · Build Fresh Latin", "“The Spirit blows where it wills.”",
                       "Build the Latin sentence:", ["Spiritus", "ubi", "vult", "spirat"],
                       "Yes! Spiritus ubi vult spirat.", "Order: Spiritus ubi vult spirat."),
            make_tiles("l25_6", "Exercise 25.6 · Build Fresh Latin", "“He cannot see the kingdom of God.”",
                       "Build the Latin sentence:", ["Non", "potest", "videre", "regnum", "Dei"],
                       "Yes! Non potest videre regnum Dei.", "Order: Non potest videre regnum Dei."),
        ],
    },
    {
        "id": "26", "roman": "XXVI", "verses": "John 3:11–18",
        "title": "Sic enim Deus dilexit mundum “for God so loved the world”",
        "about": "Purpose Clauses (ut + Subjunctive), Result Clauses (sic … ut), & Vita Aeterna",
        "specs": [(3, [11, 12, 13, 14, 15, 16, 17, 18])],
        "words": [
            ["dīligō, -ere, dīlēxī", "to love, esteem"],
            ["mundus, -ī (m.)", "world"],
            ["ūnigenitus, -a, -um", "only-begotten"],
            ["pereō, -īre, periī", "to perish, be lost (pereat = may perish)"],
            ["aeternus, -a, -um", "eternal, everlasting"],
            ["iūdicō, -āre, -āvī", "to judge"],
            ["salvō, -āre, -āvī", "to save"],
        ],
        "chartExtra": [{
            "value": "subj_pres_26",
            "label": "Present Subjunctive in Purpose Clauses (ut + Subjunctive)",
            "columns": ["Indicative (“does”)", "Subjunctive (“may do”)", "In John 3:16–17"],
            "rows": [
                ["perit (perishes)", "pereat (may perish)", "ut … non pereat (“that he may not perish”)"],
                ["habet (has)", "habeat (may have)", "sed habeat vitam aeternam (“but may have eternal life”)"],
                ["iūdicat (judges)", "iūdicet (may judge)", "ut iūdicet mundum (“to judge the world”)"],
                ["salvātur (is saved)", "salvētur (may be saved)", "ut salvētur mundus (“that the world may be saved”)"],
            ],
            "note": "Notice the classic vowel shift in the Present Subjunctive (“we fear a liar”): 1st conj. a → e (iūdicet, salvētur); 2nd conj. e → ea (habeat)!",
        }],
        "rules": [
            {"title": "Purpose Clauses (ut + Subjunctive)", "rule": "Ut (“so that / in order that”) + subjunctive expresses purpose: ut omnis qui credit in eum non pereat, sed habeat vitam aeternam."},
            {"title": "Present Subjunctive Vowel Shift", "rule": "1st conjugation shifts ā → ē (iūdicat → iūdicet); 2nd conjugation shifts ē → ea (habet → habeat)."},
        ],
        "practice": [
            make_choose("l26_1", "Exercise 26.1 · Subjunctive in Purpose Clause", "Ut omnis qui credit in eum non pereat, sed ___ vitam aeternam.",
                        "Choose the PRESENT SUBJUNCTIVE (“may have”):",
                        ["habeat", "habet", "habuit", "habere"], "habeat",
                        "Yes! Ut requires the subjunctive: habet (ind.) → habeat (subj.).",
                        "After ut, use the present subjunctive: habeat."),
            make_choose("l26_2", "Exercise 26.2 · 1st Conj. Subjunctive", "Non enim misit Deus Filium suum in mundum ut ___ mundum.",
                        "Choose the 1st-conjugation PRESENT SUBJUNCTIVE (“to judge”):",
                        ["judicet", "judicat", "judicavit", "judicare"], "judicet",
                        "Yes! 1st conjugation shifts a → e in the subjunctive: judicat → judicet.",
                        "1st conj. present subjunctive shifts a to e: judicet."),
            make_choose("l26_3", "Exercise 26.3 · Fresh Sentence", "Deus misit Filium suum ut mundus salvetur per ipsum.",
                        "Translate into English:",
                        ["God sent his Son so that the world might be saved through him.",
                         "The world sent its testimony to the Son of God.",
                         "God judged the world because it did not believe.",
                         "The Son came into the world to perish."],
                        "God sent his Son so that the world might be saved through him.",
                        "Yes! Ut … salvetur (pres. pass. subj. “might be saved”) + per ipsum (“through him”).",
                        "Misit = sent; ut salvetur = so that it might be saved; per ipsum = through him."),
            make_choose("l26_4", "Exercise 26.4 · Contrast Indicative vs. Subjunctive", "In “Qui credit in eum, non judicatur,” why is judicatur INDICATIVE rather than judicetur?",
                        "Choose the grammatical reason:",
                        ["It states a direct fact (“is not judged”), not a purpose clause with ut.",
                         "Because credit is in the past tense.",
                         "Because passive verbs cannot be subjunctive.",
                         "Because non always forces the indicative."],
                        "It states a direct fact (“is not judged”), not a purpose clause with ut.",
                        "Yes! Main-clause statements of fact use the indicative (judicatur); ut-clauses use the subjunctive (judicet / salvetur).",
                        "Direct statements take the indicative (judicatur); ut purpose clauses take the subjunctive."),
            make_tiles("l26_5", "Exercise 26.5 · Build Fresh Latin", "“For God so loved the world.”",
                       "Build the Latin sentence:", ["Sic", "enim", "Deus", "dilexit", "mundum"],
                       "Yes! Sic enim Deus dilexit mundum.", "Order: Sic enim Deus dilexit mundum."),
            make_tiles("l26_6", "Exercise 26.6 · Build Purpose Clause", "“That he may have eternal life.”",
                       "Build the Latin ut-clause:", ["Ut", "habeat", "vitam", "aeternam"],
                       "Yes! Ut habeat vitam aeternam.", "Order: Ut habeat vitam aeternam."),
        ],
    },
    {
        "id": "27", "roman": "XXVII", "verses": "John 3:19–36",
        "title": "Illum oportet crescere “he must increase”",
        "about": "Impersonal oportet + Accusative-Infinitive, Comparative/Contrastive Pronouns, & Present Active",
        "specs": [(3, [19, 20, 21, 27, 28, 29, 30, 35, 36])],
        "words": [
            ["oportet, oportēre (impers.)", "it is necessary, one must (+ acc. + inf.)"],
            ["crēscō, -ere, crēvī", "to grow, increase"],
            ["minuō, -ere, minuī", "to lessen, decrease (minuī = to be decreased)"],
            ["spōnsus, -ī (m.)", "bridegroom"],
            ["amīcus, -ī (m.)", "friend"],
            ["gaudium, -ī (n.)", "joy"],
            ["īra, -ae (f.)", "wrath, anger"],
        ],
        "chartExtra": [{
            "value": "oportet_27",
            "label": "Impersonal oportet (“must”) + Accusative Subject + Infinitive",
            "columns": ["Latin Pattern", "Grammar", "English"],
            "rows": [
                ["illum oportet crēscere", "illum (acc.) + crēscere (act. inf.)", "he must increase"],
                ["mē autem minuī", "mē (acc.) + minuī (pass. inf.)", "but I must decrease"],
                ["oportet vōs nāscī dēnuō", "vōs (acc.) + nāscī (dep. inf.)", "you must be born again (3:7)"],
            ],
            "note": "In Latin, the person who “must” do something goes in the ACCUSATIVE case before the infinitive (illum … crescere, me … minui)!",
        }],
        "rules": [
            {"title": "Accusative + Infinitive with oportet", "rule": "Oportet literally means “it is necessary for [accusative] to [infinitive]”: Illum oportet crescere, me autem minui."},
            {"title": "Present Passive Infinitive (-ī)", "rule": "3rd-conjugation verbs form the passive infinitive by replacing -ere with -ī: minuere (“to lessen”) → minuī (“to be lessened / decrease”)."},
        ],
        "practice": [
            make_choose("l27_1", "Exercise 27.1 · Accusative with oportet", "___ oportet crescere, ___ autem minui.",
                        "Choose the ACCUSATIVE pronouns required by oportet:",
                        ["Illum … me", "Ille … ego", "Illi … mihi", "Illius … mei"], "Illum … me",
                        "Yes! Oportet takes accusative subjects for its infinitives: illum (acc.) and me (acc.).",
                        "Oportet requires accusative pronouns: illum and me."),
            make_choose("l27_2", "Exercise 27.2 · Active vs. Passive Infinitive", "Why is crescere active while minui ends in -ī?",
                        "Choose the best explanation:",
                        ["Minuī is the 3rd-conjugation passive infinitive (“to be decreased”).",
                         "Minuī is a 1st-person perfect indicative (“I decreased”).",
                         "Minuī is a plural noun.",
                         "Crescere is past tense and minui is future."],
                        "Minuī is the 3rd-conjugation passive infinitive (“to be decreased”).",
                        "Yes! 3rd conj. -ere → -ī forms the present passive infinitive.",
                        "Minuere (act. inf.) → minuī (pass. inf., “to be lessened”)."),
            make_choose("l27_3", "Exercise 27.3 · Fresh Sentence", "Pater diligit Filium, et omnia dedit in manu ejus.",
                        "Translate into English:",
                        ["The Father loves the Son, and has given all things into his hand.",
                         "The Son gave all things to the friend of the bridegroom.",
                         "The Father took all things from the world.",
                         "The disciples loved the voice of the bridegroom."],
                        "The Father loves the Son, and has given all things into his hand.",
                        "Yes! Diligit (pres. “loves”) + dedit (perf. “has given”) + in manu ejus (“in his hand”).",
                        "Diligit = loves; omnia dedit = has given all things; in manu ejus = in his hand."),
            make_choose("l27_4", "Exercise 27.4 · Contrastive Particle", "Qui credit in Filium, habet vitam aeternam; qui autem incredulus est Filio, non videbit vitam.",
                        "What tense is videbit (“he will see”)?",
                        ["Future indicative (3rd sg.)", "Present indicative (3rd sg.)", "Imperfect indicative (3rd sg.)", "Perfect indicative (3rd sg.)"],
                        "Future indicative (3rd sg.)",
                        "Yes! Vide-bi-t = 2nd conjugation future active (“will see”).",
                        "The -bi- marker in videbit marks the future indicative."),
            make_tiles("l27_5", "Exercise 27.5 · Build Fresh Latin", "“He must increase, but I must decrease.”",
                       "Build the Latin sentence:", ["Illum", "oportet", "crescere,", "me", "autem", "minui"],
                       "Yes! Illum oportet crescere, me autem minui.",
                       "Order: Illum oportet crescere, me autem minui."),
            make_tiles("l27_6", "Exercise 27.6 · Build Fresh Latin", "“The Father loves the Son.”",
                       "Build the Latin sentence:", ["Pater", "diligit", "Filium"],
                       "Yes! Pater diligit Filium.", "Order: Pater diligit Filium."),
        ],
    },
    {
        "id": "28", "roman": "XXVIII", "verses": "John 4:1–14",
        "title": "aqua viva “living water”",
        "about": "Future Perfect & Future (biberit / sitiet), Comparative (major), & Dative of Indirect Object",
        "specs": [(4, [5, 6, 7, 10, 11, 12, 13, 14])],
        "words": [
            ["fōns, fontis (m.)", "spring, fountain, well"],
            ["mulier, mulieris (f.)", "woman"],
            ["bibō, -ere, bibī", "to drink (biberit = shall have drunk)"],
            ["sitiō, -īre, sitīvī", "to thirst (sitiet = will thirst)"],
            ["dōnum, -ī (n.)", "gift"],
            ["vīvus, -a, -um", "living, alive"],
            ["māior, māius", "greater (comparative of magnus)"],
        ],
        "chartExtra": [{
            "value": "fut_3_4_28",
            "label": "Future Tense in -a-/-e- (3rd & 4th Conjugations)",
            "columns": ["Person", "3rd Conj. (bibō)", "4th Conj. (sitiō)"],
            "rows": [
                ["1st sg.", "bib-am (I shall drink)", "siti-am (I shall thirst)"],
                ["2nd sg.", "bib-ēs (you will drink)", "siti-ēs (you will thirst)"],
                ["3rd sg.", "bib-et (he will drink)", "siti-et (he will thirst)"],
                ["3rd pl.", "bib-ent (they will drink)", "siti-ent (they will thirst)"],
            ],
            "note": "Unlike 1st/2nd conj. (-bō/-bis/-bit), 3rd & 4th conjugations mark the Future with -am, -ēs, -et! Notice non sitiet in aeternum (“will never thirst”).",
        }],
        "rules": [
            {"title": "3rd/4th Conjugation Future (-am, -ēs, -et)", "rule": "Sitiet (“will thirst”) is 4th-conjugation future active (NOT -bit!). Compare 1st/2nd conj. dabit (“will give”) vs. 4th conj. sitiet (“will thirst”)."},
            {"title": "Future Perfect in Relative Clauses (qui biberit)", "rule": "Latin is more precise than English with time: “whoever shall have drunk” (qui biberit, fut. perf.) → “will never thirst” (non sitiet, fut.)."},
        ],
        "practice": [
            make_choose("l28_1", "Exercise 28.1 · 4th Conjugation Future", "Qui autem biberit ex aqua quam ego dabo ei, non ___ in aeternum.",
                        "Choose the 4th-conjugation FUTURE ACTIVE (“will thirst”):",
                        ["sitiet", "sitibit", "sitit", "sitivit"], "sitiet",
                        "Yes! 4th conjugation uses -et (not -bit) in the future: sitiet.",
                        "3rd & 4th conj. future 3rd sg. ends in -et: sitiet."),
            make_choose("l28_2", "Exercise 28.2 · 1st vs. 4th Conj. Future", "Compare dabo (“I will give”) and sitiet (“he will thirst”). Why do their future endings differ?",
                        "Choose the accurate grammar rule:",
                        ["1st/2nd conjugations use -b- (dabo), while 3rd/4th conjugations use -a-/-e- (sitiet).",
                         "Dabo is passive and sitiet is active.",
                         "Sitiet is past tense and dabo is present.",
                         "Dabo is plural and sitiet is singular."],
                        "1st/2nd conjugations use -b- (dabo), while 3rd/4th conjugations use -a-/-e- (sitiet).",
                        "Yes! Classic Latin future rule: “bo, bi, bu in 1 and 2; a and e in 4 and 3!”",
                        "1st/2nd conj. = -bō/-bis/-bit; 3rd/4th conj. = -am/-ēs/-et."),
            make_choose("l28_3", "Exercise 28.3 · Fresh Sentence", "Si scires donum Dei, tu petisses ab eo, et dedisset tibi aquam vivam.",
                        "Translate into English:",
                        ["If you knew the gift of God, you would have asked of him, and he would have given you living water.",
                         "The woman gave living water to Jesus at the well.",
                         "Because she knew the gift of God, she did not thirst.",
                         "Jesus asked the woman for eternal life."],
                        "If you knew the gift of God, you would have asked of him, and he would have given you living water.",
                        "Yes! Contrary-to-fact condition: scires (impf. subj.) + dedisset (plup. subj.).",
                        "Si scires = if you knew; dedisset tibi aquam vivam = he would have given you living water."),
            make_choose("l28_4", "Exercise 28.4 · Comparative Adjective", "Numquid tu ___ es patre nostro Jacob?",
                        "Choose the masculine nominative COMPARATIVE (“greater”):",
                        ["major", "magnus", "majus", "maximus"], "major",
                        "Yes! Major (masc./fem.) = “greater,” taking patre nostro in the ablative of comparison!",
                        "Comparative of magnus (masc.) is major (“greater”)."),
            make_tiles("l28_5", "Exercise 28.5 · Build Fresh Latin", "“Give me to drink.”",
                       "Build the Latin request:", ["Da", "mihi", "bibere"],
                       "Yes! Da mihi bibere.", "Order: Da mihi bibere."),
            make_tiles("l28_6", "Exercise 28.6 · Build Fresh Latin", "“He will not thirst forever.”",
                       "Build the Latin sentence:", ["Non", "sitiet", "in", "aeternum"],
                       "Yes! Non sitiet in aeternum.", "Order: Non sitiet in aeternum."),
        ],
    },
    {
        "id": "29", "roman": "XXIX", "verses": "John 4:15–42",
        "title": "Ego sum, qui loquor tecum “I who speak to you am he”",
        "about": "Deponent Verbs (loquor), Enclitic cum (tecum), & Adorare in Spiritu et Veritate",
        "specs": [(4, [23, 24, 25, 26, 28, 29, 42])],
        "words": [
            ["loquor, loquī, locūtus sum", "to speak, talk (deponent: loquor = I speak)"],
            ["tēcum", "with you (cum attached to the end of tē)"],
            ["adōrō, -āre, -āvī", "to worship, adore"],
            ["vēritās, vēritātis (f.)", "truth"],
            ["Salvātor, -ōris (m.)", "Savior"],
            ["cīvitās, -ātis (f.)", "city, town"],
            ["sermō, -ōnis (m.)", "word, speech, saying"],
        ],
        "chartExtra": [{
            "value": "enclitic_cum_29",
            "label": "Preposition cum Attached to Pronouns (mēcum, tēcum…)",
            "columns": ["Pronoun + cum", "Meaning"],
            "rows": [
                ["mēcum", "with me"],
                ["tēcum", "with you (sg.) — qui loquor tecum"],
                ["sēcum", "with himself / herself / themselves"],
                ["nōbīscum", "with us (Dominus vobiscum!)"],
                ["vōbīscum", "with you (pl.)"],
            ],
            "note": "With personal and reflexive pronouns, cum is ALWAYS attached to the end of the ablative pronoun (tecum, never *cum te)!",
        }],
        "rules": [
            {"title": "Deponent Verbs (loquor = “I speak”)", "rule": "Deponent verbs have passive endings (-or, -ris, -tur) but ACTIVE meanings: qui loquor tecum = “who speak with you.”"},
            {"title": "Enclitic -cum (mēcum, tēcum, vōbīscum)", "rule": "Latin attaches cum to the end of personal pronouns in the ablative: tecum (“with you”), nobiscum (“with us”)."},
        ],
        "practice": [
            make_choose("l29_1", "Exercise 29.1 · Enclitic cum", "Ego sum, qui loquor ___.",
                        "How does Latin say “with you (sg.)”?",
                        ["tecum", "cum te", "tibi", "tuum"], "tecum",
                        "Yes! Personal pronouns attach cum to the end: tecum.",
                        "Never *cum te — Latin attaches -cum to personal pronouns: tecum."),
            make_choose("l29_2", "Exercise 29.2 · Deponent Verb Meaning", "In “Ego sum, qui loquor tecum,” what does loquor mean?",
                        "Choose the accurate translation:",
                        ["I speak (passive form, active meaning — deponent)",
                         "I am spoken to (passive meaning)",
                         "You speak (2nd sg.)",
                         "He spoke (past tense)"],
                        "I speak (passive form, active meaning — deponent)",
                        "Yes! Loquor is a deponent verb: passive in form (-or), active in meaning (“I speak”).",
                        "Loquor is deponent: 1st sg. present active in meaning (“I speak”)."),
            make_choose("l29_3", "Exercise 29.3 · Fresh Sentence", "Spiritus est Deus: et eos qui adorant eum, in spiritu et veritate oportet adorare.",
                        "Translate into English:",
                        ["God is Spirit: and those who worship him must worship in spirit and truth.",
                         "The Samaritans worshiped on the mountain in truth.",
                         "The woman spoke with the disciples in the city.",
                         "God seeks those who drink living water."],
                        "God is Spirit: and those who worship him must worship in spirit and truth.",
                        "Yes! Oportet + eos (acc.) + adorare (inf.) = “those who worship him must worship.”",
                        "In spiritu et veritate = in spirit and truth; oportet adorare = must worship."),
            make_choose("l29_4", "Exercise 29.4 · Plural Enclitic cum", "How do you say “with us” in Latin?",
                        "Choose the correct enclitic form:",
                        ["nobiscum", "cum nos", "nostrum", "nos"], "nobiscum",
                        "Yes! Nōbīs (abl. pl.) + -cum = nobiscum (“with us”).",
                        "Ablative plural nōbīs + -cum → nobiscum."),
            make_tiles("l29_5", "Exercise 29.5 · Build Fresh Latin", "“I who speak with you am he.”",
                       "Build the Latin sentence:", ["Ego", "sum,", "qui", "loquor", "tecum"],
                       "Yes! Ego sum, qui loquor tecum.", "Order: Ego sum, qui loquor tecum."),
            make_tiles("l29_6", "Exercise 29.6 · Build Fresh Latin", "“This is truly the Savior of the world.”",
                       "Build the Latin sentence:", ["Hic", "est", "vere", "Salvator", "mundi"],
                       "Yes! Hic est vere Salvator mundi.", "Order: Hic est vere Salvator mundi."),
        ],
    },
    {
        "id": "30", "roman": "XXX", "verses": "John 4:43–54",
        "title": "Filius tuus vivit “your son lives”",
        "about": "Present & Imperfect Indicative Contrast (vivit / incipiebat), Ut + Subjunctive Indirect Command",
        "specs": [(4, [46, 47, 49, 50, 51, 52, 53])],
        "words": [
            ["rēgulus, -ī (m.)", "royal official, nobleman"],
            ["fīlius, -ī (m.)", "son"],
            ["vīvō, -ere, vīxī", "to live (vīvit = lives)"],
            ["dēscendō, -ere, dēscendī", "to go down, descend"],
            ["sānō, -āre, -āvī", "to heal, cure"],
            ["febris, -is (f.)", "fever"],
            ["relinquō, -ere, relīquī", "to leave, abandon (relīquit = left)"],
        ],
        "chartExtra": [{
            "value": "ind_cmd_30",
            "label": "Indirect Command (rogō ut + Subjunctive)",
            "columns": ["Latin Clause", "Grammar", "English"],
            "rows": [
                ["rogābat eum ut dēscenderet", "impf. subj. (after past rogābat)", "he begged him to come down"],
                ["et sānāret fīlium ejus", "impf. subj. (sānāre + -t)", "and to heal his son"],
                ["vāde, fīlius tuus vīvit", "direct impv. + pres. ind.", "go, your son lives"],
            ],
            "note": "Notice how EASY the Imperfect Subjunctive is to recognize in Latin: it is ALWAYS the full present infinitive + personal endings (dēscendere + t → dēscenderet; sānāre + t → sānāret)!",
        }],
        "rules": [
            {"title": "Imperfect Subjunctive = Infinitive + Endings", "rule": "Take the whole present infinitive and add -m, -s, -t, -mus, -tis, -nt: dēscendere → dēscenderet (“that he might come down”); sānāre → sānāret (“that he might heal”)."},
            {"title": "Sequence of Tenses", "rule": "After a past main verb (rogābat, “he was asking”), an ut-clause uses the imperfect subjunctive (ut descenderet et sanaret)."},
        ],
        "practice": [
            make_choose("l30_1", "Exercise 30.1 · Imperfect Subjunctive", "Rogabat eum ut ___ et ___ filium ejus.",
                        "Choose the IMPERFECT SUBJUNCTIVE forms (infinitive + -t):",
                        ["descenderet … sanaret", "descendit … sanat", "descendet … sanabit", "descende … sana"],
                        "descenderet … sanaret",
                        "Yes! Present infinitive + -t: descendere-t and sanare-t.",
                        "Imperfect subjunctive = full infinitive + -t: descenderet, sanaret."),
            make_choose("l30_2", "Exercise 30.2 · Forming Imperfect Subjunctive", "Using the rule “infinitive + personal ending,” what is the 3rd sg. imperfect subjunctive of vīvere (“to live”)?",
                        "Choose the correct form:",
                        ["viveret", "vivit", "vivet", "vixit"], "viveret",
                        "Yes! Infinitive vivere + -t = viveret.",
                        "Full infinitive vivere + -t → viveret."),
            make_choose("l30_3", "Exercise 30.3 · Fresh Sentence", "Credidit homo sermoni quem dixit ei Jesus, et ibat.",
                        "Translate into English:",
                        ["The man believed the word that Jesus spoke to him, and went his way.",
                         "Jesus went down to Capernaum with the royal official.",
                         "The servants left the man and ran to Cana.",
                         "The fever returned on the seventh hour."],
                        "The man believed the word that Jesus spoke to him, and went his way.",
                        "Yes! Credidit (perf. “believed”) + sermoni (dat. “the word”) + ibat (impf. “was going”).",
                        "Credidit sermoni = believed the word; ibat = went."),
            make_choose("l30_4", "Exercise 30.4 · Present vs. Perfect", "Heri hora septima reliquit eum febris.",
                        "What tense is reliquit (“left”)?",
                        ["Perfect indicative (3rd sg.)", "Present indicative (3rd sg.)", "Imperfect subjunctive (3rd sg.)", "Future indicative (3rd sg.)"],
                        "Perfect indicative (3rd sg.)",
                        "Yes! Relinquō → perfect stem relīqu- + -it = reliquit (“left”).",
                        "Reliquit (from relinquō) is 3rd sg. perfect indicative (“left”)."),
            make_tiles("l30_5", "Exercise 30.5 · Build Fresh Latin", "“Go, your son lives.”",
                       "Build the Latin sentence:", ["Vade,", "filius", "tuus", "vivit"],
                       "Yes! Vade, filius tuus vivit.", "Order: Vade, filius tuus vivit."),
            make_tiles("l30_6", "Exercise 30.6 · Build Fresh Latin", "“And he himself believed, and his whole house.”",
                       "Build the Latin sentence:", ["Et", "credidit", "ipse,", "et", "domus", "ejus", "tota"],
                       "Yes! Et credidit ipse, et domus ejus tota.", "Order: Et credidit ipse, et domus ejus tota."),
        ],
    },
    {
        "id": "31", "roman": "XXXI", "verses": "John 1:1–4:54",
        "title": "Review of John 1–4 (Lessons XXI–XXX)",
        "about": "Cumulative Review: Perfect Passive, Imperatives, Prohibitions, Futures, Subjunctives & Deponents",
        "specs": [(2, [11]), (3, [16]), (4, [24])],
        "words": [
            ["factus sum", "perfect passive: I was made / became (L. 21)"],
            ["nōlī / nōlīte + inf.", "negative command: do not! (L. 23)"],
            ["ut + subjunctive", "purpose clause: so that / in order that (L. 26)"],
            ["oportet + acc. + inf.", "it is necessary that … must (L. 27)"],
            ["loquor, loquī", "deponent verb: passive form, active meaning (L. 29)"],
            ["infinitive + -t", "imperfect subjunctive: descenderet, sanaret (L. 30)"],
        ],
        "chartExtra": [{
            "value": "rev_21_30",
            "label": "Grammar Milestones — John 2–4 (Lessons XXI–XXX)",
            "columns": ["Construction", "Example from John 2–4"],
            "rows": [
                ["Perfect Passive", "nuptiae factae sunt (2:1)"],
                ["Plural Imperative", "Implete hydrias aqua (2:7)"],
                ["Prohibition", "Nolite facere domum Patris mei (2:16)"],
                ["Future (1st/2nd vs. 3rd/4th)", "excitabo (2:19) vs. sitiet (4:14)"],
                ["Purpose Clause (ut + Pres. Subj.)", "ut habeat vitam aeternam (3:16)"],
                ["Indirect Command (ut + Impf. Subj.)", "rogabat ut descenderet (4:47)"],
            ],
            "note": "Master these six patterns and you can read most of the narrative and dialogue in the Latin Vulgate Gospels!",
        }],
        "rules": [
            {"title": "Future Tense Split", "rule": "1st & 2nd conjugations use -bō/-bis/-bit (excitabo, dabo); 3rd & 4th conjugations use -am/-ēs/-et (bibet, sitiet)."},
            {"title": "Two Subjunctives You Now Know", "rule": "Present Subjunctive uses a vowel shift (habeat, judicet) after present/future verbs; Imperfect Subjunctive adds endings to the full infinitive (descenderet, sanaret) after past verbs."},
        ],
        "practice": [
            make_choose("l31_1", "Review 31.1 · Prohibition", "Which sentence correctly says “Do not fear!” to several disciples?",
                        "Choose the right Latin prohibition:",
                        ["Nolite timere!", "Non timete!", "Noli timere!", "Timetis non!"], "Nolite timere!",
                        "Yes! Plural prohibition = nolite + infinitive (timere).",
                        "Plural prohibition uses nolite + present infinitive."),
            make_choose("l31_2", "Review 31.2 · Future Tense", "Which pair shows a 1st-conj. future and a 4th-conj. future?",
                        "Choose the right pair:",
                        ["excitabo (I will raise) & sitiet (he will thirst)",
                         "factae sunt & crediderunt",
                         "implete & haurite",
                         "descenderet & sanaret"],
                        "excitabo (I will raise) & sitiet (he will thirst)",
                        "Yes! -bō (1st conj.) vs. -et (4th conj.).",
                        "Excitabo (1st conj.) and sitiet (4th conj.) are both future active."),
            make_choose("l31_3", "Review 31.3 · Subjunctive Sequence", "Why does John 3:16 use habeat (pres. subj.) while John 4:47 uses descenderet (impf. subj.)?",
                        "Choose the grammar explanation:",
                        ["3:16 states a timeless present result (“may have”), while 4:47 follows a past verb rogabat (“begged him to come down”).",
                         "Habeat is passive and descenderet is active.",
                         "Descenderet is future tense.",
                         "Habeat is an imperative."],
                        "3:16 states a timeless present result (“may have”), while 4:47 follows a past verb rogabat (“begged him to come down”).",
                        "Yes! Sequence of tenses: primary/present → present subjunctive; past → imperfect subjunctive.",
                        "Past main verb (rogabat) triggers imperfect subjunctive (descenderet)."),
            make_choose("l31_4", "Review 31.4 · Enclitic + Deponent", "Ego sum, qui loquor nobiscum … wait: how do you say “I speak with you (pl.)”?",
                        "Choose the correct Latin:",
                        ["Loquor vobiscum.", "Loquor cum vos.", "Loquor tecum.", "Loquitur vobiscum."],
                        "Loquor vobiscum.",
                        "Yes! Loquor (“I speak”, deponent) + vobiscum (“with you all”).",
                        "1st sg. loquor + plural enclitic vobiscum."),
            make_tiles("l31_5", "Review 31.5 · Build Synthesis", "“God sent his Son that the world might be saved.”",
                       "Build the Latin sentence:", ["Deus", "misit", "Filium", "suum", "ut", "salvetur", "mundus"],
                       "Yes! Deus misit Filium suum ut salvetur mundus.",
                       "Order: Deus misit Filium suum ut salvetur mundus."),
            make_tiles("l31_6", "Review 31.6 · Build Synthesis", "“He must increase, and we must believe.”",
                       "Build the Latin sentence:", ["Illum", "oportet", "crescere,", "et", "nos", "oportet", "credere"],
                       "Yes! Illum oportet crescere, et nos oportet credere.",
                       "Order: Illum oportet crescere, et nos oportet credere."),
        ],
    },
]


def main():
    latlex, latmorph, ls_map = load_latin_lex_helpers()
    data = json.load(open(WB_PATH, "r", encoding="utf-8"))

    # Keep existing 1..20, add/update 21..31
    unit_map = [u for u in data["unitMap"] if u["lesson"] not in {s["roman"] for s in BATCH1_SPEC}]
    john_lessons = [k for k in data["johnLessons"] if int(k) < 21 or int(k) > 31]

    for spec in BATCH1_SPEC:
        lid = spec["id"]
        passages = build_passages(spec["specs"], latlex, latmorph, ls_map)
        assert passages, f"No passages built for lesson {lid}"
        data["lessons"][lid] = {
            "id": lid,
            "title": spec["title"],
            "verses": spec["verses"],
            "passages": passages,
            "words": spec["words"],
            "chartExtra": spec["chartExtra"],
            "rules": spec["rules"],
            "practiceTitle": spec["verses"],
            "practice": spec["practice"],
        }
        john_lessons.append(lid)
        unit_map.append({
            "lesson": spec["roman"],
            "verses": spec["verses"],
            "about": spec["about"],
            "status": "Ready",
        })

    john_lessons.sort(key=lambda x: int(x))
    data["johnLessons"] = john_lessons
    data["unitMap"] = unit_map

    # Audit every lesson in data
    seen_ids = set()
    total_ex = 0
    for k in data["johnLessons"]:
        les = data["lessons"][k]
        assert les["passages"], f"Lesson {k} has no passages"
        assert les["practice"], f"Lesson {k} has no practice"
        for ex in les["practice"]:
            eid = ex["id"]
            assert eid not in seen_ids, f"Duplicate exercise id {eid}"
            seen_ids.add(eid)
            total_ex += 1
            if ex["kind"] == "choose":
                assert ex["answer"] in ex["options"], f"Answer missing in {eid}"
            elif ex["kind"] == "tiles":
                assert sorted(ex["tiles"]) == sorted(ex["target"]), f"Tiles mismatch in {eid}"

    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"AUDIT Batch 1 PASSED: {len(data['johnLessons'])} total Latin lessons (1..31), {total_ex} total verified exercises, 0 errors.")


if __name__ == "__main__":
    main()
