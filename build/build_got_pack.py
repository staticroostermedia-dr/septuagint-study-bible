#!/usr/bin/env python3
"""Build the Gothic (Wulfila, 4th c. AD) Language Pack for dev-site.
Outputs:
  data/got/index.json
  data/got/lex.json
  data/got/<Book>/<Ch>.json
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "got")

LEX_RAW = {
    "atta": ["atta", "father", "noun", "Gothic intimate word for 'father' (cf. Turkish/Hungarian/Indo-European 'daddy/father')."],
    "unsar": ["unsar", "our", "pronoun", "Cognate with Old English ūre, German unser."],
    "þu": ["þu", "thou, you (sg.)", "pronoun", "Identical to Old English þū!"],
    "in": ["in", "in, into", "preposition", "Cognate with English 'in'."],
    "himins": ["himins", "heaven", "noun", "Cognate with Old English heofon, German Himmel."],
    "weihnan": ["weihnan", "to be hallowed, made holy", "verb", "weihnai (3sg. optative) = 'may it be hallowed'; cf. German weihen."],
    "namo": ["namo", "name", "noun", "Cognate with Old English nama, Latin nōmen, Greek ὄνομα."],
    "þeins": ["þeins", "thy, your (sg.)", "pronoun", "Cognate with Old English þīn."],
    "qiman": ["qiman", "to come", "verb", "qimai (3sg. optative) = 'may it come'; cognate with English 'come'."],
    "þiudinassus": ["þiudinassus", "kingdom, reign", "noun", "From þiudans ('king', lit. 'leader of the people')."],
    "wairþan": ["wairþan", "to become, happen, be done", "verb", "Cognate with Old English ġeweorþan, German werden."],
    "wilja": ["wilja", "will, desire", "noun", "Cognate with Old English willa, Modern English 'will'."],
    "swe": ["swe", "as, just as", "conjunction", "Cognate with Old English swā ('so / as')."],
    "jah": ["jah", "and, also", "conjunction", "Standard Gothic conjunction for 'and'."],
    "ana": ["ana", "on, upon", "preposition", "Cognate with English 'on', Greek ἀνά."],
    "airþa": ["airþa", "earth", "noun", "Cognate with Old English eorþe, Modern English 'earth'."],
    "hlaifs": ["hlaifs", "bread, loaf", "noun", "Cognate with Old English hlāf, Modern English 'loaf'!"],
    "sinteinan": ["sinteins", "daily, continual", "adjective", "Translates Greek ἐπιούσιος ('daily')."],
    "giban": ["giban", "to give", "verb", "gif (impv. 2sg.) = 'give!'; cognate with English 'give'."],
    "unsis": ["weis / unsis", "we / us", "pronoun", "Cognate with Old English wē / ūs."],
    "himma": ["hita / himma", "this", "pronoun", "himma daga = 'on this day (today)'."],
    "dags": ["dags", "day", "noun", "Cognate with Old English dæġ, Modern English 'day'."],
    "afletan": ["afletan", "to forgive, let go", "verb", "af- ('off') + letan ('let')."],
    "þatei": ["þatei", "that, what", "pronoun", "Relative/conjunction combining þata + ei."],
    "skulan": ["skulan", "to owe, ought, shall", "verb", "skulans sijaima = 'we are debtors'; cognate with English 'shall'."],
    "wisan": ["wisan", "to be", "verb", "Cognate with Old English wesan ('was / were')."],
    "swaswe": ["swaswe", "just as, even as", "conjunction", "swa + swe."],
    "skula": ["skula", "debtor", "noun", "skulam unsaraim = 'our debtors'."],
    "ni": ["ni", "not", "adverb", "Cognate with Old English ne."],
    "briggan": ["briggan", "to bring, lead", "verb", "Spelled gg for /ng/ (like Greek γγ)! Modern English 'bring'."],
    "fraistubni": ["fraistubni", "temptation, trial", "noun", "From fraisan ('to test, tempt')."],
    "ak": ["ak", "but", "conjunction", "Cognate with Old English ac ('but')!"],
    "lausjan": ["lausjan", "to deliver, loose, free", "verb", "Cognate with Old English ālȳsan, Modern English 'loose'."],
    "af": ["af", "from, of", "preposition", "Cognate with Old English of, Modern English 'of / off'."],
    "ubils": ["ubils", "evil", "adjective", "Cognate with Old English yfel, Modern English 'evil'."],
    "unte": ["unte", "for, because", "conjunction", "Opens the Gothic doxology of the Lord's Prayer!"],
    "þiudangardi": ["þiudangardi", "kingdom", "noun", "Literally 'king's-yard / realm'."],
    "mahts": ["mahts", "power, might", "noun", "Cognate with English 'might'."],
    "wulþus": ["wulþus", "glory", "noun", "Cognate with Old English wuldor ('glory')!"],
    "aiws": ["aiws", "age, eternity", "noun", "in aiwins = 'forever'; cognate with Greek αἰών, Latin aevum."],
    "amen": ["amen", "amen", "interjection", "From Hebrew אָמֵן via Greek ἀμήν."],
    # Luke 2 (Nativity — preserved in Codex Argenteus!)
    "hairdeis": ["hairdeis", "shepherd", "noun", "Cognate with Old English hyrde, Modern English 'shepherd'."],
    "sa": ["sa / so / þata", "the, that", "pronoun", "Cognate with Old English sē / sēo / þæt."],
    "land": ["land", "region, land, country", "noun", "Modern English 'land'."],
    "þairhwakan": ["þairhwakan", "to keep watch through the night", "verb", "þairh ('through') + wakan ('wake/watch')."],
    "nahts": ["nahts", "night", "noun", "Cognate with Old English niht, Modern English 'night'."],
    "hairda": ["hairda", "flock, herd", "noun", "Cognate with Old English heord, Modern English 'herd'."],
    "aggilus": ["aggilus", "angel", "noun", "Loanword from Greek ἄγγελος (gg = /ng/)."],
    "frauja": ["frauja", "Lord", "noun", "Gothic word for Lord (cf. German Frau, originally 'lady/lord')."],
    "standan": ["standan", "to stand", "verb", "Modern English 'stand'."],
    "guþ": ["Guþ", "God", "noun", "Cognate with Old English God, Modern English 'God'."],
    "biskainan": ["biskainan", "to shine around", "verb", "bi- + skeinan ('shine')."],
    "ogan": ["ogan", "to fear", "verb", "Cognate with Old English eġe, Modern English 'awe'."],
    "agis": ["agis", "fear, awe", "noun", "Modern English 'awe'."],
    "mikils": ["mikils", "great, much", "adjective", "Cognate with Old English miċel, Greek μέγας."],
    "qiþan": ["qiþan", "to say, speak", "verb", "Cognate with Old English cweþan ('quoth')."],
    "du": ["du", "to", "preposition", "Cognate with English 'to'."],
    "sai": ["sai", "behold! lo!", "interjection", "Standard Gothic translation of Greek ἰδού / Latin ecce."],
    "spillon": ["spillon", "to proclaim, tell good news", "verb", "Related to Old English god-spell ('Gospel')!"],
    "faheds": ["faheds", "joy, gladness", "noun", "From faginon ('to rejoice')."],
    "managei": ["managei", "people, multitude", "noun", "Related to Modern English 'many'."],
    "gabairan": ["gabairan", "to bear, give birth to", "verb", "ga- + bairan ('bear'); gabaurans = 'born'."],
    "nasjands": ["Nasjands", "Savior", "noun", "From nasjan ('to save, heal')."],
    "xristus": ["Xristus", "Christ", "noun", "From Greek Χριστός."],
    "baurgs": ["baurgs", "city, town", "noun", "Cognate with English '-burgh / borough', German Burg."],
    "daweid": ["Daweid", "David", "noun", "King David."],
    "hauhista": ["hauhista", "highest", "adjective", "Superlative of hauhs ('high'); in hauhistam = 'in the highest'."],
    "gawairþi": ["gawairþi", "peace", "noun", "Gothic word for peace (εἰρήνη / pāx)."],
    "manna": ["manna", "person, man", "noun", "Cognate with Old English mann, Modern English 'man'."],
    "goþs": ["goþs", "good", "adjective", "Cognate with Old English gōd, Modern English 'good'."],
}

LEX_IDS = {}
LEX_OUT = {}
for idx, (k, v) in enumerate(LEX_RAW.items(), start=1):
    LEX_IDS[k] = idx
    LEX_OUT[str(idx)] = v

def tok(surface, key, morph=""):
    if key not in LEX_IDS:
        raise KeyError(f"Unknown Gothic lex key: {key}")
    return [surface, LEX_IDS[key], morph]

CHAPTERS = [
    ("Matt", "6", "Matthew 6", "The Gothic Lord’s Prayer (Codex Argenteus, vv. 9–13)",
     "Wulfila’s Gothic Bible (4th c. AD, Codex Argenteus; public domain). The oldest surviving Germanic Bible text — compare side-by-side with Old English, Greek, or Latin!",
     [
        [9, [
            tok("Atta", "atta", "voc. sg."), tok("unsar", "unsar", "voc. sg."),
            tok("þu", "þu", "nom. sg."), tok("in", "in", "prep. + dat."),
            tok("himinam,", "himins", "dat. pl."), tok("weihnai", "weihnan", "opt. 3sg."),
            tok("namo", "namo", "nom. sg."), tok("þein.", "þeins", "nom. sg."),
        ], "Our Father, thou in heaven, hallowed be thy name."],
        [10, [
            tok("Qimai", "qiman", "opt. 3sg."), tok("þiudinassus", "þiudinassus", "nom. sg."),
            tok("þeins.", "þeins", "nom. sg."), tok("Wairþai", "wairþan", "opt. 3sg."),
            tok("wilja", "wilja", "nom. sg."), tok("þeins,", "þeins", "nom. sg."),
            tok("swe", "swe", "conj."), tok("in", "in", "prep. + dat."),
            tok("himina", "himins", "dat. sg."), tok("jah", "jah", "conj."),
            tok("ana", "ana", "prep. + dat."), tok("airþai.", "airþa", "dat. sg."),
        ], "May thy kingdom come. May thy will be done, as in heaven also on earth."],
        [11, [
            tok("Hlaif", "hlaifs", "acc. sg."), tok("unsarana", "unsar", "acc. sg."),
            tok("þana", "sa", "acc. sg."), tok("sinteinan", "sinteinan", "acc. sg."),
            tok("gif", "giban", "impv. 2sg."), tok("unsis", "unsis", "dat. pl."),
            tok("himma", "himma", "dat. sg."), tok("daga.", "dags", "dat. sg."),
        ], "Give us this day our daily bread."],
        [12, [
            tok("Jah", "jah", "conj."), tok("aflet", "afletan", "impv. 2sg."),
            tok("unsis", "unsis", "dat. pl."), tok("þatei", "þatei", "rel."),
            tok("skulans", "skulan", "nom. pl."), tok("sijaima,", "wisan", "opt. 1pl."),
            tok("swaswe", "swaswe", "conj."), tok("jah", "jah", "conj."),
            tok("weis", "unsis", "nom. pl."), tok("afletam", "afletan", "pres. 1pl."),
            tok("þaim", "sa", "dat. pl."), tok("skulam", "skula", "dat. pl."),
            tok("unsaraim.", "unsar", "dat. pl."),
        ], "And forgive us what we owe, just as we also forgive our debtors."],
        [13, [
            tok("Jah", "jah", "conj."), tok("ni", "ni", "neg."),
            tok("briggais", "briggan", "opt. 2sg."), tok("uns", "unsis", "acc. pl."),
            tok("in", "in", "prep. + dat."), tok("fraistubnjai,", "fraistubni", "dat. sg."),
            tok("ak", "ak", "conj."), tok("lausei", "lausjan", "impv. 2sg."),
            tok("uns", "unsis", "acc. pl."), tok("af", "af", "prep. + dat."),
            tok("þamma", "sa", "dat. sg."), tok("ubilin;", "ubils", "dat. sg."),
            tok("unte", "unte", "conj."), tok("þeina", "þeins", "nom. sg."),
            tok("ist", "wisan", "pres. 3sg."), tok("þiudangardi", "þiudangardi", "nom. sg."),
            tok("jah", "jah", "conj."), tok("mahts", "mahts", "nom. sg."),
            tok("jah", "jah", "conj."), tok("wulþus", "wulþus", "nom. sg."),
            tok("in", "in", "prep. + acc."), tok("aiwins.", "aiws", "acc. pl."),
            tok("Amen.", "amen", "interj."),
        ], "And bring us not into temptation, but deliver us from the evil one; for thine is the kingdom and the power and the glory forever. Amen."],
     ]),

    ("Luke", "2", "Luke 2", "The Nativity (Codex Argenteus, vv. 8–14)",
     "Wulfila’s Gothic Bible (4th c. AD, Codex Argenteus; public domain). Preserved in silver ink on purple parchment!",
     [
        [8, [
            tok("Jah", "jah", "conj."), tok("hairdjos", "hairdeis", "nom. pl."),
            tok("wesun", "wisan", "past 3pl."), tok("in", "in", "prep. + dat."),
            tok("þamma", "sa", "dat. sg."), tok("samin", "sa", "dat. sg."),
            tok("landa,", "land", "dat. sg."), tok("þairhwakandans", "þairhwakan", "pres. part."),
            tok("nahts", "nahts", "gen. sg."), tok("ufaro", "ana", "prep."),
            tok("hairdai", "hairda", "dat. sg."), tok("seinai.", "unsar", "dat. sg."),
        ], "And shepherds were in that same region, keeping watch by night over their flock."],
        [9, [
            tok("Jah", "jah", "conj."), tok("aggilus", "aggilus", "nom. sg."),
            tok("fraujins", "frauja", "gen. sg."), tok("anaqam", "qiman", "past 3sg."),
            tok("ins,", "unsis", "acc. pl."), tok("jah", "jah", "conj."),
            tok("wulþus", "wulþus", "nom. sg."), tok("fraujins", "frauja", "gen. sg."),
            tok("biskain", "biskainan", "past 3sg."), tok("ins,", "unsis", "acc. pl."),
            tok("jah", "jah", "conj."), tok("ohtedun", "ogan", "past 3pl."),
            tok("agisa", "agis", "dat. sg."), tok("mikilamma.", "mikils", "dat. sg."),
        ], "And an angel of the Lord came upon them, and the glory of the Lord shone around them, and they feared with great awe."],
        [10, [
            tok("Jah", "jah", "conj."), tok("qaþ", "qiþan", "past 3sg."),
            tok("du", "du", "prep. + dat."), tok("im", "unsis", "dat. pl."),
            tok("sa", "sa", "nom. sg."), tok("aggilus:", "aggilus", "nom. sg."),
            tok("Ni", "ni", "neg."), tok("ogeþ;", "ogan", "impv. 2pl."),
            tok("sai,", "sai", "interj."), tok("spillo", "spillon", "pres. 1sg."),
            tok("izwis", "unsis", "dat. pl."), tok("fahed", "faheds", "acc. sg."),
            tok("mikila.", "mikils", "acc. sg."),
        ], "And the angel said to them: Fear not; behold, I proclaim to you great joy."],
        [11, [
            tok("Þatei", "þatei", "conj."), tok("gabaurans", "gabairan", "past part."),
            tok("ist", "wisan", "pres. 3sg."), tok("izwis", "unsis", "dat. pl."),
            tok("himma", "himma", "dat. sg."), tok("daga", "dags", "dat. sg."),
            tok("Nasjands,", "nasjands", "nom. sg."), tok("saei", "sa", "rel."),
            tok("ist", "wisan", "pres. 3sg."), tok("Xristus", "xristus", "nom. sg."),
            tok("Frauja,", "frauja", "nom. sg."), tok("in", "in", "prep. + dat."),
            tok("baurg", "baurgs", "dat. sg."), tok("Daweidis.", "daweid", "gen. sg."),
        ], "For born to you this day is a Savior, who is Christ the Lord, in the city of David."],
        [14, [
            tok("Wulþus", "wulþus", "nom. sg."), tok("in", "in", "prep. + dat."),
            tok("hauhistjam", "hauhista", "dat. pl."), tok("Guda,", "guþ", "dat. sg."),
            tok("jah", "jah", "conj."), tok("ana", "ana", "prep. + dat."),
            tok("airþai", "airþa", "dat. sg."), tok("gawairþi", "gawairþi", "nom. sg."),
            tok("in", "in", "prep. + dat."), tok("mannam", "manna", "dat. pl."),
            tok("godis", "goþs", "gen. sg."), tok("wiljins.", "wilja", "gen. sg."),
        ], "Glory to God in the highest, and on earth peace among people of good will."],
     ]),
]

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "lex.json"), "w", encoding="utf-8") as f:
    json.dump(LEX_OUT, f, ensure_ascii=False, separators=(",", ":"))

index_items = []
total_words = 0
for book, ch, title, sub, note, verses in CHAPTERS:
    bdir = os.path.join(OUT, book)
    os.makedirs(bdir, exist_ok=True)
    with open(os.path.join(bdir, f"{ch}.json"), "w", encoding="utf-8") as f:
        json.dump({"book": book, "ch": ch, "title": title, "sub": sub, "note": note, "verses": verses}, f, ensure_ascii=False, separators=(",", ":"))
    index_items.append({"key": f"{book}/{ch}", "book": book, "ch": ch, "title": title, "sub": sub})
    total_words += sum(len(v[1]) for v in verses)

with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"lang": "got", "name": "Gothic (Wulfila)", "dir": "ltr", "chapters": index_items}, f, ensure_ascii=False, indent=2)

print(f"Built Gothic pack: {len(CHAPTERS)} chapters, {len(LEX_OUT)} lemmas, {total_words} tagged words (100% coverage).")
