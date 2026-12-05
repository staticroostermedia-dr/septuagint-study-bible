#!/usr/bin/env python3
"""
Build workbook/data/old_english_unit1.json — 5-lesson Old English (Anglo-Saxon)
Gateway Workbook grounded in Henry Sweet's 'An Anglo-Saxon Primer' (1882, public domain):
  Lessons 1–4: The Old English Lord's Prayer (Fæder ūre, West Saxon c. 1000 AD)
  Lesson 5:    West Saxon Gospel of John 1:1–5 ("On fruman wæs Word...")
"""
import json
import shutil

OUT_GAL = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook/workbook/data/old_english_unit1.json"
OUT_CLS = "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/workbook/data/old_english_unit1.json"

PROPER = {"Gode", "God"}


def norm_tile(w: str) -> str:
    return w if w in PROPER else w.lower()


def tok(ref, pairs):
    return {"ref": ref, "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs]}


def choose(qid, ref, oe, options, answer):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": oe,
        "prompt": "Translate into Modern English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {oe} = {answer}",
        "no": f"Check the Old English: {oe} = {answer}",
    }


def tiles(qid, ref, english, target, clauses):
    nt = [norm_tile(w) for w in target]
    joined = " ".join(target)
    return {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Old English:",
        "tiles": list(nt),
        "target": list(nt),
        "yes": f"Yes. {joined}.",
        "no": f"Order: {joined}.",
        "clauses": [[[norm_tile(w) for w in grp] for grp in cl] for cl in clauses],
    }


