#!/usr/bin/env python3
"""
Build workbook/data/latin_unit1.json — Reading John in Latin, Unit 1 (Lessons 1–10: John 1:1–19).
Grounded in:
- Text: Sixto-Clementine Vulgate (1592) & Douay-Rheims (1899)
- Grammar: Allen & Greenough's New Latin Grammar (1903, public domain)
  and H. P. V. Nunn's Introduction to Ecclesiastical Latin (1922, public domain)
- Lexicons: Lewis & Short / Whitaker's Words (already bundled in Gallicantus)
"""
import json
import os
import re

ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"
OUT = f"{ROOT}/workbook/data/latin_unit1.json"


def tokenize_passage(ref: str, pairs: list):
    """Build passage token list from [(word, gloss, after), ...]."""
    return {
        "ref": ref,
        "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs],
    }


def make_choose(qid, ref, latin, options, answer):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": latin,  # engine displays practiceItem.greek as the source-language prompt
        "prompt": "Translate into English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {latin} = {answer}",
        "no": f"Check the Latin: {latin} = {answer}",
    }


PROPER_TILES = {
    "Deus", "Deum", "Deo", "Dei", "Verbum", "Joannes", "Joannis",
    "Moysen", "Jesum", "Christum", "Patre", "Patris", "Filius",
    "Judæi", "Jerosolymis", "Levitas",
}


def norm_tile(w: str) -> str:
    return w if w in PROPER_TILES else w.lower()


def make_tiles(qid, ref, english, target, clauses=None):
    norm_target = [norm_tile(w) for w in target]
    joined = " ".join(target)
    item = {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Latin:",
        "tiles": list(norm_target),
        "target": list(norm_target),
        "yes": f"Yes. {joined}.",
        "no": f"Order: {joined}.",
    }
    if clauses:
        item["clauses"] = [
            [[norm_tile(w) for w in grp] for grp in cl]
            for cl in clauses
        ]
    return item


def build():
    lessons = {}

    # ── LESSON 1: John 1:1–2 ──────────────────────────────────────────────────
    lessons["1"] = {
        "id": "1",
        "title": "erat “was”",
        "verses": "John 1:1–2",
        "passages": [
            tokenize_passage("John 1:1", [
                ("In", "in (+ ablative)", " "),
                ("principio", "beginning (abl. sg.)", " "),
                ("erat", "was (3rd sg. impf.)", " "),
                ("Verbum", "the Word (nom. sg. neut.)", ", "),
                ("et", "and", " "),
                ("Verbum", "the Word (nom. sg.)", " "),
                ("erat", "was", " "),
                ("apud", "with (+ accusative)", " "),
                ("Deum", "God (acc. sg. masc.)", ", "),
                ("et", "and", " "),
                ("Deus", "God (nom. sg. masc.)", " "),
                ("erat", "was", " "),
                ("Verbum", "the Word (nom. sg.)", "."),
            ]),
            tokenize_passage("John 1:2", [
                ("Hoc", "this, the same (nom. sg. neut.)", " "),
                ("erat", "was", " "),
                ("in", "in (+ ablative)", " "),
                ("principio", "beginning (abl. sg.)", " "),
                ("apud", "with (+ accusative)", " "),
                ("Deum", "God (acc. sg.)", "."),
            ]),
        ],
        "words": [
            ["in (+ abl.)", "in, on"],
            ["principium, -ī (n.)", "beginning"],
            ["sum, esse, fuī", "to be (erat = was)"],
            ["verbum, -ī (n.)", "word"],
            ["et", "and"],
            ["apud (+ acc.)", "with, beside, in the presence of"],
            ["Deus, -ī (m.)", "God"],
            ["hic, haec, hoc", "this; this one (hoc = neut. sg.)"],
        ],
        "chartExtra": [
            {
                "value": "sum_pres_impf",
                "label": "sum (“to be”) — Present & Imperfect",
                "columns": ["Present (am / is / are)", "Imperfect (was / were)"],
                "rows": [
                    ["sum — I am", "eram — I was"],
                    ["es — thou art", "erās — thou wast"],
                    ["est — he / she / it is", "erat — he / she / it was"],
                    ["sumus — we are", "erāmus — we were"],
                    ["estis — you (pl.) are", "erātis — you (pl.) were"],
                    ["sunt — they are", "erant — they were"],
                ],
                "note": "Allen & Greenough §170. Notice that erat (3rd sg. imperfect) links two nominatives: Deus erat Verbum.",
            }
        ],
        "rules": [
            {
                "title": "No Definite Article in Latin",
                "rule": "Unlike English and Greek, Latin has no word for “the” or “a.” Context supplies it: Verbum = “the Word”; in principio = “in the beginning.”",
            },
            {
                "title": "Second Declension Endings (-us, -um, -o)",
                "rule": "Masculine 2nd-declension nouns end in -us for the subject (Deus) and -um for the object (Deum). Neuter 2nd-declension nouns end in -um for both subject and object (Verbum, principium), and -o in the ablative singular (in principio).",
            },
            {
                "title": "Prepositions with Cases (in, apud) & erat",
                "rule": "in (“in, on”) takes the ablative (in principio); apud (“with”) takes the accusative (apud Deum). The linking verb erat (“was”) takes the nominative on both sides (Deus erat Verbum).",
            },
        ],
        "practiceTitle": "John 1:1–2",
        "practice": [
            make_choose("l1_1", "Exercise 1.1", "In principio erat Verbum.", [
                "In the beginning was the Word.",
                "The Word was with God.",
                "In the beginning was God.",
                "This was the Word.",
            ], "In the beginning was the Word."),
            make_choose("l1_2", "Exercise 1.2", "Verbum erat apud Deum.", [
                "The Word was with God.",
                "God was in the beginning.",
                "The Word was God.",
                "This was in the beginning.",
            ], "The Word was with God."),
            make_choose("l1_3", "Exercise 1.3", "Et Deus erat Verbum.", [
                "And the Word was God.",
                "And God was with the Word.",
                "And the Word was in the beginning.",
                "And this was with God.",
            ], "And the Word was God."),
            make_choose("l1_4", "Exercise 1.4", "Hoc erat in principio apud Deum.", [
                "This was in the beginning with God.",
                "This was the Word of God.",
                "God was in the beginning with the Word.",
                "The Word was in the beginning.",
            ], "This was in the beginning with God."),
            make_choose("l1_5", "Exercise 1.5", "In principio erat Deus.", [
                "In the beginning was God.",
                "In the beginning was the Word.",
                "God was with the Word.",
                "This was God.",
            ], "In the beginning was God."),
            make_choose("l1_6", "Exercise 1.6", "Hoc erat Verbum.", [
                "This was the Word.",
                "This was God.",
                "The Word was with God.",
                "In the beginning was this.",
            ], "This was the Word."),
            make_tiles("l1_7", "Exercise 2.1", "In the beginning was the Word.", ["In", "principio", "erat", "Verbum"], [
                [["In", "principio"], ["erat"], ["Verbum"]],
            ]),
            make_tiles("l1_8", "Exercise 2.2", "And the Word was with God.", ["et", "Verbum", "erat", "apud", "Deum"], [
                [["et"], ["Verbum"], ["erat"], ["apud", "Deum"]],
            ]),
            make_tiles("l1_9", "Exercise 2.3", "And the Word was God.", ["et", "Deus", "erat", "Verbum"], [
                [["et"], ["Deus"], ["erat"], ["Verbum"]],
            ]),
            make_tiles("l1_10", "Exercise 2.4", "This was in the beginning with God.", ["Hoc", "erat", "in", "principio", "apud", "Deum"], [
                [["Hoc"], ["erat"], ["in", "principio"], ["apud", "Deum"]],
            ]),
        ],
    }

    # ── LESSON 2: John 1:3–4 ──────────────────────────────────────────────────
    lessons["2"] = {
        "id": "2",
        "title": "factum est “was made”",
        "verses": "John 1:3–4",
        "passages": [
            tokenize_passage("John 1:3", [
                ("Omnia", "all things (nom. pl. neut.)", " "),
                ("per", "through (+ accusative)", " "),
                ("ipsum", "him, himself (acc. sg. masc.)", " "),
                ("facta", "made (perf. pass. part. neut. pl.)", " "),
                ("sunt", "were / are (3rd pl. pres.)", ": "),
                ("et", "and", " "),
                ("sine", "without (+ ablative)", " "),
                ("ipso", "him (abl. sg. masc.)", " "),
                ("factum", "made (perf. pass. part. neut. sg.)", " "),
                ("est", "was / is (3rd sg. pres.)", " "),
                ("nihil", "nothing (indecl. neut.)", ", "),
                ("quod", "which, that (nom. sg. neut.)", " "),
                ("factum", "made", " "),
                ("est", "was / is", "."),
            ]),
            tokenize_passage("John 1:4", [
                ("In", "in (+ ablative)", " "),
                ("ipso", "him (abl. sg. masc.)", " "),
                ("vita", "life (nom. sg. fem.)", " "),
                ("erat", "was", ", "),
                ("et", "and", " "),
                ("vita", "the life (nom. sg. fem.)", " "),
                ("erat", "was", " "),
                ("lux", "the light (nom. sg. fem.)", " "),
                ("hominum", "of men (gen. pl. masc.)", "."),
            ]),
        ],
        "words": [
            ["omnis, omne", "all, every (omnia = all things)"],
            ["per (+ acc.)", "through, by means of"],
            ["ipse, ipsa, ipsum", "himself, herself, itself; he"],
            ["faciō, facere, fēcī, factus", "to make, do (factum est = was made)"],
            ["sine (+ abl.)", "without"],
            ["nihil (indecl. n.)", "nothing"],
            ["quī, quae, quod", "who, which, that"],
            ["vīta, -ae (f.)", "life"],
            ["lūx, lūcis (f.)", "light"],
            ["homō, hominis (m.)", "man, human being (hominum = of men)"],
        ],
        "chartExtra": [
            {
                "value": "decl2_mas_neut",
                "label": "Second Declension (Deus / Verbum)",
                "columns": ["Case", "Masculine (Deus / mundus)", "Neuter (Verbum)"],
                "rows": [
                    ["Nom. sg. (subject)", "Deus / mundus", "Verbum"],
                    ["Gen. sg. (of)", "Deī / mundī", "Verbī"],
                    ["Dat. sg. (to/for)", "Deō / mundō", "Verbō"],
                    ["Acc. sg. (object)", "Deum / mundum", "Verbum"],
                    ["Abl. sg. (in/by/with)", "Deō / mundō", "Verbō"],
                    ["Nom./Acc. pl.", "mundī / mundōs", "Verba (all neut. pl. end in -a!)"],
                ],
                "note": "Allen & Greenough §45. Every neuter noun and adjective in Latin has nominative = accusative, and plural in -a (omnia, facta).",
            }
        ],
        "rules": [
            {
                "title": "Neuter Plural in -a (omnia, facta)",
                "rule": "In Latin, every neuter nominative and accusative plural ends in -a: omnia (“all things”), facta (“made”).",
            },
            {
                "title": "Two-Word Perfect Passive (factum est / facta sunt)",
                "rule": "Latin forms the perfect passive with the participle (factus, -a, -um) + present of sum. The participle agrees with its subject: omnia facta sunt (neut. pl., “all things were made”); nihil factum est (neut. sg., “nothing was made”).",
            },
            {
                "title": "Prepositions (per, sine) & Genitive Plural (hominum)",
                "rule": "per (“through”) takes the accusative (per ipsum); sine (“without”) takes the ablative (sine ipso). hominum (“of men”) is the 3rd-declension genitive plural of homo, hominis.",
            },
        ],
        "practiceTitle": "John 1:3–4",
        "practice": [
            make_choose("l2_1", "Exercise 1.1", "Omnia per ipsum facta sunt.", [
                "All things were made through him.",
                "Nothing was made without him.",
                "In him was life.",
                "All things were with God.",
            ], "All things were made through him."),
            make_choose("l2_2", "Exercise 1.2", "Et sine ipso factum est nihil.", [
                "And without him nothing was made.",
                "And through him all things were made.",
                "And in him was nothing.",
                "And without him was the life.",
            ], "And without him nothing was made."),
            make_choose("l2_3", "Exercise 1.3", "In ipso vita erat.", [
                "In him was life.",
                "In the beginning was the Word.",
                "The life was the light of men.",
                "Through him was life.",
            ], "In him was life."),
            make_choose("l2_4", "Exercise 1.4", "Et vita erat lux hominum.", [
                "And the life was the light of men.",
                "And the light was in men.",
                "And the Word was the life of men.",
                "And in him was the light.",
            ], "And the life was the light of men."),
            make_choose("l2_5", "Exercise 1.5", "Quod factum est.", [
                "That which was made.",
                "All things were made.",
                "Who was with God.",
                "Nothing was made.",
            ], "That which was made."),
            make_choose("l2_6", "Exercise 1.6", "Omnia per Verbum facta sunt.", [
                "All things were made through the Word.",
                "All things were in the Word.",
                "The Word was made through all things.",
                "Nothing was made through the Word.",
            ], "All things were made through the Word."),
            make_tiles("l2_7", "Exercise 2.1", "All things were made through him.", ["Omnia", "per", "ipsum", "facta", "sunt"], [
                [["Omnia"], ["per", "ipsum"], ["facta", "sunt"]],
            ]),
            make_tiles("l2_8", "Exercise 2.2", "Without him nothing was made.", ["sine", "ipso", "factum", "est", "nihil"], [
                [["sine", "ipso"], ["factum", "est"], ["nihil"]],
            ]),
            make_tiles("l2_9", "Exercise 2.3", "In him was life.", ["In", "ipso", "vita", "erat"], [
                [["In", "ipso"], ["vita"], ["erat"]],
            ]),
            make_tiles("l2_10", "Exercise 2.4", "And the life was the light of men.", ["et", "vita", "erat", "lux", "hominum"], [
                [["et"], ["vita"], ["erat"], ["lux", "hominum"]],
            ]),
        ],
    }

    # ── LESSON 3: John 1:5–6 ──────────────────────────────────────────────────
    lessons["3"] = {
        "id": "3",
        "title": "lucet “shines”",
        "verses": "John 1:5–6",
        "passages": [
            tokenize_passage("John 1:5", [
                ("et", "and", " "),
                ("lux", "the light (nom. sg. fem.)", " "),
                ("in", "in (+ ablative)", " "),
                ("tenebris", "darkness (abl. pl. fem.)", " "),
                ("lucet", "shines (3rd sg. pres.)", ", "),
                ("et", "and", " "),
                ("tenebræ", "the darkness (nom. pl. fem.)", " "),
                ("eam", "it / her (acc. sg. fem.)", " "),
                ("non", "not", " "),
                ("comprehenderunt", "comprehended (3rd pl. perf.)", "."),
            ]),
            tokenize_passage("John 1:6", [
                ("Fuit", "there was (3rd sg. perf. of sum)", " "),
                ("homo", "a man (nom. sg. masc.)", " "),
                ("missus", "sent (perf. pass. part. masc. sg.)", " "),
                ("a", "from, by (+ ablative)", " "),
                ("Deo", "God (abl. sg. masc.)", ", "),
                ("cui", "to whom / whose (dat. sg.)", " "),
                ("nomen", "name (nom. sg. neut.)", " "),
                ("erat", "was", " "),
                ("Joannes", "John (nom. sg. masc.)", "."),
            ]),
        ],
        "words": [
            ["tenebrae, -ārum (f. pl.)", "darkness (always plural in Latin)"],
            ["lūceō, lūcēre, lūxī", "to shine (lucet = shines)"],
            ["is, ea, id", "he, she, it (eam = acc. sg. fem.)"],
            ["nōn", "not"],
            ["comprehendō, -ere, -hendī", "to grasp, overtake, comprehend"],
            ["fuit (perf. of sum)", "was, there was"],
            ["mittō, mittere, mīsī, missus", "to send (missus = sent)"],
            ["ā / ab (+ abl.)", "from, by"],
            ["cui (dat. of quī)", "to whom (cui nomen erat = whose name was)"],
            ["nōmen, nōminis (n.)", "name"],
            ["Joannēs, -is (m.)", "John"],
        ],
        "chartExtra": [
            {
                "value": "decl1_vita",
                "label": "First Declension (vīta, “life”)",
                "columns": ["Case", "Singular", "Plural"],
                "rows": [
                    ["Nom. (subject)", "vīt-a", "vīt-ae (tenebr-ae)"],
                    ["Gen. (of)", "vīt-ae", "vīt-ārum"],
                    ["Dat. (to/for)", "vīt-ae", "vīt-īs"],
                    ["Acc. (object)", "vīt-am", "vīt-ās"],
                    ["Abl. (in/by/with)", "vīt-ā", "vīt-īs (in tenebr-īs)"],
                ],
                "note": "Allen & Greenough §40. Most 1st-declension nouns are feminine; tenebrae (“darkness”) is used only in the plural.",
            },
            {
                "value": "luceo_pres",
                "label": "Present Indicative Active (lūceō, “shine”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["lūce-ō — I shine", "lūcē-mus — we shine"],
                    ["lūcē-s — thou shinest", "lūcē-tis — you shine"],
                    ["lūce-t — he/she/it shines", "lūce-nt — they shine"],
                ],
                "note": "The personal endings -ō/-m, -s, -t, -mus, -tis, -nt appear across all four Latin conjugations.",
            },
        ],
        "rules": [
            {
                "title": "First Declension Plural (tenebrae / in tenebris)",
                "rule": "tenebrae (“darkness”) is always plural in Latin — so it takes a plural verb (tenebrae … comprehenderunt) and ablative plural -is after in (in tenebris).",
            },
            {
                "title": "Third Person Present (-t) vs. Perfect (-it / -erunt)",
                "rule": "lucet (“shines”) is present tense (-t). fuit (“was, there was”) and comprehenderunt (“comprehended”) are perfect tense (-it singular, -erunt plural).",
            },
            {
                "title": "Dative of Possession (cui nomen erat Joannes)",
                "rule": "Literally “to whom the name was John.” Latin idiomatically uses the dative with sum to express possession, especially with names (Allen & Greenough §373).",
            },
        ],
        "practiceTitle": "John 1:5–6",
        "practice": [
            make_choose("l3_1", "Exercise 1.1", "Et lux in tenebris lucet.", [
                "And the light shines in the darkness.",
                "And the darkness did not comprehend it.",
                "And the life was the light of men.",
                "And the light was sent from God.",
            ], "And the light shines in the darkness."),
            make_choose("l3_2", "Exercise 1.2", "Et tenebræ eam non comprehenderunt.", [
                "And the darkness did not comprehend it.",
                "And the light did not shine in darkness.",
                "And men did not comprehend the light.",
                "And the darkness was not in him.",
            ], "And the darkness did not comprehend it."),
            make_choose("l3_3", "Exercise 1.3", "Fuit homo missus a Deo.", [
                "There was a man sent from God.",
                "A man was with God.",
                "God sent the light to men.",
                "There was a light in the beginning.",
            ], "There was a man sent from God."),
            make_choose("l3_4", "Exercise 1.4", "Cui nomen erat Joannes.", [
                "Whose name was John.",
                "John was his name.",
                "He was sent to John.",
                "John was a man from God.",
            ], "Whose name was John."),
            make_choose("l3_5", "Exercise 1.5", "Homo missus a Deo.", [
                "A man sent from God.",
                "A man with God.",
                "The light of God.",
                "The Word of God.",
            ], "A man sent from God."),
            make_choose("l3_6", "Exercise 1.6", "Lux hominum in tenebris lucet.", [
                "The light of men shines in the darkness.",
                "The light of God was in the beginning.",
                "The life of men was in the darkness.",
                "The darkness did not know the light of men.",
            ], "The light of men shines in the darkness."),
            make_tiles("l3_7", "Exercise 2.1", "And the light shines in darkness.", ["et", "lux", "in", "tenebris", "lucet"], [
                [["et"], ["lux"], ["in", "tenebris"], ["lucet"]],
            ]),
            make_tiles("l3_8", "Exercise 2.2", "And the darkness did not comprehend it.", ["et", "tenebræ", "eam", "non", "comprehenderunt"], [
                [["et"], ["tenebræ"], ["eam"], ["non", "comprehenderunt"]],
            ]),
            make_tiles("l3_9", "Exercise 2.3", "There was a man sent from God.", ["Fuit", "homo", "missus", "a", "Deo"], [
                [["Fuit"], ["homo", "missus"], ["a", "Deo"]],
            ]),
            make_tiles("l3_10", "Exercise 2.4", "Whose name was John.", ["cui", "nomen", "erat", "Joannes"], [
                [["cui"], ["nomen"], ["erat"], ["Joannes"]],
            ]),
        ],
    }

    # ── LESSON 4: John 1:7–8 ──────────────────────────────────────────────────
    lessons["4"] = {
        "id": "4",
        "title": "ut “in order that”",
        "verses": "John 1:7–8",
        "passages": [
            tokenize_passage("John 1:7", [
                ("Hic", "this man (nom. sg. masc.)", " "),
                ("venit", "came (3rd sg. perf.)", " "),
                ("in", "for, into (+ accusative)", " "),
                ("testimonium", "a witness, testimony (acc. sg. neut.)", " "),
                ("ut", "that, in order that (+ subj.)", " "),
                ("testimonium", "testimony (acc. sg.)", " "),
                ("perhiberet", "he might bear (3rd sg. impf. subj.)", " "),
                ("de", "of, concerning (+ ablative)", " "),
                ("lumine", "the light (abl. sg. neut.)", ", "),
                ("ut", "that, in order that", " "),
                ("omnes", "all (nom. pl. masc.)", " "),
                ("crederent", "might believe (3rd pl. impf. subj.)", " "),
                ("per", "through (+ accusative)", " "),
                ("illum", "him (acc. sg. masc.)", "."),
            ]),
            tokenize_passage("John 1:8", [
                ("Non", "not", " "),
                ("erat", "was", " "),
                ("ille", "he, that one (nom. sg. masc.)", " "),
                ("lux", "the light", ", "),
                ("sed", "but", " "),
                ("ut", "in order that", " "),
                ("testimonium", "testimony", " "),
                ("perhiberet", "he might bear", " "),
                ("de", "of, concerning", " "),
                ("lumine", "the light", "."),
            ]),
        ],
        "words": [
            ["veniō, venīre, vēnī", "to come (vēnit = came)"],
            ["in (+ acc.)", "into, onto, for (purpose)"],
            ["testimōnium, -ī (n.)", "testimony, witness"],
            ["ut (+ subj.)", "that, in order that"],
            ["perhibeō, -ēre", "to bear, give (testimony)"],
            ["dē (+ abl.)", "of, concerning, about, from"],
            ["lūmen, lūminis (n.)", "light"],
            ["crēdō, crēdere, crēdidī", "to believe, trust"],
            ["ille, illa, illud", "that, that one, he"],
            ["sed", "but"],
        ],
        "chartExtra": [
            {
                "value": "impf_subj_credo",
                "label": "Imperfect Subjunctive Active (crēdō)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["crēdere-m — I might believe", "crēderē-mus — we might believe"],
                    ["crēderē-s — thou mightest believe", "crēderē-tis — you might believe"],
                    ["crēdere-t — he might believe", "crēdere-nt — they might believe"],
                ],
                "note": "Allen & Greenough §184; Nunn §135. Easy rule: take the full present infinitive (crēdere, perhibēre) and add -m, -s, -t, -mus, -tis, -nt!",
            }
        ],
        "rules": [
            {
                "title": "Purpose Clauses: ut + Imperfect Subjunctive",
                "rule": "ut (“in order that”) expresses purpose and takes the subjunctive. After a past main verb (vēnit, “came”), Latin uses the imperfect subjunctive — simply the infinitive + personal ending: perhibēre-t, crēdere-nt.",
            },
            {
                "title": "in + Ablative vs. in + Accusative",
                "rule": "With the ablative, in means location (“in”: in principio, in tenebris). With the accusative, in means motion or purpose (“into, for”: in testimonium, “for a witness”).",
            },
            {
                "title": "Demonstratives hic (“this”) vs. ille (“that / he”)",
                "rule": "hic points to the person just named (Hic vēnit = “This man came”); ille contrasts or emphasizes (“He was not the light” = Non erat ille lux).",
            },
        ],
        "practiceTitle": "John 1:7–8",
        "practice": [
            make_choose("l4_1", "Exercise 1.1", "Hic venit in testimonium.", [
                "This man came for a witness.",
                "He was not the light.",
                "All believed through him.",
                "He came from God.",
            ], "This man came for a witness."),
            make_choose("l4_2", "Exercise 1.2", "Ut testimonium perhiberet de lumine.", [
                "That he might bear witness of the light.",
                "That all might believe in the light.",
                "Because he was the light.",
                "That he might come into the light.",
            ], "That he might bear witness of the light."),
            make_choose("l4_3", "Exercise 1.3", "Ut omnes crederent per illum.", [
                "That all might believe through him.",
                "That all might come to him.",
                "That he might bear witness to all.",
                "All things were made through him.",
            ], "That all might believe through him."),
            make_choose("l4_4", "Exercise 1.4", "Non erat ille lux.", [
                "He was not the light.",
                "This man was the light.",
                "The light was not in him.",
                "He did not believe the light.",
            ], "He was not the light."),
            make_choose("l4_5", "Exercise 1.5", "Sed ut testimonium perhiberet de lumine.", [
                "But to bear witness of the light.",
                "But he was sent from the light.",
                "And all believed the testimony.",
                "But the darkness did not believe him.",
            ], "But to bear witness of the light."),
            make_choose("l4_6", "Exercise 1.6", "Omnes per illum crederent.", [
                "All might believe through him.",
                "All were made through him.",
                "He came for all men.",
                "None believed through him.",
            ], "All might believe through him."),
            make_tiles("l4_7", "Exercise 2.1", "This man came for a witness.", ["Hic", "venit", "in", "testimonium"], [
                [["Hic"], ["venit"], ["in", "testimonium"]],
            ]),
            make_tiles("l4_8", "Exercise 2.2", "That he might bear witness of the light.", ["ut", "testimonium", "perhiberet", "de", "lumine"], [
                [["ut"], ["testimonium", "perhiberet"], ["de", "lumine"]],
            ]),
            make_tiles("l4_9", "Exercise 2.3", "That all might believe through him.", ["ut", "omnes", "crederent", "per", "illum"], [
                [["ut"], ["omnes"], ["crederent"], ["per", "illum"]],
            ]),
            make_tiles("l4_10", "Exercise 2.4", "He was not the light.", ["Non", "erat", "ille", "lux"], [
                [["Non", "erat"], ["ille"], ["lux"]],
            ]),
        ],
    }

    # ── LESSON 5: John 1:9–11 ─────────────────────────────────────────────────
    lessons["5"] = {
        "id": "5",
        "title": "lux vera “the true light”",
        "verses": "John 1:9–11",
        "passages": [
            tokenize_passage("John 1:9", [
                ("Erat", "there was", " "),
                ("lux", "the light (nom. sg. fem.)", " "),
                ("vera", "true (nom. sg. fem.)", ", "),
                ("quæ", "which (nom. sg. fem.)", " "),
                ("illuminat", "enlightens (3rd sg. pres.)", " "),
                ("omnem", "every (acc. sg. masc.)", " "),
                ("hominem", "man (acc. sg. masc.)", " "),
                ("venientem", "coming (pres. act. part. acc. sg.)", " "),
                ("in", "into (+ accusative)", " "),
                ("hunc", "this (acc. sg. masc.)", " "),
                ("mundum", "world (acc. sg. masc.)", "."),
            ]),
            tokenize_passage("John 1:10", [
                ("In", "in (+ ablative)", " "),
                ("mundo", "the world (abl. sg. masc.)", " "),
                ("erat", "he was", ", "),
                ("et", "and", " "),
                ("mundus", "the world (nom. sg.)", " "),
                ("per", "through", " "),
                ("ipsum", "him", " "),
                ("factus", "made (masc. sg.)", " "),
                ("est", "was", ", "),
                ("et", "and", " "),
                ("mundus", "the world", " "),
                ("eum", "him (acc. sg. masc.)", " "),
                ("non", "not", " "),
                ("cognovit", "knew (3rd sg. perf.)", "."),
            ]),
            tokenize_passage("John 1:11", [
                ("In", "unto, into (+ acc.)", " "),
                ("propria", "his own [things/home] (acc. pl. neut.)", " "),
                ("venit", "he came", ", "),
                ("et", "and", " "),
                ("sui", "his own [people] (nom. pl. masc.)", " "),
                ("eum", "him", " "),
                ("non", "not", " "),
                ("receperunt", "received (3rd pl. perf.)", "."),
            ]),
        ],
        "words": [
            ["vērus, -a, -um", "true, real"],
            ["illūminō, -āre", "to enlighten, give light to"],
            ["mundus, -ī (m.)", "world"],
            ["cognōscō, -ere, cognōvī", "to know, recognize"],
            ["proprius, -a, -um", "one’s own (in propria = unto his own)"],
            ["suus, -a, -um", "his own, her own (suī = his own people)"],
            ["recipiō, -ere, recēpī", "to receive, welcome"],
        ],
        "chartExtra": [
            {
                "value": "pron_is_ea_id",
                "label": "Pronoun is, ea, id (“he, she, it”)",
                "columns": ["Case", "Masc. (he)", "Fem. (she)", "Neut. (it)"],
                "rows": [
                    ["Nom. sg.", "is", "ea", "id"],
                    ["Gen. sg. (of)", "eius (ejus)", "eius (ejus)", "eius (ejus)"],
                    ["Dat. sg. (to/for)", "eī", "eī", "eī"],
                    ["Acc. sg. (object)", "eum", "eam", "id"],
                    ["Abl. sg. (by/with)", "eō", "eā", "eō"],
                    ["Dat./Abl. pl.", "eīs (iīs)", "eīs (iīs)", "eīs (iīs)"],
                ],
                "note": "Allen & Greenough §146. In the Clementine Vulgate, consonantal i is printed j (ejus = eius).",
            }
        ],
        "rules": [
            {
                "title": "Adjective Agreement (Gender, Number, Case)",
                "rule": "Adjectives match their noun in all three: lux vera (fem. nom. sg.), omnem hominem (masc. acc. sg.), hunc mundum (masc. acc. sg.), mundus … factus est (masc. nom. sg.).",
            },
            {
                "title": "Present Active Participle (-ns / -ntem)",
                "rule": "venientem (“coming”) is the accusative singular of veniēns, agreeing with omnem hominem (“every man coming into this world”).",
            },
            {
                "title": "Substantive Adjectives (in propria, sui)",
                "rule": "Latin uses adjectives as standalone nouns: neuter plural propria = “his own things/home”; masculine plural sui = “his own people.”",
            },
        ],
        "practiceTitle": "John 1:9–11",
        "practice": [
            make_choose("l5_1", "Exercise 1.1", "Erat lux vera, quæ illuminat omnem hominem.", [
                "That was the true light, which enlightens every man.",
                "He was in the world, and the world knew him not.",
                "He came unto his own.",
                "The light shines in the darkness.",
            ], "That was the true light, which enlightens every man."),
            make_choose("l5_2", "Exercise 1.2", "In mundo erat.", [
                "He was in the world.",
                "He came into this world.",
                "The world was made by him.",
                "The world knew him not.",
            ], "He was in the world."),
            make_choose("l5_3", "Exercise 1.3", "Et mundus per ipsum factus est.", [
                "And the world was made through him.",
                "And all things were made through him.",
                "And he was in the world.",
                "And the world received him not.",
            ], "And the world was made through him."),
            make_choose("l5_4", "Exercise 1.4", "Et mundus eum non cognovit.", [
                "And the world knew him not.",
                "And his own received him not.",
                "And the darkness comprehended it not.",
                "And he was not the light.",
            ], "And the world knew him not."),
            make_choose("l5_5", "Exercise 1.5", "In propria venit, et sui eum non receperunt.", [
                "He came unto his own, and his own received him not.",
                "He came into the world, and the world knew him not.",
                "He came for a witness, and they believed him not.",
                "He was in his own home with God.",
            ], "He came unto his own, and his own received him not."),
            make_choose("l5_6", "Exercise 1.6", "Venientem in hunc mundum.", [
                "Coming into this world.",
                "Being in this world.",
                "Made through this world.",
                "Sent from this world.",
            ], "Coming into this world."),
            make_tiles("l5_7", "Exercise 2.1", "He was in the world.", ["In", "mundo", "erat"], [
                [["In", "mundo"], ["erat"]],
            ]),
            make_tiles("l5_8", "Exercise 2.2", "And the world was made through him.", ["et", "mundus", "per", "ipsum", "factus", "est"], [
                [["et"], ["mundus"], ["per", "ipsum"], ["factus", "est"]],
            ]),
            make_tiles("l5_9", "Exercise 2.3", "And the world knew him not.", ["et", "mundus", "eum", "non", "cognovit"], [
                [["et"], ["mundus"], ["eum"], ["non", "cognovit"]],
            ]),
            make_tiles("l5_10", "Exercise 2.4", "He came unto his own, and his own received him not.", ["In", "propria", "venit", "et", "sui", "eum", "non", "receperunt"], [
                [["In", "propria"], ["venit"]],
                [["et"], ["sui"], ["eum"], ["non", "receperunt"]],
            ]),
        ],
    }

    # ── LESSON 6: John 1:12–13 ────────────────────────────────────────────────
    lessons["6"] = {
        "id": "6",
        "title": "filios Dei “sons of God”",
        "verses": "John 1:12–13",
        "passages": [
            tokenize_passage("John 1:12", [
                ("Quotquot", "as many as", " "),
                ("autem", "but, however (postpositive)", " "),
                ("receperunt", "received (3rd pl. perf.)", " "),
                ("eum", "him", ", "),
                ("dedit", "he gave (3rd sg. perf.)", " "),
                ("eis", "to them (dat. pl.)", " "),
                ("potestatem", "power, authority (acc. sg. fem.)", " "),
                ("filios", "sons (acc. pl. masc.)", " "),
                ("Dei", "of God (gen. sg.)", " "),
                ("fieri", "to become, be made (pres. inf.)", ", "),
                ("his", "to these (dat. pl.)", " "),
                ("qui", "who (nom. pl. masc.)", " "),
                ("credunt", "believe (3rd pl. pres.)", " "),
                ("in", "in (+ ablative)", " "),
                ("nomine", "the name (abl. sg. neut.)", " "),
                ("ejus", "of him, his (gen. sg.)", ":"),
            ]),
            tokenize_passage("John 1:13", [
                ("qui", "who (nom. pl. masc.)", " "),
                ("non", "not", " "),
                ("ex", "of, out of (+ ablative)", " "),
                ("sanguinibus", "bloods (abl. pl. masc.)", ", "),
                ("neque", "nor, and not", " "),
                ("ex", "of, from", " "),
                ("voluntate", "the will (abl. sg. fem.)", " "),
                ("carnis", "of the flesh (gen. sg. fem.)", ", "),
                ("neque", "nor", " "),
                ("ex", "of, from", " "),
                ("voluntate", "the will", " "),
                ("viri", "of man (gen. sg. masc.)", ", "),
                ("sed", "but", " "),
                ("ex", "of, from", " "),
                ("Deo", "God (abl. sg.)", " "),
                ("nati", "born (perf. part. nom. pl. masc.)", " "),
                ("sunt", "are / were", "."),
            ]),
        ],
        "words": [
            ["quotquot", "as many as, however many"],
            ["autem", "but, however, moreover"],
            ["dō, dare, dedī, datus", "to give (dedit = he gave)"],
            ["potestās, -tātis (f.)", "power, authority, right"],
            ["fīlius, -ī (m.)", "son"],
            ["fīō, fierī, factus sum", "to become, be made (fieri = to be made)"],
            ["ex / ē (+ abl.)", "out of, from, of"],
            ["sanguis, sanguinis (m.)", "blood"],
            ["neque", "nor, and not"],
            ["voluntās, -tātis (f.)", "will, wish"],
            ["carō, carnis (f.)", "flesh"],
            ["vir, virī (m.)", "man, husband"],
            ["nāscor, nāscī, nātus sum", "to be born (nati sunt = are born)"],
        ],
        "chartExtra": [
            {
                "value": "decl3_nouns",
                "label": "Third Declension Nouns (lūx / nōmen / potestās)",
                "columns": ["Case", "Masc./Fem. (homō / potestās)", "Neuter (nōmen / lūmen)"],
                "rows": [
                    ["Nom. sg.", "homō / potestās", "nōmen / lūmen"],
                    ["Gen. sg. (stem!)", "homin-is / potestāt-is", "nōmin-is / lūmin-is"],
                    ["Dat. sg.", "homin-ī / potestāt-ī", "nōmin-ī / lūmin-ī"],
                    ["Acc. sg.", "homin-em / potestāt-em", "nōmen / lūmen"],
                    ["Abl. sg.", "homin-e / potestāt-e", "nōmin-e / lūmin-e"],
                    ["Gen. pl.", "homin-um", "nōmin-um"],
                    ["Dat./Abl. pl.", "homin-ibus (sanguin-ibus)", "nōmin-ibus"],
                ],
                "note": "Allen & Greenough §55. Always learn the genitive singular (-is) of a 3rd-declension noun — it reveals the true stem (caro → carn-is, lux → luc-is, nomen → nomin-is).",
            }
        ],
        "rules": [
            {
                "title": "Dative Indirect Object (dedit eis, his qui credunt)",
                "rule": "Verbs of giving take the dative for the recipient: dedit eis (“he gave to them”), clarified by his qui credunt (“to those who believe”).",
            },
            {
                "title": "Ecclesiastical Idiom: credere in (+ acc. or abl.)",
                "rule": "Classical Latin uses crēdō + dative, but Vulgate Latin mirrors Greek πιστεύω εἰς with crēdere in: qui credunt in nomine ejus (“who believe in his name”, Nunn §189).",
            },
            {
                "title": "Deponent Verb nascor (nati sunt) & ex + Ablative",
                "rule": "nāscor (“to be born”) is a deponent verb — passive in form, active/intransitive in sense (ex Deo nati sunt = “they are born of God”). ex always governs the ablative.",
            },
        ],
        "practiceTitle": "John 1:12–13",
        "practice": [
            make_choose("l6_1", "Exercise 1.1", "Quotquot autem receperunt eum.", [
                "But as many as received him.",
                "And his own received him not.",
                "All who believed in him.",
                "He gave power to them.",
            ], "But as many as received him."),
            make_choose("l6_2", "Exercise 1.2", "Dedit eis potestatem filios Dei fieri.", [
                "He gave them power to become sons of God.",
                "He gave them the light of God.",
                "They became sons of men.",
                "God gave them his name.",
            ], "He gave them power to become sons of God."),
            make_choose("l6_3", "Exercise 1.3", "His qui credunt in nomine ejus.", [
                "To those who believe in his name.",
                "To those who received his word.",
                "To all men in the world.",
                "Whose name was John.",
            ], "To those who believe in his name."),
            make_choose("l6_4", "Exercise 1.4", "Neque ex voluntate carnis, neque ex voluntate viri.", [
                "Nor of the will of the flesh, nor of the will of man.",
                "Not of blood, nor of the world.",
                "Neither in darkness, nor in the world.",
                "But of the will of God.",
            ], "Nor of the will of the flesh, nor of the will of man."),
            make_choose("l6_5", "Exercise 1.5", "Sed ex Deo nati sunt.", [
                "But are born of God.",
                "But were sent from God.",
                "But were made by God.",
                "But believed in God.",
            ], "But are born of God."),
            make_choose("l6_6", "Exercise 1.6", "Qui non ex sanguinibus nati sunt.", [
                "Who are born not of blood.",
                "Who are born of the flesh.",
                "Who received him not.",
                "Who were sent from God.",
            ], "Who are born not of blood."),
            make_tiles("l6_7", "Exercise 2.1", "He gave them power to become sons of God.", ["dedit", "eis", "potestatem", "filios", "Dei", "fieri"], [
                [["dedit"], ["eis"], ["potestatem"], ["filios", "Dei"], ["fieri"]],
            ]),
            make_tiles("l6_8", "Exercise 2.2", "To those who believe in his name.", ["his", "qui", "credunt", "in", "nomine", "ejus"], [
                [["his"], ["qui"], ["credunt"], ["in", "nomine", "ejus"]],
            ]),
            make_tiles("l6_9", "Exercise 2.3", "But are born of God.", ["sed", "ex", "Deo", "nati", "sunt"], [
                [["sed"], ["ex", "Deo"], ["nati", "sunt"]],
            ]),
            make_tiles("l6_10", "Exercise 2.4", "Nor of the will of man.", ["neque", "ex", "voluntate", "viri"], [
                [["neque"], ["ex", "voluntate", "viri"]],
            ]),
        ],
    }

    # ── LESSON 7: John 1:14–15a ───────────────────────────────────────────────
    lessons["7"] = {
        "id": "7",
        "title": "habitavit in nobis “dwelt among us”",
        "verses": "John 1:14–15a",
        "passages": [
            tokenize_passage("John 1:14", [
                ("Et", "and", " "),
                ("Verbum", "the Word", " "),
                ("caro", "flesh (nom. sg. fem.)", " "),
                ("factum", "made (neut. sg.)", " "),
                ("est", "was", ", "),
                ("et", "and", " "),
                ("habitavit", "dwelt (3rd sg. perf.)", " "),
                ("in", "among, in (+ abl.)", " "),
                ("nobis", "us (abl. pl.)", ": "),
                ("et", "and", " "),
                ("vidimus", "we saw (1st pl. perf.)", " "),
                ("gloriam", "the glory (acc. sg. fem.)", " "),
                ("ejus", "of him, his", ", "),
                ("gloriam", "glory", " "),
                ("quasi", "as, as it were", " "),
                ("unigeniti", "of the only-begotten (gen. sg. masc.)", " "),
                ("a", "from (+ abl.)", " "),
                ("Patre", "the Father (abl. sg.)", " "),
                ("plenum", "full (acc./nom. sg. neut.)", " "),
                ("gratiæ", "of grace (gen. sg. fem.)", " "),
                ("et", "and", " "),
                ("veritatis", "of truth (gen. sg. fem.)", "."),
            ]),
            tokenize_passage("John 1:15a", [
                ("Joannes", "John", " "),
                ("testimonium", "witness", " "),
                ("perhibet", "bears (3rd sg. pres.)", " "),
                ("de", "concerning (+ abl.)", " "),
                ("ipso", "him", ", "),
                ("et", "and", " "),
                ("clamat", "cries out (3rd sg. pres.)", " "),
                ("dicens", "saying (pres. act. part. nom. sg.)", ":"),
            ]),
        ],
        "words": [
            ["habitō, -āre, -āvī", "to dwell, live, inhabit"],
            ["nōs, nōbīs", "we, us (in nobis = among us)"],
            ["videō, vidēre, vīdī", "to see (vidimus = we saw)"],
            ["glōria, -ae (f.)", "glory, honor"],
            ["quasi", "as, as it were, like"],
            ["ūnigenitus, -a, -um", "only-begotten, only"],
            ["Pater, Patris (m.)", "Father"],
            ["plēnus, -a, -um (+ gen.)", "full of"],
            ["grātia, -ae (f.)", "grace, favor"],
            ["vēritās, -tātis (f.)", "truth"],
            ["clāmō, -āre", "to cry out, shout"],
            ["dīcō, dīcere, dīxī", "to say (dicens = saying)"],
        ],
        "chartExtra": [
            {
                "value": "perf_ind_act",
                "label": "Perfect Indicative Active (vīdī / habitāvī)",
                "columns": ["vīdī (I saw)", "habitāvī (I dwelt)"],
                "rows": [
                    ["vīd-ī — I saw", "habitāv-ī — I dwelt"],
                    ["vīd-istī — thou sawest", "habitāv-istī — thou dweltest"],
                    ["vīd-it — he saw", "habitāv-it — he dwelt"],
                    ["vīd-imus — we saw", "habitāv-imus — we dwelt"],
                    ["vīd-istis — you saw", "habitāv-istis — you dwelt"],
                    ["vīd-ērunt — they saw", "habitāv-ērunt — they dwelt"],
                ],
                "note": "Allen & Greenough §181. Every Latin verb — regular or irregular — uses these exact same six perfect endings!",
            }
        ],
        "rules": [
            {
                "title": "Universal Perfect Endings (-i, -isti, -it, -imus, -istis, -erunt)",
                "rule": "You have now seen -it (fuit, venit, cognovit, dedit, habitavit), -imus (vidimus, “we saw”), and -erunt (comprehenderunt, receperunt). Every Latin verb shares this exact set of perfect endings.",
            },
            {
                "title": "Genitive with plenus (plenum gratiae et veritatis)",
                "rule": "Adjectives of fullness (plēnus, “full”) govern the genitive: grātiae (1st decl. gen. sg.) et vēritātis (3rd decl. gen. sg.) = “of grace and of truth” (Allen & Greenough §349a).",
            },
            {
                "title": "Present Participle in the Nominative (clamat dicens)",
                "rule": "dīcēns (“saying”) is the nominative singular present active participle agreeing with Joannes. Notice the contrast between perhibet (present, “bears witness”) and Lesson 4’s perhiberet (imperfect subjunctive, “might bear witness”).",
            },
        ],
        "practiceTitle": "John 1:14–15a",
        "practice": [
            make_choose("l7_1", "Exercise 1.1", "Et Verbum caro factum est.", [
                "And the Word was made flesh.",
                "And the Word was with God.",
                "And the world was made through him.",
                "And the Word dwelt in the world.",
            ], "And the Word was made flesh."),
            make_choose("l7_2", "Exercise 1.2", "Et habitavit in nobis.", [
                "And dwelt among us.",
                "And came unto his own.",
                "And we saw his glory.",
                "And he was in the world.",
            ], "And dwelt among us."),
            make_choose("l7_3", "Exercise 1.3", "Et vidimus gloriam ejus.", [
                "And we saw his glory.",
                "And we received his grace.",
                "And he gave us his glory.",
                "And we knew his name.",
            ], "And we saw his glory."),
            make_choose("l7_4", "Exercise 1.4", "Plenum gratiæ et veritatis.", [
                "Full of grace and truth.",
                "Of the only-begotten of the Father.",
                "Glory and grace from the Father.",
                "Through grace and truth.",
            ], "Full of grace and truth."),
            make_choose("l7_5", "Exercise 1.5", "Joannes testimonium perhibet de ipso.", [
                "John bears witness of him.",
                "John came to bear witness of the light.",
                "John cries out saying.",
                "John was sent from God.",
            ], "John bears witness of him."),
            make_choose("l7_6", "Exercise 1.6", "Et clamat dicens.", [
                "And cries out, saying.",
                "And came, saying.",
                "And saw him, saying.",
                "And dwelt among us.",
            ], "And cries out, saying."),
            make_tiles("l7_7", "Exercise 2.1", "And the Word was made flesh.", ["Et", "Verbum", "caro", "factum", "est"], [
                [["Et"], ["Verbum"], ["caro"], ["factum", "est"]],
            ]),
            make_tiles("l7_8", "Exercise 2.2", "And dwelt among us.", ["et", "habitavit", "in", "nobis"], [
                [["et"], ["habitavit"], ["in", "nobis"]],
            ]),
            make_tiles("l7_9", "Exercise 2.3", "And we saw his glory.", ["et", "vidimus", "gloriam", "ejus"], [
                [["et"], ["vidimus"], ["gloriam", "ejus"]],
            ]),
            make_tiles("l7_10", "Exercise 2.4", "Full of grace and truth.", ["plenum", "gratiæ", "et", "veritatis"], [
                [["plenum"], ["gratiæ", "et", "veritatis"]],
            ]),
        ],
    }

    # ── LESSON 8: John 1:15b–17 ───────────────────────────────────────────────
    lessons["8"] = {
        "id": "8",
        "title": "per Jesum Christum",
        "verses": "John 1:15b–17",
        "passages": [
            tokenize_passage("John 1:15b", [
                ("Hic", "this one", " "),
                ("erat", "was", " "),
                ("quem", "whom (acc. sg. masc.)", " "),
                ("dixi", "I spoke of / said (1st sg. perf.)", ": "),
                ("Qui", "he who", " "),
                ("post", "after (+ accusative)", " "),
                ("me", "me (acc. sg.)", " "),
                ("venturus", "about to come (fut. act. part.)", " "),
                ("est", "is", ", "),
                ("ante", "before (+ accusative)", " "),
                ("me", "me", " "),
                ("factus", "made / preferred", " "),
                ("est", "has been", ": "),
                ("quia", "because", " "),
                ("prior", "earlier, before (comp. adj.)", " "),
                ("me", "than me (abl. of comparison)", " "),
                ("erat", "he was", "."),
            ]),
            tokenize_passage("John 1:16", [
                ("Et", "and", " "),
                ("de", "of, from (+ abl.)", " "),
                ("plenitudine", "the fulness (abl. sg. fem.)", " "),
                ("ejus", "of him, his", " "),
                ("nos", "we (nom. pl.)", " "),
                ("omnes", "all (nom. pl.)", " "),
                ("accepimus", "have received (1st pl. perf.)", ", "),
                ("et", "and", " "),
                ("gratiam", "grace (acc. sg.)", " "),
                ("pro", "for, upon (+ abl.)", " "),
                ("gratia", "grace (abl. sg.)", ":"),
            ]),
            tokenize_passage("John 1:17", [
                ("quia", "for, because", " "),
                ("lex", "the law (nom. sg. fem.)", " "),
                ("per", "through", " "),
                ("Moysen", "Moses (acc. sg.)", " "),
                ("data", "given (fem. sg.)", " "),
                ("est", "was", ", "),
                ("gratia", "grace (nom. sg. fem.)", " "),
                ("et", "and", " "),
                ("veritas", "truth (nom. sg. fem.)", " "),
                ("per", "through", " "),
                ("Jesum", "Jesus (acc. sg.)", " "),
                ("Christum", "Christ (acc. sg.)", " "),
                ("facta", "made / came (fem. sg.)", " "),
                ("est", "was", "."),
            ]),
        ],
        "words": [
            ["post (+ acc.)", "after, behind"],
            ["ante (+ acc.)", "before, in front of"],
            ["ventūrus, -a, -um", "about to come (fut. part. of veniō)"],
            ["quia", "because, for (also “that” in Vulgate)"],
            ["prior, prius", "earlier, former, before"],
            ["plēnitūdō, -inis (f.)", "fulness"],
            ["accipiō, -ere, accēpī", "to receive, take (accepimus = we received)"],
            ["prō (+ abl.)", "for, in place of, upon"],
            ["lēx, lēgis (f.)", "law"],
            ["Moysēs, Moysen (m.)", "Moses"],
            ["Jēsūs, Jēsum (m.)", "Jesus"],
            ["Chrīstus, -ī (m.)", "Christ, Anointed One"],
        ],
        "chartExtra": [
            {
                "value": "pron_ego_tu",
                "label": "Personal Pronouns (ego / nōs, tū / vōs)",
                "columns": ["Case", "1st sg. (I)", "1st pl. (we)", "2nd sg. (thou)"],
                "rows": [
                    ["Nom.", "ego", "nōs", "tū"],
                    ["Gen.", "meī", "nostrum / nostrī", "tuī"],
                    ["Dat.", "mihi", "nōbīs", "tibi"],
                    ["Acc.", "mē", "nōs", "tē"],
                    ["Abl.", "mē", "nōbīs", "tē"],
                ],
                "note": "Allen & Greenough §143. Notice mē is both accusative (post mē, ante mē) and ablative (prior mē).",
            }
        ],
        "rules": [
            {
                "title": "Future Active Participle (venturus est)",
                "rule": "-ūrus, -a, -um + sum expresses what is about to happen: Qui post me venturus est = “He who is to come after me” (Allen & Greenough §498).",
            },
            {
                "title": "Ablative of Comparison (prior me) & quia",
                "rule": "After a comparative adjective (prior, “earlier”), Latin can put the thing compared directly in the ablative without quam: prior me erat = “he was before me.” quia means “because, for” (and in Vulgate Latin also introduces indirect statements, Nunn §146).",
            },
            {
                "title": "Feminine Participle Agreement (data est, facta est)",
                "rule": "Compare the gender of the participle with its subject: Verbum factum est (neut.), mundus factus est (masc.), lex data est (fem.), gratia et veritas facta est (fem.).",
            },
        ],
        "practiceTitle": "John 1:15b–17",
        "practice": [
            make_choose("l8_1", "Exercise 1.1", "Qui post me venturus est, ante me factus est.", [
                "He who is to come after me is preferred before me.",
                "He who came before me was sent from God.",
                "He was in the beginning with God.",
                "He who believes in me has life.",
            ], "He who is to come after me is preferred before me."),
            make_choose("l8_2", "Exercise 1.2", "Quia prior me erat.", [
                "Because he was before me.",
                "Because he came after me.",
                "Because he was with God.",
                "For the law was given by Moses.",
            ], "Because he was before me."),
            make_choose("l8_3", "Exercise 1.3", "De plenitudine ejus nos omnes accepimus.", [
                "Of his fulness we all have received.",
                "We all saw his glory.",
                "He dwelt among us full of grace.",
                "All things were made through him.",
            ], "Of his fulness we all have received."),
            make_choose("l8_4", "Exercise 1.4", "Et gratiam pro gratia.", [
                "And grace for grace.",
                "And grace and truth.",
                "Full of grace and truth.",
                "Grace through Jesus Christ.",
            ], "And grace for grace."),
            make_choose("l8_5", "Exercise 1.5", "Quia lex per Moysen data est.", [
                "For the law was given through Moses.",
                "For grace came through Jesus Christ.",
                "Because John bore witness of him.",
                "For the Word was made flesh.",
            ], "For the law was given through Moses."),
            make_choose("l8_6", "Exercise 1.6", "Gratia et veritas per Jesum Christum facta est.", [
                "Grace and truth came through Jesus Christ.",
                "The law was given through Jesus Christ.",
                "We received grace and truth from Moses.",
                "Jesus Christ was full of grace and truth.",
            ], "Grace and truth came through Jesus Christ."),
            make_tiles("l8_7", "Exercise 2.1", "Because he was before me.", ["quia", "prior", "me", "erat"], [
                [["quia"], ["prior", "me"], ["erat"]],
            ]),
            make_tiles("l8_8", "Exercise 2.2", "Of his fulness we all have received.", ["de", "plenitudine", "ejus", "nos", "omnes", "accepimus"], [
                [["de", "plenitudine", "ejus"], ["nos", "omnes"], ["accepimus"]],
            ]),
            make_tiles("l8_9", "Exercise 2.3", "For the law was given through Moses.", ["quia", "lex", "per", "Moysen", "data", "est"], [
                [["quia"], ["lex"], ["per", "Moysen"], ["data", "est"]],
            ]),
            make_tiles("l8_10", "Exercise 2.4", "Grace and truth came through Jesus Christ.", ["gratia", "et", "veritas", "per", "Jesum", "Christum", "facta", "est"], [
                [["gratia", "et", "veritas"], ["per", "Jesum", "Christum"], ["facta", "est"]],
            ]),
        ],
    }

    # ── LESSON 9: John 1:18–19 ────────────────────────────────────────────────
    lessons["9"] = {
        "id": "9",
        "title": "Deum nemo vidit “no one has seen God”",
        "verses": "John 1:18–19",
        "passages": [
            tokenize_passage("John 1:18", [
                ("Deum", "God (acc. sg. — emphasized!)", " "),
                ("nemo", "no one (nom. sg.)", " "),
                ("vidit", "has seen (3rd sg. perf.)", " "),
                ("umquam", "ever, at any time", ": "),
                ("unigenitus", "the only-begotten", " "),
                ("Filius", "Son (nom. sg.)", ", "),
                ("qui", "who (nom. sg. masc.)", " "),
                ("est", "is", " "),
                ("in", "in (+ abl.)", " "),
                ("sinu", "the bosom (abl. sg. 4th decl.)", " "),
                ("Patris", "of the Father (gen. sg.)", ", "),
                ("ipse", "he himself", " "),
                ("enarravit", "has declared / made known (3rd sg. perf.)", "."),
            ]),
            tokenize_passage("John 1:19", [
                ("Et", "and", " "),
                ("hoc", "this (nom. sg. neut.)", " "),
                ("est", "is", " "),
                ("testimonium", "the testimony", " "),
                ("Joannis", "of John (gen. sg.)", ", "),
                ("quando", "when", " "),
                ("miserunt", "sent (3rd pl. perf.)", " "),
                ("Judæi", "the Jews (nom. pl.)", " "),
                ("ab", "from (+ abl.)", " "),
                ("Jerosolymis", "Jerusalem (abl. pl.)", " "),
                ("sacerdotes", "priests (acc. pl.)", " "),
                ("et", "and", " "),
                ("Levitas", "Levites (acc. pl.)", " "),
                ("ad", "to (+ acc.)", " "),
                ("eum", "him", " "),
                ("ut", "that, in order to", " "),
                ("interrogarent", "they might ask (3rd pl. impf. subj.)", " "),
                ("eum", "him", ": "),
                ("Tu", "thou, you (nom. sg.)", " "),
                ("quis", "who? (nom. sg.)", " "),
                ("es", "art / are (2nd sg. pres.)", "?"),
            ]),
        ],
        "words": [
            ["nēmō (nom. sg.)", "no one, nobody"],
            ["umquam", "ever, at any time"],
            ["sinus, -ūs (m., 4th decl.)", "bosom, fold, lap"],
            ["ēnarrō, -āre, -āvī", "to declare, explain, relate in full"],
            ["quandō", "when"],
            ["Jūdaeus, -ī (m.)", "Jew (Judaei = the Jews)"],
            ["Jerosolyma, -ōrum (pl.)", "Jerusalem"],
            ["sacerdōs, -dōtis (m.)", "priest"],
            ["Lēvīta, -ae (m.)", "Levite"],
            ["ad (+ acc.)", "to, toward"],
            ["interrogō, -āre", "to ask, question"],
            ["quis, quid", "who? what?"],
        ],
        "chartExtra": [
            {
                "value": "pron_qui",
                "label": "Relative Pronoun (quī, quae, quod — “who, which”)",
                "columns": ["Case", "Masc.", "Fem.", "Neut."],
                "rows": [
                    ["Nom. sg.", "quī", "quae", "quod"],
                    ["Gen. sg. (whose)", "cuius", "cuius", "cuius"],
                    ["Dat. sg. (to whom)", "cui", "cui", "cui"],
                    ["Acc. sg. (whom/which)", "quem", "quam", "quod"],
                    ["Abl. sg.", "quō", "quā", "quō"],
                    ["Nom. pl.", "quī", "quae", "quae"],
                ],
                "note": "Allen & Greenough §147. You have already met five of these in John 1: quod (1:3), cui (1:6), quæ (1:9), quī (1:12, 13, 15, 18), and quem (1:15)!",
            }
        ],
        "rules": [
            {
                "title": "Emphasis by Word Order (Deum nemo vidit umquam)",
                "rule": "Because Deum has the accusative -um ending, placing it first in the sentence does not make it the subject — it puts dramatic emphasis on “God”: “God no one has ever seen.”",
            },
            {
                "title": "Fourth Declension Ablative in -u (in sinu Patris)",
                "rule": "sinus, -ūs (“bosom”) belongs to the 4th declension, whose ablative singular ends in -ū (in sinū Patris, “in the bosom of the Father”).",
            },
            {
                "title": "Direct Question (Tu quis es?) & Purpose Clause (ut interrogarent)",
                "rule": "quis asks “who?” and es is 2nd sg. present of sum (“Who art thou?”). ut interrogārent repeats Lesson 4’s purpose clause: infinitive interrogāre + -nt (“in order that they might ask him”).",
            },
        ],
        "practiceTitle": "John 1:18–19",
        "practice": [
            make_choose("l9_1", "Exercise 1.1", "Deum nemo vidit umquam.", [
                "No one has ever seen God.",
                "God has seen every man.",
                "We saw the glory of God.",
                "No one knew God.",
            ], "No one has ever seen God."),
            make_choose("l9_2", "Exercise 1.2", "Unigenitus Filius, qui est in sinu Patris, ipse enarravit.", [
                "The only-begotten Son, who is in the bosom of the Father, he has declared him.",
                "The Son came from the Father into the world.",
                "The Father sent his only-begotten Son.",
                "We saw the glory of the only-begotten of the Father.",
            ], "The only-begotten Son, who is in the bosom of the Father, he has declared him."),
            make_choose("l9_3", "Exercise 1.3", "Et hoc est testimonium Joannis.", [
                "And this is the testimony of John.",
                "And John bore witness of him.",
                "Whose name was John.",
                "This man came for a witness.",
            ], "And this is the testimony of John."),
            make_choose("l9_4", "Exercise 1.4", "Miserunt Judæi ab Jerosolymis sacerdotes et Levitas ad eum.", [
                "The Jews sent from Jerusalem priests and Levites to him.",
                "The priests and Levites came from Jerusalem to God.",
                "John sent priests and Levites to Jerusalem.",
                "They asked the priests and Levites in Jerusalem.",
            ], "The Jews sent from Jerusalem priests and Levites to him."),
            make_choose("l9_5", "Exercise 1.5", "Ut interrogarent eum: Tu quis es?", [
                "That they might ask him: Who art thou?",
                "That they might believe him.",
                "And he cried out: Who art thou?",
                "That he might declare to them who he was.",
            ], "That they might ask him: Who art thou?"),
            make_choose("l9_6", "Exercise 1.6", "Qui est in sinu Patris.", [
                "Who is in the bosom of the Father.",
                "Who was in the beginning with God.",
                "Who came from the Father.",
                "Who is the only-begotten Son.",
            ], "Who is in the bosom of the Father."),
            make_tiles("l9_7", "Exercise 2.1", "No one has ever seen God.", ["Deum", "nemo", "vidit", "umquam"], [
                [["Deum"], ["nemo"], ["vidit"], ["umquam"]],
            ]),
            make_tiles("l9_8", "Exercise 2.2", "And this is the testimony of John.", ["Et", "hoc", "est", "testimonium", "Joannis"], [
                [["Et"], ["hoc"], ["est"], ["testimonium", "Joannis"]],
            ]),
            make_tiles("l9_9", "Exercise 2.3", "Who art thou?", ["Tu", "quis", "es"], [
                [["Tu"], ["quis"], ["es"]],
            ]),
            make_tiles("l9_10", "Exercise 2.4", "That they might ask him.", ["ut", "interrogarent", "eum"], [
                [["ut"], ["interrogarent"], ["eum"]],
            ]),
        ],
    }

    # ── LESSON 10: Unit 1 Review (John 1:1–19) ────────────────────────────────
    review_words = []
    seen_w = set()
    for n in range(1, 10):
        for pair in lessons[str(n)]["words"]:
            if pair[0] not in seen_w:
                seen_w.add(pair[0])
                review_words.append(pair)

    lessons["10"] = {
        "id": "10",
        "title": "Review of Unit 1 (John 1:1–19)",
        "verses": "John 1:1–19",
        "passages": [
            tokenize_passage("John 1:1", lessons["1"]["passages"][0]["tokens"] and [
                (t["word"], t["gloss"], t["after"]) for t in lessons["1"]["passages"][0]["tokens"]
            ]),
            tokenize_passage("John 1:14", [
                (t["word"], t["gloss"], t["after"]) for t in lessons["7"]["passages"][0]["tokens"]
            ]),
            tokenize_passage("John 1:18", [
                (t["word"], t["gloss"], t["after"]) for t in lessons["9"]["passages"][0]["tokens"]
            ]),
        ],
        "words": review_words,
        "chartExtra": [
            {
                "value": "unit1_cases_summary",
                "label": "Unit 1 Summary — 1st, 2nd & 3rd Declension Endings",
                "columns": ["Case", "1st (vīta)", "2nd (Deus / Verbum)", "3rd (homō / nōmen)"],
                "rows": [
                    ["Nom. sg.", "-a", "-us / -um", "(varies)"],
                    ["Gen. sg.", "-ae", "-ī", "-is"],
                    ["Dat. sg.", "-ae", "-ō", "-ī"],
                    ["Acc. sg.", "-am", "-um", "-em / (neut. = nom.)"],
                    ["Abl. sg.", "-ā", "-ō", "-e"],
                    ["Nom. pl.", "-ae", "-ī / -a", "-ēs / -a"],
                    ["Dat./Abl. pl.", "-īs", "-īs", "-ibus"],
                ],
                "note": "Master these endings and you can already parse the core nouns of the entire Latin Vulgate!",
            }
        ],
        "rules": [
            {
                "title": "1. Prepositions & Their Cases",
                "rule": "Ablative prepositions: in (location), sine, ā/ab, dē, ex, prō. Accusative prepositions: apud, per, in (motion/purpose), post, ante, ad.",
            },
            {
                "title": "2. Verb Tenses in John 1",
                "rule": "Present (-t / -nt: lucet, illuminat, credunt, perhibet, clamat); Imperfect (erat); Perfect Active (-ī, -it, -imus, -ērunt: dixi, fuit, venit, habitavit, vidimus, miserunt); Perfect Passive (factum est, facta sunt, data est, nati sunt); Imperfect Subjunctive with ut (perhiberet, crederent, interrogarent).",
            },
            {
                "title": "3. Pronouns & Word Order",
                "rule": "Latin has no “the,” uses case endings to allow emphatic word order (Deum nemo vidit umquam), and relies on clear pronouns: hic (this), ille (that), is/ea/id (he/she/it), ipse (himself), quī/quae/quod (who/which).",
            },
        ],
        "practiceTitle": "Unit 1 Review · John 1:1–19",
        "practice": [
            make_choose("l10_1", "Review 1.1", "In principio erat Verbum, et Deus erat Verbum.", [
                "In the beginning was the Word, and the Word was God.",
                "In the beginning God made the world.",
                "The Word was made flesh and dwelt among us.",
                "In him was life, and the life was the light of men.",
            ], "In the beginning was the Word, and the Word was God."),
            make_choose("l10_2", "Review 1.2", "Omnia per ipsum facta sunt, et sine ipso factum est nihil.", [
                "All things were made through him, and without him nothing was made.",
                "The world was made through him, and the world knew him not.",
                "He came unto his own, and his own received him not.",
                "He gave them power to become sons of God.",
            ], "All things were made through him, and without him nothing was made."),
            make_choose("l10_3", "Review 1.3", "Fuit homo missus a Deo, cui nomen erat Joannes.", [
                "There was a man sent from God, whose name was John.",
                "John bears witness of him and cries out.",
                "This man came for a witness of the light.",
                "This is the testimony of John.",
            ], "There was a man sent from God, whose name was John."),
            make_choose("l10_4", "Review 1.4", "Ut testimonium perhiberet de lumine, ut omnes crederent per illum.", [
                "That he might bear witness of the light, that all might believe through him.",
                "That they might ask him: Who art thou?",
                "He was not the light, but was sent from God.",
                "That was the true light, which enlightens every man.",
            ], "That he might bear witness of the light, that all might believe through him."),
            make_choose("l10_5", "Review 1.5", "Dedit eis potestatem filios Dei fieri, his qui credunt in nomine ejus.", [
                "He gave them power to become sons of God, to those who believe in his name.",
                "As many as received him are born of God.",
                "Of his fulness we all have received grace for grace.",
                "Grace and truth came through Jesus Christ.",
            ], "He gave them power to become sons of God, to those who believe in his name."),
            make_choose("l10_6", "Review 1.6", "Et Verbum caro factum est, et habitavit in nobis.", [
                "And the Word was made flesh, and dwelt among us.",
                "And we saw his glory, full of grace and truth.",
                "And the light shines in the darkness.",
                "And the Word was with God.",
            ], "And the Word was made flesh, and dwelt among us."),
            make_choose("l10_7", "Review 1.7", "Deum nemo vidit umquam: unigenitus Filius … ipse enarravit.", [
                "No one has ever seen God: the only-begotten Son … he has declared him.",
                "He who is to come after me is preferred before me.",
                "The law was given through Moses.",
                "The Jews sent priests and Levites to him.",
            ], "No one has ever seen God: the only-begotten Son … he has declared him."),
            make_tiles("l10_8", "Review 2.1", "In the beginning was the Word.", ["In", "principio", "erat", "Verbum"], [
                [["In", "principio"], ["erat"], ["Verbum"]],
            ]),
            make_tiles("l10_9", "Review 2.2", "And the light shines in darkness.", ["et", "lux", "in", "tenebris", "lucet"], [
                [["et"], ["lux"], ["in", "tenebris"], ["lucet"]],
            ]),
            make_tiles("l10_10", "Review 2.3", "And the Word was made flesh.", ["Et", "Verbum", "caro", "factum", "est"], [
                [["Et"], ["Verbum"], ["caro"], ["factum", "est"]],
            ]),
            make_tiles("l10_11", "Review 2.4", "Grace and truth came through Jesus Christ.", ["gratia", "et", "veritas", "per", "Jesum", "Christum", "facta", "est"], [
                [["gratia", "et", "veritas"], ["per", "Jesum", "Christum"], ["facta", "est"]],
            ]),
            make_tiles("l10_12", "Review 2.5", "No one has ever seen God.", ["Deum", "nemo", "vidit", "umquam"], [
                [["Deum"], ["nemo"], ["vidit"], ["umquam"]],
            ]),
        ],
    }

    unit_map = [
        {"lesson": "I", "verses": "John 1:1–2", "about": "No article in Latin; 2nd declension (-us/-um/-o); in + abl., apud + acc.; erat", "status": "Ready"},
        {"lesson": "II", "verses": "John 1:3–4", "about": "Neuter plural -a (omnia); perfect passive (factum est / facta sunt); per, sine; hominum", "status": "Ready"},
        {"lesson": "III", "verses": "John 1:5–6", "about": "1st declension (tenebrae / in tenebris); present lucet vs. perfect fuit / comprehenderunt; cui nomen erat", "status": "Ready"},
        {"lesson": "IV", "verses": "John 1:7–8", "about": "Purpose clauses (ut + imperfect subjunctive); in + acc.; demonstratives hic & ille; de + abl.", "status": "Ready"},
        {"lesson": "V", "verses": "John 1:9–11", "about": "Adjective agreement (lux vera); present participle (venientem); substantive adjectives (in propria, sui)", "status": "Ready"},
        {"lesson": "VI", "verses": "John 1:12–13", "about": "Dative indirect object (dedit eis); Vulgate credere in; deponent nascor (nati sunt); ex + abl.", "status": "Ready"},
        {"lesson": "VII", "verses": "John 1:14–15a", "about": "Universal perfect endings (-i, -isti, -it, -imus, -istis, -erunt); genitive with plenus; dicens", "status": "Ready"},
        {"lesson": "VIII", "verses": "John 1:15b–17", "about": "Future participle (venturus est); ablative of comparison (prior me); quia; feminine data est / facta est", "status": "Ready"},
        {"lesson": "IX", "verses": "John 1:18–19", "about": "Emphatic word order (Deum nemo vidit); 4th declension (in sinu); direct question (Tu quis es?)", "status": "Ready"},
        {"lesson": "X", "verses": "John 1:1–19", "about": "Unit 1 Review — The Prologue of John (cases, prepositions, tenses, pronouns)", "status": "Ready"},
    ]

    data = {
        "version": 1,
        "lang": "latin",
        "langLabel": "Latin",
        "storageKey": "gallicantus-wb-latin-unit1",
        "title": "Reading John · Latin (Draft)",
        "summary": "Unit 1 (Lessons 1–10): An inductive beginner Latin course through the Prologue of John (John 1:1–19) in the Clementine Vulgate, grounded in Allen & Greenough (1903) and H. P. V. Nunn (1922).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": [str(i) for i in range(1, 11)],
        "unitMap": unit_map,
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Draft Unit 1 (dev-site only). Latin text: Sixto-Clementine Vulgate (1592, public domain) with Douay-Rheims (1899). Grammar grounded in Allen & Greenough’s New Latin Grammar (1903, public domain) and H. P. V. Nunn’s Introduction to Ecclesiastical Latin (1922, public domain). Vocabulary verified against Lewis & Short and Whitaker’s Words.",
            "links": [
                {"title": "Allen & Greenough’s New Latin Grammar (1903)", "href": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0001", "site": "Perseus Digital Library"},
                {"title": "H. P. V. Nunn — Introduction to Ecclesiastical Latin (1922)", "href": "https://archive.org/details/introductiontoec00nunnuoft", "site": "Internet Archive"},
            ],
        },
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes): {len(lessons)} lessons, {sum(len(l['practice']) for l in lessons.values())} exercises, {len(review_words)} unique Unit 1 vocab words.")


if __name__ == "__main__":
    build()