def main():
    lessons = {}

    lessons["1"] = {
        "id": "1",
        "title": "Fæder ūre, þū þe eart on heofonum “Our Father in heaven”",
        "verses": "Fæder ūre · Part 1",
        "passages": [
            tok("West Saxon Matt 6:9a", [
                ("Fæder", "Father (voc. sg.)", " "), ("ūre", "our (gen. pl. poss.)", ", "),
                ("þū", "thou / you (nom. sg.)", " "), ("þe", "who (indecl. rel. particle)", " "),
                ("eart", "art / are (2nd sg. pres. of bēon)", " "),
                ("on", "in (+ dat.)", " "), ("heofonum", "the heavens (dat. pl.)", ","),
            ]),
        ],
        "words": [
            ["fæder (m.)", "father (æ = “a” in “cat”)"],
            ["ūre", "our (possessive)"],
            ["þū", "thou, you (singular; þ = “th”)"],
            ["þe", "who, which, that (relative particle)"],
            ["eart", "art, are (2nd sg. of bēon / wesan “to be”)"],
            ["on (+ dat.)", "in, on"],
            ["heofon, -es (m., dat. pl. heofonum)", "heaven, sky"],
        ],
        "chartExtra": [
            {
                "value": "oe_letters",
                "label": "Three Old English Letters You Already Know the Sound Of",
                "columns": ["Letter", "Name & Sound"],
                "rows": [
                    ["æ / Æ", "Ash — “a” as in “cat” (fæder, wæs)"],
                    ["þ / Þ", "Thorn — “th” as in “thin” or “this” (þū, þīn)"],
                    ["ð / Ð", "Eth — also “th” (used interchangeably with þ: gewurðe)"],
                ],
                "note": "Old English (c. 450–1100 AD) is the ancestor of Modern English — once you recognize æ, þ, and ð, you can hear the familiar words immediately!",
            }
        ],
        "rules": [
            {
                "title": "Old English Had Cases Just Like Greek and Latin!",
                "rule": "In on heofonum (“in the heavens”), the ending -um is the dative plural — Old English inflected nouns for nominative, accusative, genitive, and dative cases just like Latin and Greek.",
            },
            {
                "title": "Þū þe (“Thou Who”)",
                "rule": "Old English combines the pronoun þū (“you/thou”) with the indeclinable relative particle þe (“who”) to form “who art in heaven.”",
            },
        ],
        "practiceTitle": "Fæder ūre · Part 1",
        "practice": [
            choose("oe1_1", "Exercise 1.1", "Fæder ūre, þū þe eart on heofonum.",
                   ["Our Father, who art in heaven.",
                    "Our Father came from heaven.",
                    "The Father of earth and heaven.",
                    "Give thanks to our Father in heaven."],
                   "Our Father, who art in heaven."),
            choose("oe1_2", "Exercise 1.2", "on heofonum",
                   ["in the heavens", "from heaven", "on earth", "above the sky"],
                   "in the heavens"),
            tiles("oe1_3", "Exercise 2.1", "Our Father, who art in heaven.",
                  ["fæder", "ūre", "þū", "þe", "eart", "on", "heofonum"],
                  [[["fæder", "ūre"]], [["þū", "þe", "eart", "on", "heofonum"]]]),
        ],
    }

    lessons["2"] = {
        "id": "2",
        "title": "Sī þīn nama gehālgod “Hallowed be thy name”",
        "verses": "Fæder ūre · Part 2",
        "passages": [
            tok("West Saxon Matt 6:9b–10", [
                ("sī", "may [it] be (3rd sg. pres. subj. of bēon)", " "),
                ("þīn", "thy / your", " "), ("nama", "name (nom. sg.)", " "),
                ("gehālgod", "hallowed / made holy (past part.)", ". "),
                ("Tōbecume", "may [it] come (3rd sg. pres. subj.)", " "),
                ("þīn", "your", " "), ("rīce", "kingdom (nom. sg. neut.)", ". "),
                ("Gewurðe", "may [it] be done / come to pass (3rd sg. pres. subj.)", " "),
                ("þīn", "your", " "), ("willa", "will (nom. sg.)", ", "),
                ("on", "on", " "), ("eorðan", "earth (dat. sg.)", " "),
                ("swā swā", "just as", " "), ("on", "in", " "),
                ("heofonum", "heaven (dat. pl.)", "."),
            ]),
        ],
        "words": [
            ["sī", "may be (present subjunctive of bēon “to be”)"],
            ["þīn", "thy, your (singular)"],
            ["nama, -an (m.)", "name (weak declension)"],
            ["gehālgod", "hallowed, sanctified (prefix ge- marks past participle!)"],
            ["tōbecuman", "to arrive, come"],
            ["rīce, -es (n.)", "kingdom, realm (cf. German Reich, English “bishop-ric”)"],
            ["geweorðan (subj. gewurðe)", "to happen, become, be done"],
            ["eorðe, -an (f.)", "earth (dative singular eorðan)"],
            ["swā swā", "just as, so as"],
        ],
        "chartExtra": [
            {
                "value": "oe_subj",
                "label": "Subjunctive Wishes in Old English (-e)",
                "columns": ["Old English", "Meaning"],
                "rows": [
                    ["sī þīn nama gehālgod", "may your name be hallowed!"],
                    ["tōbecume þīn rīce", "may your kingdom come!"],
                    ["gewurðe þīn willa", "may your will be done!"],
                ],
                "note": "Just like Latin (sanctificetur, adveniat, fiat), Old English uses the present subjunctive (ending in -e, or irregular sī) for prayers and wishes!",
            }
        ],
        "rules": [
            {
                "title": "The Past Participle Prefix ge- (gehālgod)",
                "rule": "Old English regularly adds ge- to form past participles (ge-hālgod = “hallowed”) — identical to Modern German ge- (geheiligt) and archaic English “y-clept”!",
            },
            {
                "title": "Weak Nouns Ending in -a / -e (nama, willa, eorðe)",
                "rule": "Old English “weak” nouns end in -a (masculine: nama, willa) or -e (feminine: eorðe) in the nominative, and take -an in the other singular cases (on eorðan = “on earth”).",
            },
        ],
        "practiceTitle": "Fæder ūre · Part 2",
        "practice": [
            choose("oe2_1", "Exercise 1.1", "Sī þīn nama gehālgod. Tōbecume þīn rīce.",
                   ["Hallowed be your name. Your kingdom come.",
                    "Your name is holy in heaven.",
                    "Your kingdom has arrived on earth.",
                    "Let us praise your holy name."],
                   "Hallowed be your name. Your kingdom come."),
            choose("oe2_2", "Exercise 1.2", "Gewurðe þīn willa, on eorðan swā swā on heofonum.",
                   ["Your will be done, on earth as it is in heaven.",
                    "Your will was made in heaven before earth.",
                    "Heaven and earth are your kingdom.",
                    "Do your will on earth today."],
                   "Your will be done, on earth as it is in heaven."),
            tiles("oe2_3", "Exercise 2.1", "Hallowed be your name.",
                  ["sī", "þīn", "nama", "gehālgod"],
                  [[["sī", "þīn", "nama", "gehālgod"]]]),
            tiles("oe2_4", "Exercise 2.2", "Your kingdom come.",
                  ["tōbecume", "þīn", "rīce"],
                  [[["tōbecume", "þīn", "rīce"]]]),
        ],
    }

    lessons["3"] = {
        "id": "3",
        "title": "Ūrne gedæghwāmlīcan hlāf syle ūs tō dæg “Our daily bread”",
        "verses": "Fæder ūre · Part 3",
        "passages": [
            tok("West Saxon Matt 6:11", [
                ("Ūrne", "our (acc. sg. masc.)", " "),
                ("gedæghwāmlīcan", "daily (acc. sg. masc.)", " "),
                ("hlāf", "loaf / bread (acc. sg. masc.)", " "),
                ("syle", "give! (2nd sg. impv. of sellan)", " "),
                ("ūs", "to us (dat. pl.)", " "),
                ("tō", "to / for", " "), ("dæg", "day [today] (dat. sg.)", "."),
            ]),
        ],
        "words": [
            ["ūrne", "our (masculine accusative singular: -ne!)"],
            ["gedæghwāmlīc", "daily (dæg “day” + hwām “every” + līc “-ly”)"],
            ["hlāf, -es (m.)", "bread, loaf (source of Modern English “loaf” & “lord” = hlāf-weard!)"],
            ["sellan (impv. syle)", "to give, hand over (later shifted to “sell”!)"],
            ["ūs", "to us / us (dative & accusative plural)"],
            ["tō dæg", "today (literally “for [this] day”)"],
        ],
        "chartExtra": [
            {
                "value": "oe_acc_ne",
                "label": "Masculine Accusative Singular (-ne)",
                "columns": ["Case", "Form of “our” (ūre)"],
                "rows": [
                    ["Nominative / Voc.", "ūre fæder (“our Father”)"],
                    ["Accusative Masc. Sg.", "ūrne hlāf (“our bread” — direct object!)"],
                    ["Accusative Plural", "ūre gyltas (“our debts/guilts”)"],
                ],
                "note": "The masculine accusative singular ending -ne on adjectives and pronouns (ūrne, þīnne, gōdne) is one of the easiest signals of a direct object in Old English!",
            }
        ],
        "rules": [
            {
                "title": "Fascinating Word History: hlāf → “Loaf” and “Lord”",
                "rule": "Old English hlāf meant “bread / loaf” — and a household master was the hlāf-weard (“loaf-ward / bread-guardian”), which shortened over centuries into Modern English “Lord”!",
            },
            {
                "title": "False Friend: sellan Meant “Give”",
                "rule": "In Old English, sellan (imperative syle) simply meant “to give / bestow” (with no money involved) — syle ūs tō dæg = “give us today.”",
            },
        ],
        "practiceTitle": "Fæder ūre · Part 3",
        "practice": [
            choose("oe3_1", "Exercise 1.1", "Ūrne gedæghwāmlīcan hlāf syle ūs tō dæg.",
                   ["Give us today our daily bread.",
                    "Sell us bread for the day.",
                    "We give thanks for our loaf today.",
                    "Our bread was given to us yesterday."],
                   "Give us today our daily bread."),
            choose("oe3_2", "Exercise 1.2", "syle ūs tō dæg",
                   ["give to us today", "forgive us today", "deliver us today", "lead us today"],
                   "give to us today"),
            tiles("oe3_3", "Exercise 2.1", "Give us today our daily bread.",
                  ["ūrne", "gedæghwāmlīcan", "hlāf", "syle", "ūs", "tō", "dæg"],
                  [[["ūrne", "gedæghwāmlīcan", "hlāf"]], [["syle", "ūs", "tō", "dæg"]]]),
        ],
    }

    lessons["4"] = {
        "id": "4",
        "title": "Forgyf ūs ūre gyltas · Ālȳs ūs of yfele “Forgive & deliver us”",
        "verses": "Fæder ūre · Parts 4–5",
        "passages": [
            tok("West Saxon Matt 6:12–13", [
                ("And", "and", " "), ("forgyf", "forgive! (2nd sg. impv.)", " "),
                ("ūs", "to us (dat. pl.)", " "), ("ūre", "our", " "),
                ("gyltas", "debts / guilts (acc. pl. masc.)", ", "),
                ("swā swā", "just as", " "), ("wē", "we", " "),
                ("forgyfað", "forgive (1st pl. pres.)", " "),
                ("ūrum", "to our (dat. pl.)", " "), ("gyltendum", "debtors / offenders (dat. pl.)", ". "),
                ("And", "and", " "), ("ne", "not", " "),
                ("gelǣd", "lead! (2nd sg. impv.)", " "), ("þū", "thou", " "),
                ("ūs", "us (acc. pl.)", " "), ("on", "into (+ acc.)", " "),
                ("costnunge", "temptation / testing (acc. sg.)", ", "),
                ("ac", "but", " "), ("ālȳs", "deliver / release! (2nd sg. impv.)", " "),
                ("ūs", "us", " "), ("of", "from (+ dat.)", " "),
                ("yfele", "evil (dat. sg. neut.)", "."),
            ]),
        ],
        "words": [
            ["forgyfan (impv. forgyf)", "to forgive"],
            ["gylt, -es (m., pl. gyltas)", "debt, guilt, trespass"],
            ["gyltend, -es (m., dat. pl. gyltendum)", "debtor, offender"],
            ["ne", "not (placed right before the verb!)"],
            ["gelǣdan (impv. gelǣd)", "to lead, bring"],
            ["costnung, -e (f.)", "testing, temptation"],
            ["ac", "but"],
            ["ālȳsan (impv. ālȳs)", "to loosen, free, deliver"],
            ["yfel, -es (n., dat. yfele)", "evil, harm"],
        ],
        "chartExtra": [
            {
                "value": "oe_pl_ath",
                "label": "Present Plural Verbs End in -að (forgyfað)",
                "columns": ["Person", "Old English Present"],
                "rows": [
                    ["1st pl. wē", "forgyfað (“we forgive”)"],
                    ["2nd pl. gē", "forgyfað (“you all forgive”)"],
                    ["3rd pl. hīe", "forgyfað (“they forgive”)"],
                ],
                "note": "Good news for beginners: in Old English, ALL THREE plural persons (we, you-all, they) share ONE single present-tense ending: -að!",
            }
        ],
        "rules": [
            {
                "title": "Dative Plural -um Everywhere (ūrum gyltendum)",
                "rule": "Notice how both the adjective ūrum (“our”) and the noun gyltendum (“debtors”) carry the unmistakable -um dative plural ending — just like on heofonum in Lesson 1!",
            },
            {
                "title": "Of + Dative = “From” (of yfele)",
                "rule": "In Old English, of meant “from / out of” (taking the dative case yfele) — so ālȳs ūs of yfele literally means “release/deliver us from evil.”",
            },
        ],
        "practiceTitle": "Fæder ūre · Parts 4–5",
        "practice": [
            choose("oe4_1", "Exercise 1.1", "And forgyf ūs ūre gyltas, swā swā wē forgyfað ūrum gyltendum.",
                   ["And forgive us our debts, just as we forgive our debtors.",
                    "And remember our debts as our debtors remember us.",
                    "Because we owe no debts, forgive our debtors.",
                    "And deliver us from our debtors."],
                   "And forgive us our debts, just as we forgive our debtors."),
            choose("oe4_2", "Exercise 1.2", "And ne gelǣd þū ūs on costnunge, ac ālȳs ūs of yfele.",
                   ["And lead us not into temptation, but deliver us from evil.",
                    "And lead us into testing so we may overcome evil.",
                    "Do not forgive evil in times of testing.",
                    "And guard us in heaven from evil."],
                   "And lead us not into temptation, but deliver us from evil."),
            tiles("oe4_3", "Exercise 2.1", "But deliver us from evil.",
                  ["ac", "ālȳs", "ūs", "of", "yfele"],
                  [[["ac", "ālȳs", "ūs"]], [["of", "yfele"]]]),
        ],
    }

    lessons["5"] = {
        "id": "5",
        "title": "On fruman wæs Word “In the beginning was the Word”",
        "verses": "West Saxon John 1:1–3",
        "passages": [
            tok("West Saxon John 1:1–3", [
                ("On", "in (+ dat.)", " "), ("fruman", "the beginning (dat. sg.)", " "),
                ("wæs", "was (3rd sg. past)", " "), ("Word", "the Word (nom. sg. neut.)", ", "),
                ("and", "and", " "), ("þæt", "that / the (neut. sg.)", " "), ("Word", "Word", " "),
                ("wæs", "was", " "), ("mid", "with (+ dat.)", " "), ("Gode", "God (dat. sg.)", ", "),
                ("and", "and", " "), ("God", "God (nom. sg.)", " "), ("wæs", "was", " "),
                ("þæt", "the", " "), ("Word", "Word", ". "),
                ("Þæt", "that [One]", " "), ("wæs", "was", " "), ("on", "in", " "),
                ("fruman", "the beginning", " "), ("mid", "with", " "), ("Gode", "God", ". "),
                ("Ealle", "all (nom. pl. neut.)", " "), ("þing", "things (nom. pl. neut.)", " "),
                ("wǣron", "were (3rd pl. past)", " "), ("geworhte", "made / wrought (past part.)", " "),
                ("þurh", "through (+ acc.)", " "), ("hyne", "him (acc. sg. masc.)", "."),
            ]),
        ],
        "words": [
            ["fruma, -an (m.)", "beginning, origin (dat. fruman)"],
            ["wæs / wǣron", "was / were (past tense of wesan “to be”)"],
            ["word, -es (n.)", "word (neuter noun, so it takes þæt!)"],
            ["mid (+ dat.)", "with, among (cf. German mit)"],
            ["God, -es (m., dat. Gode)", "God"],
            ["eall (pl. ealle)", "all"],
            ["þing, -es (n., pl. þing)", "thing, things (unchanged in plural!)"],
            ["wyrcan (past part. geworht)", "to work, make, fashion (→ Modern “wrought”)"],
            ["þurh (+ acc.)", "through"],
            ["hyne (= hine)", "him (accusative singular masculine)"],
        ],
        "chartExtra": [
            {
                "value": "oe_rosetta",
                "label": "The Gallicantus Rosetta Stone: John 1:1 Across 3 Languages",
                "columns": ["Language", "John 1:1"],
                "rows": [
                    ["Greek (1st c.)", "Ἐν ἀρχῇ ἦν ὁ λόγος, καὶ ὁ λόγος ἦν πρὸς τὸν θεόν…"],
                    ["Latin (4th c.)", "In principio erat Verbum, et Verbum erat apud Deum…"],
                    ["Old English (10th c.)", "On fruman wæs Word, and þæt Word wæs mid Gode…"],
                ],
                "note": "Congratulations! You just read the exact same opening verse in Greek, Latin, and Old English — noticing how all three use cases (dative fruman / Gode, ablative principio, dative ἀρχῇ)!",
            }
        ],
        "rules": [
            {
                "title": "Why þæt Word Uses “That”",
                "rule": "Old English had grammatical gender: word is NEUTER, so its definite article (“the / that”) is þæt (masculine is sē, feminine is sēo) — just like Greek τό and Latin hoc!",
            },
            {
                "title": "Mid + Dative (mid Gode)",
                "rule": "In Old English, mid meant “with” (like German mit), whereas wið meant “against” (preserved in Modern English “withstand” = stand against!).",
            },
        ],
        "practiceTitle": "West Saxon John 1:1–3",
        "practice": [
            choose("oe5_1", "Exercise 1.1", "On fruman wæs Word, and þæt Word wæs mid Gode, and God wæs þæt Word.",
                   ["In the beginning was the Word, and the Word was with God, and God was the Word.",
                    "In the beginning God spoke a word from heaven.",
                    "The Word came from God at the end of time.",
                    "All words were made by God in the beginning."],
                   "In the beginning was the Word, and the Word was with God, and God was the Word."),
            choose("oe5_2", "Exercise 1.2", "Ealle þing wǣron geworhte þurh hyne.",
                   ["All things were made through him.",
                    "He worked on all things with them.",
                    "All things were spoken by him.",
                    "Nothing was made without him."],
                   "All things were made through him."),
            tiles("oe5_3", "Exercise 2.1", "In the beginning was the Word, and the Word was with God.",
                  ["on", "fruman", "wæs", "word", "and", "þæt", "word", "wæs", "mid", "Gode"],
                  [[["on", "fruman", "wæs", "word"]], [["and", "þæt", "word", "wæs", "mid", "Gode"]]]),
        ],
    }

    data = {
        "version": 1,
        "lang": "ang",
        "langLabel": "Old English",
        "storageKey": "gallicantus-wb-oe-v1",
        "title": "Reading Old English (Anglo-Saxon)",
        "summary": "5-lesson inductive Old English gateway workbook: Fæder ūre (Lord’s Prayer) & West Saxon John 1:1–3 (grounded in Henry Sweet, 1882).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": ["1", "2", "3", "4", "5"],
        "unitMap": [
            {"lesson": "I", "verses": "Fæder ūre 1", "about": "Fæder ūre, þū þe eart on heofonum — æ/þ/ð, dative plural -um", "status": "Ready"},
            {"lesson": "II", "verses": "Fæder ūre 2", "about": "Sī þīn nama gehālgod — subjunctive wishes & ge- participles", "status": "Ready"},
            {"lesson": "III", "verses": "Fæder ūre 3", "about": "Ūrne gedæghwāmlīcan hlāf syle ūs — acc. -ne, hlāf & sellan", "status": "Ready"},
            {"lesson": "IV", "verses": "Fæder ūre 4–5", "about": "Forgyf ūs ūre gyltas · ālȳs ūs of yfele — plural -að & of + dat.", "status": "Ready"},
            {"lesson": "V", "verses": "John 1:1–3 (OE)", "about": "On fruman wæs Word — West Saxon John & the 3-language Rosetta Stone", "status": "Ready"},
        ],
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Based on the West Saxon Gospels (c. 1000 AD, public domain) and Henry Sweet, An Anglo-Saxon Primer (1882, public domain).",
            "links": [],
        },
    }

    json.dump(data, open(OUT_GAL, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    shutil.copyfile(OUT_GAL, OUT_CLS)
    print(f"Wrote Old English workbook to both repos: 5 lessons, {sum(len(l['practice']) for l in lessons.values())} exercises.")


if __name__ == "__main__":
    main()
