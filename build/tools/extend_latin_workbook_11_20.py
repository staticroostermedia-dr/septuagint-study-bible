#!/usr/bin/env python3
"""
Extend workbook/data/latin_unit1.json with Unit 2 (Lessons 11–20: John 1:20–51),
completing the entire Gospel of John Chapter 1 in Clementine Vulgate Latin.
"""
import json
import os
import re

ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"
PATH = f"{ROOT}/workbook/data/latin_unit1.json"

PROPER_TILES = {
    "Deus", "Deum", "Deo", "Dei", "Verbum", "Joannes", "Joannis", "Joanne",
    "Moysen", "Moyses", "Jesum", "Jesus", "Christum", "Christus", "Patre", "Patris",
    "Filius", "Filium", "Judæi", "Jerosolymis", "Levitas", "Elias", "Isaias",
    "Domini", "Bethania", "Jordanem", "Israël", "Israëlita", "Spiritum", "Spiritu",
    "Sancto", "Rabbi", "Magister", "Andreas", "Andreæ", "Simonis", "Simonem", "Simon",
    "Petri", "Petrus", "Messiam", "Jona", "Cephas", "Galilæam", "Philippum", "Philippus",
    "Bethsaida", "Nathanaël", "Joseph", "Nazareth",
}


def norm_tile(w: str) -> str:
    return w if w in PROPER_TILES else w.lower()


def tok(ref, pairs):
    return {"ref": ref, "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs]}


def choose(qid, ref, latin, options, answer):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": latin,
        "prompt": "Translate into English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {latin} = {answer}",
        "no": f"Check the Latin: {latin} = {answer}",
    }


def tiles(qid, ref, english, target, clauses=None):
    nt = [norm_tile(w) for w in target]
    joined = " ".join(target)
    item = {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Latin:",
        "tiles": list(nt),
        "target": list(nt),
        "yes": f"Yes. {joined}.",
        "no": f"Order: {joined}.",
    }
    if clauses:
        item["clauses"] = [[[norm_tile(w) for w in grp] for grp in cl] for cl in clauses]
    return item


def main():
    data = json.load(open(PATH, encoding="utf-8"))
    lessons = data["lessons"]

    # ── LESSON 11: John 1:20–22 ───────────────────────────────────────────────
    lessons["11"] = {
        "id": "11",
        "title": "confessus est “he confessed”",
        "verses": "John 1:20–22",
        "passages": [
            tok("John 1:20", [
                ("Et", "and", " "), ("confessus", "confessed (deponent part.)", " "), ("est", "he has / did", ", "),
                ("et", "and", " "), ("non", "not", " "), ("negavit", "denied (3rd sg. perf.)", ", "),
                ("et", "and", " "), ("confessus", "confessed", " "), ("est", "he", ": "),
                ("Quia", "that (Vulgate indirect speech)", " "), ("non", "not", " "), ("sum", "I am", " "),
                ("ego", "I (emphatic)", " "), ("Christus", "the Christ", "."),
            ]),
            tok("John 1:21", [
                ("Et", "and", " "), ("interrogaverunt", "they asked (3rd pl. perf.)", " "), ("eum", "him", ": "),
                ("Quid", "what? (acc. sg. neut.)", " "), ("ergo", "therefore, then", "? "),
                ("Elias", "Elijah", " "), ("es", "art / are (2nd sg.)", " "), ("tu", "thou / you", "? "),
                ("Et", "and", " "), ("dixit", "he said", ": "), ("Non", "not", " "), ("sum", "I am", ". "),
                ("Propheta", "the prophet", " "), ("es", "art", " "), ("tu", "thou", "? "),
                ("Et", "and", " "), ("respondit", "he answered (3rd sg. perf.)", ": "), ("Non", "no", "."),
            ]),
            tok("John 1:22", [
                ("Dixerunt", "they said (3rd pl. perf.)", " "), ("ergo", "therefore", " "), ("ei", "to him (dat. sg.)", ": "),
                ("Quis", "who?", " "), ("es", "art thou", " "), ("ut", "that, so that (+ subj.)", " "),
                ("responsum", "an answer (acc. sg. neut.)", " "), ("demus", "we may give (1st pl. pres. subj.)", " "),
                ("his", "to those (dat. pl.)", " "), ("qui", "who", " "), ("miserunt", "sent", " "), ("nos", "us (acc. pl.)", "? "),
                ("quid", "what?", " "), ("dicis", "sayest thou (2nd sg. pres.)", " "), ("de", "concerning", " "), ("teipso", "thyself (abl. sg.)", "?"),
            ]),
        ],
        "words": [
            ["cōnfiteor, -ērī, cōnfessus sum", "to confess, acknowledge (deponent)"],
            ["negō, -āre, -āvī", "to deny, refuse"],
            ["ergō", "therefore, then"],
            ["prophēta, -ae (m.)", "prophet (1st decl. masc.)"],
            ["respondeō, -ēre, respondī", "to answer, reply"],
            ["respōnsum, -ī (n.)", "answer, reply"],
            ["dēmus (pres. subj. of dō)", "that we may give"],
            ["tēipsum / tēipsō", "yourself, thyself"],
        ],
        "chartExtra": [
            {
                "value": "deponent_perf",
                "label": "Deponent Verbs (Passive Form, Active Meaning)",
                "columns": ["Latin Form", "Meaning"],
                "rows": [
                    ["cōnfessus est (cōnfiteor)", "he confessed"],
                    ["nātī sunt (nāscor)", "they were born"],
                    ["secūtī sunt (sequor)", "they followed"],
                    ["intuitus (intueor)", "having looked upon"],
                ],
                "note": "Allen & Greenough §190. Deponent verbs look passive (-or, -us est), but translate actively!",
            }
        ],
        "rules": [
            {
                "title": "Vulgate quia = “that” After Verbs of Saying",
                "rule": "Classical Latin uses accusative + infinitive for indirect speech, but Vulgate Latin follows Greek ὅτι with quia: confessus est: Quia non sum ego Christus (“he confessed, ‘I am not the Christ’”, Nunn §146).",
            },
            {
                "title": "Present Subjunctive in Purpose Clauses (ut responsum demus)",
                "rule": "After a present main verb (Quis es?), ut takes the present subjunctive: dēmus (“that we may give”, from dō, dare).",
            },
            {
                "title": "First-Declension Masculine Nouns (propheta, Levita)",
                "rule": "A handful of 1st-declension nouns ending in -a are masculine because they denote male roles: prophēta (“prophet”), Lēvīta (“Levite”).",
            },
        ],
        "practiceTitle": "John 1:20–22",
        "practice": [
            choose("l11_1", "Exercise 1.1", "Et confessus est, et non negavit.", [
                "And he confessed, and did not deny.",
                "And he answered, and did not confess.",
                "And they asked him, and he answered not.",
                "And he said: I am the Christ.",
            ], "And he confessed, and did not deny."),
            choose("l11_2", "Exercise 1.2", "Non sum ego Christus.", [
                "I am not the Christ.",
                "Art thou the Christ?",
                "I am not Elijah.",
                "Who art thou?",
            ], "I am not the Christ."),
            choose("l11_3", "Exercise 1.3", "Propheta es tu? Et respondit: Non.", [
                "Art thou the prophet? And he answered: No.",
                "Art thou Elijah? And he said: I am not.",
                "Who art thou? And he answered them.",
                "What sayest thou of thyself?",
            ], "Art thou the prophet? And he answered: No."),
            choose("l11_4", "Exercise 1.4", "Ut responsum demus his qui miserunt nos.", [
                "That we may give an answer to those who sent us.",
                "That they might ask him who sent him.",
                "And they said to him: Who art thou?",
                "Because he gave an answer to them.",
            ], "That we may give an answer to those who sent us."),
            choose("l11_5", "Exercise 1.5", "Quid dicis de teipso?", [
                "What sayest thou of thyself?",
                "Who sent thee to us?",
                "What therefore? Art thou Elijah?",
                "Why dost thou baptize?",
            ], "What sayest thou of thyself?"),
            tiles("l11_6", "Exercise 2.1", "I am not the Christ.", ["non", "sum", "ego", "Christus"], [
                [["non", "sum"], ["ego"], ["Christus"]],
            ]),
            tiles("l11_7", "Exercise 2.2", "Art thou the prophet?", ["propheta", "es", "tu"], [
                [["propheta"], ["es"], ["tu"]],
            ]),
            tiles("l11_8", "Exercise 2.3", "What sayest thou of thyself?", ["quid", "dicis", "de", "teipso"], [
                [["quid"], ["dicis"], ["de", "teipso"]],
            ]),
        ],
    }

    # ── LESSON 12: John 1:23–25 ───────────────────────────────────────────────
    lessons["12"] = {
        "id": "12",
        "title": "vox clamantis “voice of one crying”",
        "verses": "John 1:23–25",
        "passages": [
            tok("John 1:23", [
                ("Ait", "he said (defective verb)", ": "), ("Ego", "I [am]", " "), ("vox", "the voice (nom. sg. fem.)", " "),
                ("clamantis", "of one crying out (gen. sg. pres. part.)", " "), ("in", "in", " "), ("deserto", "the wilderness (abl. sg.)", ": "),
                ("Dirigite", "make straight! (pl. imperative)", " "), ("viam", "the way (acc. sg. fem.)", " "),
                ("Domini", "of the Lord (gen. sg.)", ", "), ("sicut", "as, just as", " "), ("dixit", "said", " "),
                ("Isaias", "Isaiah", " "), ("propheta", "the prophet", "."),
            ]),
            tok("John 1:24", [
                ("Et", "and", " "), ("qui", "those who", " "), ("missi", "sent (perf. pass. part. masc. pl.)", " "),
                ("fuerant", "had been (3rd pl. plupf. of sum)", ", "), ("erant", "were", " "), ("ex", "from, of", " "),
                ("pharisæis", "the Pharisees (abl. pl.)", "."),
            ]),
            tok("John 1:25", [
                ("Et", "and", " "), ("interrogaverunt", "they asked", " "), ("eum", "him", ", "), ("et", "and", " "),
                ("dixerunt", "said", " "), ("ei", "to him", ": "), ("Quid", "why? what?", " "), ("ergo", "then", " "),
                ("baptizas", "dost thou baptize (2nd sg. pres.)", ", "), ("si", "if", " "), ("tu", "thou", " "),
                ("non", "not", " "), ("es", "art", " "), ("Christus", "the Christ", ", "), ("neque", "nor", " "),
                ("Elias", "Elijah", ", "), ("neque", "nor", " "), ("propheta", "the prophet", "?"),
            ]),
        ],
        "words": [
            ["āiō (ait = he says / said)", "to say, affirm"],
            ["vōx, vōcis (f.)", "voice"],
            ["dēsertum, -ī (n.)", "wilderness, desert"],
            ["dīrigō, -ere", "to make straight, direct (dīrigite = make straight!)"],
            ["via, -ae (f.)", "way, road, path"],
            ["Dominus, -ī (m.)", "Lord, master"],
            ["sīcut", "as, just as"],
            ["baptīzō, -āre", "to baptize"],
            ["sī", "if"],
        ],
        "chartExtra": [
            {
                "value": "plupf_sum",
                "label": "Pluperfect of sum (used in Pluperfect Passive)",
                "columns": ["Form", "Meaning"],
                "rows": [
                    ["fueram / erām", "I had been"],
                    ["fuerat / erat", "he / she / it had been"],
                    ["fuerant / erant", "they had been (missī fuerant = had been sent)"],
                ],
                "note": "In Ecclesiastical Latin, missī fuerant (“they had been sent”) often replaces Classical missī erant (Nunn §100).",
            }
        ],
        "rules": [
            {
                "title": "Genitive Present Participle (vox clamantis)",
                "rule": "clāmantis is the genitive singular of clāmāns (“crying out”), used substantively: “the voice of one crying in the wilderness.”",
            },
            {
                "title": "Plural Imperative (-te: Dirigite)",
                "rule": "Plural commands in Latin end in -te: dīrigite (“make straight!”), venīte (“come!”), vidēte (“see!”).",
            },
            {
                "title": "Pluperfect Passive (missi fuerant)",
                "rule": "Perfect passive participle + pluperfect/imperfect of sum = “had been”: quī missī fuerant (“those who had been sent”).",
            },
        ],
        "practiceTitle": "John 1:23–25",
        "practice": [
            choose("l12_1", "Exercise 1.1", "Ego vox clamantis in deserto.", [
                "I am the voice of one crying in the wilderness.",
                "Make straight the way of the Lord.",
                "As Isaiah the prophet said.",
                "Those who had been sent were from the Pharisees.",
            ], "I am the voice of one crying in the wilderness."),
            choose("l12_2", "Exercise 1.2", "Dirigite viam Domini, sicut dixit Isaias propheta.", [
                "Make straight the way of the Lord, as Isaiah the prophet said.",
                "Behold the Lamb of God, as Isaiah said.",
                "I baptize in water in the wilderness.",
                "Why then dost thou baptize?",
            ], "Make straight the way of the Lord, as Isaiah the prophet said."),
            choose("l12_3", "Exercise 1.3", "Et qui missi fuerant, erant ex pharisæis.", [
                "And those who had been sent were from the Pharisees.",
                "And the Pharisees sent priests and Levites.",
                "And they asked him from the Pharisees.",
                "And John was sent from God.",
            ], "And those who had been sent were from the Pharisees."),
            choose("l12_4", "Exercise 1.4", "Quid ergo baptizas, si tu non es Christus?", [
                "Why then dost thou baptize, if thou art not the Christ?",
                "Who art thou, if thou art not Elijah?",
                "I baptize in water, because I am not the Christ.",
                "What sayest thou of thyself?",
            ], "Why then dost thou baptize, if thou art not the Christ?"),
            tiles("l12_5", "Exercise 2.1", "Make straight the way of the Lord.", ["Dirigite", "viam", "Domini"], [
                [["Dirigite"], ["viam", "Domini"]],
            ]),
            tiles("l12_6", "Exercise 2.2", "I am the voice of one crying in the wilderness.", ["Ego", "vox", "clamantis", "in", "deserto"], [
                [["Ego"], ["vox", "clamantis"], ["in", "deserto"]],
            ]),
            tiles("l12_7", "Exercise 2.3", "If thou art not the Christ.", ["si", "tu", "non", "es", "Christus"], [
                [["si"], ["tu"], ["non", "es"], ["Christus"]],
            ]),
        ],
    }

    # ── LESSON 13: John 1:26–28 ───────────────────────────────────────────────
    lessons["13"] = {
        "id": "13",
        "title": "in aqua “in water”",
        "verses": "John 1:26–28",
        "passages": [
            tok("John 1:26", [
                ("Respondit", "answered", " "), ("eis", "them (dat. pl.)", " "), ("Joannes", "John", ", "),
                ("dicens", "saying", ": "), ("Ego", "I", " "), ("baptizo", "baptize (1st sg. pres.)", " "),
                ("in", "in", " "), ("aqua", "water (abl. sg.)", ": "), ("medius", "in the midst (nom. sg.)", " "),
                ("autem", "but", " "), ("vestrum", "of you (partitive gen.)", " "), ("stetit", "has stood (3rd sg. perf.)", ", "),
                ("quem", "whom (acc. sg.)", " "), ("vos", "you (nom. pl.)", " "), ("nescitis", "know not (2nd pl. pres.)", "."),
            ]),
            tok("John 1:27", [
                ("Ipse", "he himself", " "), ("est", "is", " "), ("qui", "who", " "), ("post", "after", " "),
                ("me", "me", " "), ("venturus", "to come", " "), ("est", "is", ", "), ("qui", "who", " "),
                ("ante", "before", " "), ("me", "me", " "), ("factus", "made / preferred", " "), ("est", "is", ": "),
                ("cujus", "whose (gen. sg.)", " "), ("ego", "I", " "), ("non", "not", " "), ("sum", "am", " "),
                ("dignus", "worthy (nom. sg. masc.)", " "), ("ut", "that (+ subj.)", " "), ("solvam", "I should loose (1st sg. pres. subj.)", " "),
                ("ejus", "his", " "), ("corrigiam", "strap / latchet (acc. sg.)", " "), ("calceamenti", "of [his] sandal (gen. sg.)", "."),
            ]),
            tok("John 1:28", [
                ("Hæc", "these things (nom. pl. neut.)", " "), ("in", "in", " "), ("Bethania", "Bethany (abl. sg.)", " "),
                ("facta", "done / happened (neut. pl.)", " "), ("sunt", "were", " "), ("trans", "across, beyond (+ acc.)", " "),
                ("Jordanem", "the Jordan (acc. sg.)", ", "), ("ubi", "where", " "), ("erat", "was", " "),
                ("Joannes", "John", " "), ("baptizans", "baptizing (pres. part. nom. sg.)", "."),
            ]),
        ],
        "words": [
            ["aqua, -ae (f.)", "water"],
            ["medius, -a, -um", "middle, in the midst of"],
            ["vestrum (gen. pl. of vōs)", "of you (partitive)"],
            ["stō, stāre, stetī", "to stand (stetit = has stood)"],
            ["nesciō, -īre", "not to know, be ignorant of"],
            ["dignus, -a, -um", "worthy"],
            ["solvō, -ere, solvī", "to untie, loose, release"],
            ["corrigia, -ae (f.)", "strap, shoelace, latchet"],
            ["calceāmentum, -ī (n.)", "sandal, shoe"],
            ["trāns (+ acc.)", "across, beyond"],
            ["ubi", "where"],
        ],
        "chartExtra": [
            {
                "value": "baptizo_pres",
                "label": "First Conjugation Present Active (baptīzō)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["baptīz-ō — I baptize", "baptīz-āmus — we baptize"],
                    ["baptīz-ās — thou baptizest", "baptīz-ātis — you baptize"],
                    ["baptīz-at — he baptizes", "baptīz-ant — they baptize"],
                ],
                "note": "You have now seen baptīzō (1:26), baptīzās (1:25), and baptīzat (1:33) right in John 1!",
            }
        ],
        "rules": [
            {
                "title": "Partitive Genitive (medius vestrum)",
                "rule": "vestrum (“of you”) is the partitive genitive of vōs: medius vestrum stetit = “there stands one in the midst of you.”",
            },
            {
                "title": "dignus ut + Subjunctive (dignus ut solvam)",
                "rule": "In Vulgate Latin, dignus (“worthy”) frequently takes ut + subjunctive (instead of Classical quī + subj.): non sum dignus ut solvam (“I am not worthy to loose”, Nunn §141).",
            },
            {
                "title": "Neuter Plural haec (“these things”)",
                "rule": "haec is the neuter nominative plural of hic — taking the neuter plural verb facta sunt: Haec in Bethania facta sunt (“These things were done in Bethany”).",
            },
        ],
        "practiceTitle": "John 1:26–28",
        "practice": [
            choose("l13_1", "Exercise 1.1", "Ego baptizo in aqua.", [
                "I baptize in water.",
                "He baptizes in the Holy Spirit.",
                "Why dost thou baptize?",
                "John was baptizing across the Jordan.",
            ], "I baptize in water."),
            choose("l13_2", "Exercise 1.2", "Medius autem vestrum stetit, quem vos nescitis.", [
                "But there stands one in the midst of you, whom you know not.",
                "He who comes after me is preferred before me.",
                "I did not know him.",
                "He came unto his own, and they received him not.",
            ], "But there stands one in the midst of you, whom you know not."),
            choose("l13_3", "Exercise 1.3", "Cujus ego non sum dignus ut solvam ejus corrigiam calceamenti.", [
                "The strap of whose sandal I am not worthy to loose.",
                "Whose name was John.",
                "He who is to come after me.",
                "Because he was before me.",
            ], "The strap of whose sandal I am not worthy to loose."),
            choose("l13_4", "Exercise 1.4", "Hæc in Bethania facta sunt trans Jordanem.", [
                "These things were done in Bethany across the Jordan.",
                "John was sent from Jerusalem across the Jordan.",
                "All things were made through him.",
                "Where John was baptizing.",
            ], "These things were done in Bethany across the Jordan."),
            tiles("l13_5", "Exercise 2.1", "I baptize in water.", ["Ego", "baptizo", "in", "aqua"], [
                [["Ego"], ["baptizo"], ["in", "aqua"]],
            ]),
            tiles("l13_6", "Exercise 2.2", "These things were done in Bethany.", ["Hæc", "in", "Bethania", "facta", "sunt"], [
                [["Hæc"], ["in", "Bethania"], ["facta", "sunt"]],
            ]),
            tiles("l13_7", "Exercise 2.3", "Where John was baptizing.", ["ubi", "erat", "Joannes", "baptizans"], [
                [["ubi"], ["erat"], ["Joannes"], ["baptizans"]],
            ]),
        ],
    }

    # ── LESSON 14: John 1:29–31 ───────────────────────────────────────────────
    lessons["14"] = {
        "id": "14",
        "title": "Ecce agnus Dei “Behold the Lamb of God”",
        "verses": "John 1:29–31",
        "passages": [
            tok("John 1:29", [
                ("Altera", "the next (abl. sg. fem.)", " "), ("die", "day (abl. sg. 5th decl.)", " "),
                ("vidit", "saw", " "), ("Joannes", "John", " "), ("Jesum", "Jesus (acc. sg.)", " "),
                ("venientem", "coming (acc. sg. pres. part.)", " "), ("ad", "to", " "), ("se", "himself (acc. refl.)", ", "),
                ("et", "and", " "), ("ait", "said", ": "), ("Ecce", "behold!", " "), ("agnus", "the Lamb (nom. sg.)", " "),
                ("Dei", "of God", ", "), ("ecce", "behold", " "), ("qui", "he who", " "),
                ("tollit", "takes away (3rd sg. pres.)", " "), ("peccatum", "the sin (acc. sg. neut.)", " "), ("mundi", "of the world (gen. sg.)", "."),
            ]),
            tok("John 1:30", [
                ("Hic", "this one", " "), ("est", "is", " "), ("de", "of, concerning", " "), ("quo", "whom (abl. sg.)", " "),
                ("dixi", "I spoke", ": "), ("Post", "after", " "), ("me", "me", " "), ("venit", "comes", " "),
                ("vir", "a man", " "), ("qui", "who", " "), ("ante", "before", " "), ("me", "me", " "),
                ("factus", "made / preferred", " "), ("est", "is", ": "), ("quia", "because", " "), ("prior", "before", " "),
                ("me", "me", " "), ("erat", "he was", ":"),
            ]),
            tok("John 1:31", [
                ("et", "and", " "), ("ego", "I", " "), ("nesciebam", "knew not (1st sg. impf.)", " "), ("eum", "him", ", "),
                ("sed", "but", " "), ("ut", "that (+ subj.)", " "), ("manifestetur", "he might be made manifest (3rd sg. pres. pass. subj.)", " "),
                ("in", "in", " "), ("Israël", "Israel", ", "), ("propterea", "therefore, for this reason", " "),
                ("veni", "I came (1st sg. perf.)", " "), ("ego", "I", " "), ("in", "in", " "), ("aqua", "water", " "), ("baptizans", "baptizing", "."),
            ]),
        ],
        "words": [
            ["alter, altera, alterum", "the other, the next"],
            ["diēs, diēī (m./f., 5th decl.)", "day (altera die = the next day)"],
            ["ecce", "behold! look!"],
            ["agnus, -ī (m.)", "lamb"],
            ["tollō, tollere", "to lift up, take away"],
            ["peccātum, -ī (n.)", "sin"],
            ["manifestō, -āre", "to make manifest, reveal"],
            ["proptereā", "therefore, for this reason"],
        ],
        "chartExtra": [
            {
                "value": "impf_bam",
                "label": "Imperfect Indicative Active (-bam, -bās, -bat)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["nesciē-bam — I did not know", "nesciē-bāmus — we did not know"],
                    ["nesciē-bās — thou didst not know", "nesciē-bātis — you did not know"],
                    ["nesciē-bat — he did not know", "nesciē-bant — they did not know"],
                ],
                "note": "Spot -ba- inside any Latin verb (nesciēbam, stābat) and you immediately know it’s Imperfect (“was …ing / used to …” )!",
            }
        ],
        "rules": [
            {
                "title": "Ablative of Time When (Altera die)",
                "rule": "Latin expresses “on what day / at what time” with the bare ablative (no preposition): Alterā diē (“on the next day”); diē illō (“on that day”, 1:39).",
            },
            {
                "title": "Imperfect Active Marker -ba- (nesciebam)",
                "rule": "The syllable -ba- marks the imperfect tense across all regular Latin verbs: nesciē-ba-m (“I did not know”), stā-ba-t (“was standing”, 1:35).",
            },
            {
                "title": "Passive Ending -tur (ut manifestetur)",
                "rule": "Final -tur marks 3rd sg. passive: ut manifestētur (“that he may be made manifest / revealed”).",
            },
        ],
        "practiceTitle": "John 1:29–31",
        "practice": [
            choose("l14_1", "Exercise 1.1", "Ecce agnus Dei, ecce qui tollit peccatum mundi.", [
                "Behold the Lamb of God, behold him who takes away the sin of the world.",
                "Behold a true Israelite, in whom there is no guile.",
                "This is the Son of God, who came into the world.",
                "John saw Jesus coming to him.",
            ], "Behold the Lamb of God, behold him who takes away the sin of the world."),
            choose("l14_2", "Exercise 1.2", "Altera die vidit Joannes Jesum venientem ad se.", [
                "The next day John saw Jesus coming to him.",
                "The next day John was standing with two disciples.",
                "Jesus saw Nathanael coming to him.",
                "John bore witness of Jesus.",
            ], "The next day John saw Jesus coming to him."),
            choose("l14_3", "Exercise 1.3", "Et ego nesciebam eum.", [
                "And I did not know him.",
                "And the world knew him not.",
                "Whom you do not know.",
                "And I saw him.",
            ], "And I did not know him."),
            choose("l14_4", "Exercise 1.4", "Sed ut manifestetur in Israël.", [
                "But that he might be made manifest in Israel.",
                "For this reason I came baptizing in water.",
                "Because he was before me.",
                "Thou art the King of Israel.",
            ], "But that he might be made manifest in Israel."),
            tiles("l14_5", "Exercise 2.1", "Behold the Lamb of God.", ["Ecce", "agnus", "Dei"], [
                [["Ecce"], ["agnus", "Dei"]],
            ]),
            tiles("l14_6", "Exercise 2.2", "Who takes away the sin of the world.", ["qui", "tollit", "peccatum", "mundi"], [
                [["qui"], ["tollit"], ["peccatum", "mundi"]],
            ]),
            tiles("l14_7", "Exercise 2.3", "And I did not know him.", ["et", "ego", "nesciebam", "eum"], [
                [["et"], ["ego"], ["nesciebam"], ["eum"]],
            ]),
        ],
    }

    # ── LESSON 15: John 1:32–34 ───────────────────────────────────────────────
    lessons["15"] = {
        "id": "15",
        "title": "vidi Spiritum “I saw the Spirit”",
        "verses": "John 1:32–34",
        "passages": [
            tok("John 1:32", [
                ("Et", "and", " "), ("testimonium", "witness", " "), ("perhibuit", "bore (3rd sg. perf.)", " "),
                ("Joannes", "John", ", "), ("dicens", "saying", ": "), ("Quia", "that", " "), ("vidi", "I saw (1st sg. perf.)", " "),
                ("Spiritum", "the Spirit (acc. sg. 4th decl.)", " "), ("descendentem", "descending (acc. sg. pres. part.)", " "),
                ("quasi", "as, like", " "), ("columbam", "a dove (acc. sg. fem.)", " "), ("de", "from", " "),
                ("cælo", "heaven (abl. sg.)", ", "), ("et", "and", " "), ("mansit", "remained (3rd sg. perf.)", " "),
                ("super", "upon (+ acc.)", " "), ("eum", "him", "."),
            ]),
            tok("John 1:33", [
                ("Et", "and", " "), ("ego", "I", " "), ("nesciebam", "knew not", " "), ("eum", "him", ": "),
                ("sed", "but", " "), ("qui", "he who", " "), ("misit", "sent (3rd sg. perf.)", " "), ("me", "me", " "),
                ("baptizare", "to baptize (pres. inf.)", " "), ("in", "in", " "), ("aqua", "water", ", "),
                ("ille", "he", " "), ("mihi", "to me (dat. sg.)", " "), ("dixit", "said", ": "),
                ("Super", "upon", " "), ("quem", "whom", " "), ("videris", "thou shalt see (2nd sg. fut. perf.)", " "),
                ("Spiritum", "the Spirit", " "), ("descendentem", "descending", ", "), ("et", "and", " "),
                ("manentem", "remaining (acc. sg. pres. part.)", " "), ("super", "upon", " "), ("eum", "him", ", "),
                ("hic", "this one", " "), ("est", "is", " "), ("qui", "who", " "), ("baptizat", "baptizes", " "),
                ("in", "in", " "), ("Spiritu", "the Spirit (abl. sg. 4th decl.)", " "), ("Sancto", "Holy (abl. sg.)", "."),
            ]),
            tok("John 1:34", [
                ("Et", "and", " "), ("ego", "I", " "), ("vidi", "have seen", ": "), ("et", "and", " "),
                ("testimonium", "witness", " "), ("perhibui", "I have borne (1st sg. perf.)", " "), ("quia", "that", " "),
                ("hic", "this one", " "), ("est", "is", " "), ("Filius", "the Son", " "), ("Dei", "of God", "."),
            ]),
        ],
        "words": [
            ["Spīritus, -ūs (m., 4th decl.)", "Spirit, breath"],
            ["dēscendō, -ere, -scendī", "to come down, descend"],
            ["columba, -ae (f.)", "dove"],
            ["caelum, -ī (n.)", "heaven, sky"],
            ["maneō, manēre, mānsī", "to remain, abide, stay"],
            ["super (+ acc.)", "upon, over, above"],
            ["sānctus, -a, -um", "holy, sacred"],
        ],
        "chartExtra": [
            {
                "value": "decl4_spiritus",
                "label": "Fourth Declension (Spīritus, “Spirit” / sinus)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["Nom. Spīrit-us", "Spīrit-ūs"],
                    ["Gen. Spīrit-ūs", "Spīrit-uum"],
                    ["Dat. Spīrit-uī", "Spīrit-ibus"],
                    ["Acc. Spīrit-um", "Spīrit-ūs"],
                    ["Abl. Spīrit-ū (in Spīritū / in sinū)", "Spīrit-ibus"],
                ],
                "note": "Allen & Greenough §89. Distinguish 4th declension from 2nd by the -ūs genitive and -ū ablative singular.",
            }
        ],
        "rules": [
            {
                "title": "Accusative + Participle After Verbs of Seeing",
                "rule": "vidi Spiritum descendentem (“I saw the Spirit descending”): the participle agrees with the accusative object Spiritum.",
            },
            {
                "title": "Fourth Declension in Action (Spiritum / in Spiritu Sancto)",
                "rule": "Notice the 4th-declension ablative singular in -u (in Spīritū Sānctō) paired with the 2nd-declension adjective in -o (Sānctō).",
            },
            {
                "title": "Future Perfect (videris) & Infinitive of Purpose (misit me baptizare)",
                "rule": "vīderis (“thou shalt have seen / shalt see”) is future perfect. Vulgate Latin freely uses the infinitive to express purpose after verbs of sending (misit me baptizare, Nunn §118).",
            },
        ],
        "practiceTitle": "John 1:32–34",
        "practice": [
            choose("l15_1", "Exercise 1.1", "Vidi Spiritum descendentem quasi columbam de cælo.", [
                "I saw the Spirit descending like a dove from heaven.",
                "He baptizes in the Holy Spirit.",
                "I saw angels ascending and descending.",
                "The Spirit remained upon him.",
            ], "I saw the Spirit descending like a dove from heaven."),
            choose("l15_2", "Exercise 1.2", "Et mansit super eum.", [
                "And it remained upon him.",
                "And he dwelt among us.",
                "And he came down from heaven.",
                "And he sent me to baptize.",
            ], "And it remained upon him."),
            choose("l15_3", "Exercise 1.3", "Hic est qui baptizat in Spiritu Sancto.", [
                "This is he who baptizes in the Holy Spirit.",
                "I baptize in water.",
                "This is the Son of God.",
                "He who sent me to baptize.",
            ], "This is he who baptizes in the Holy Spirit."),
            choose("l15_4", "Exercise 1.4", "Et ego vidi: et testimonium perhibui quia hic est Filius Dei.", [
                "And I have seen, and borne witness that this is the Son of God.",
                "And I did not know him, but I saw the Spirit.",
                "And John bore witness of him, crying out.",
                "And we saw his glory, as of the only-begotten.",
            ], "And I have seen, and borne witness that this is the Son of God."),
            tiles("l15_5", "Exercise 2.1", "And it remained upon him.", ["et", "mansit", "super", "eum"], [
                [["et"], ["mansit"], ["super", "eum"]],
            ]),
            tiles("l15_6", "Exercise 2.2", "This is the Son of God.", ["hic", "est", "Filius", "Dei"], [
                [["hic"], ["est"], ["Filius", "Dei"]],
            ]),
            tiles("l15_7", "Exercise 2.3", "He who baptizes in the Holy Spirit.", ["qui", "baptizat", "in", "Spiritu", "Sancto"], [
                [["qui"], ["baptizat"], ["in", "Spiritu", "Sancto"]],
            ]),
        ],
    }

    # ── LESSON 16: John 1:35–38 ───────────────────────────────────────────────
    lessons["16"] = {
        "id": "16",
        "title": "secuti sunt Jesum “they followed Jesus”",
        "verses": "John 1:35–38",
        "passages": [
            tok("John 1:35", [
                ("Altera", "the next", " "), ("die", "day", " "), ("iterum", "again", " "),
                ("stabat", "was standing (3rd sg. impf.)", " "), ("Joannes", "John", ", "), ("et", "and", " "),
                ("ex", "of, from", " "), ("discipulis", "disciples (abl. pl.)", " "), ("ejus", "his", " "), ("duo", "two", "."),
            ]),
            tok("John 1:36", [
                ("Et", "and", " "), ("respiciens", "looking upon (pres. part. nom. sg.)", " "), ("Jesum", "Jesus", " "),
                ("ambulantem", "walking (acc. sg. pres. part.)", ", "), ("dicit", "he says (historical pres.)", ": "),
                ("Ecce", "behold", " "), ("agnus", "the Lamb", " "), ("Dei", "of God", "."),
            ]),
            tok("John 1:37", [
                ("Et", "and", " "), ("audierunt", "heard (3rd pl. perf.)", " "), ("eum", "him", " "),
                ("duo", "the two", " "), ("discipuli", "disciples (nom. pl.)", " "), ("loquentem", "speaking (acc. sg. pres. part.)", ", "),
                ("et", "and", " "), ("secuti", "followed (deponent part. nom. pl.)", " "), ("sunt", "they", " "), ("Jesum", "Jesus", "."),
            ]),
            tok("John 1:38", [
                ("Conversus", "having turned (nom. sg.)", " "), ("autem", "but / and", " "), ("Jesus", "Jesus", ", "),
                ("et", "and", " "), ("videns", "seeing (nom. sg. pres. part.)", " "), ("eos", "them (acc. pl.)", " "),
                ("sequentes", "following (acc. pl. pres. part.)", " "), ("se", "himself", ", "), ("dicit", "says", " "),
                ("eis", "to them", ": "), ("Quid", "what?", " "), ("quæritis", "do you seek? (2nd pl. pres.)", "? "),
                ("Qui", "who / they", " "), ("dixerunt", "said", " "), ("ei", "to him", ": "), ("Rabbi", "Rabbi", " ("),
                ("quod", "which", " "), ("dicitur", "is called / said (3rd sg. pres. pass.)", " "), ("interpretatum", "being interpreted", " "),
                ("Magister", "Master, Teacher", "), "), ("ubi", "where", " "), ("habitas", "dost thou dwell? (2nd sg. pres.)", "?"),
            ]),
        ],
        "words": [
            ["iterum", "again, a second time"],
            ["discipulus, -ī (m.)", "disciple, learner"],
            ["duo, duae, duo", "two"],
            ["respiciō, -ere", "to look at, look back upon"],
            ["ambulō, -āre", "to walk"],
            ["audiō, -īre, audīvī", "to hear (audierunt = audīvērunt)"],
            ["loquor, loquī, locūtus sum", "to speak (deponent)"],
            ["sequor, sequī, secūtus sum", "to follow (deponent)"],
            ["convertō, -ere, -vertī, -versus", "to turn around"],
            ["quaerō, -ere", "to seek, ask for (quaeritis = you seek)"],
            ["magister, magistrī (m.)", "teacher, master"],
        ],
        "chartExtra": [
            {
                "value": "participles_pres",
                "label": "Present Active Participles (-ns / -ntem / -ntēs)",
                "columns": ["Form in John 1", "Case & Meaning"],
                "rows": [
                    ["respiciēns / vidēns / dīcēns", "nom. sg. — looking / seeing / saying"],
                    ["ambulantem / loquentem / venientem", "acc. sg. — walking / speaking / coming"],
                    ["sequentēs / ascendentēs", "acc. pl. — following / ascending"],
                ],
                "note": "Present participles decline like 3rd-declension adjectives (stem in -nt-) and translate smoothly as “-ing.”",
            }
        ],
        "rules": [
            {
                "title": "Historical Present (dicit = “he says / said”)",
                "rule": "Like Greek λέγει, Latin vividly uses present-tense dīcit (“he says”) in past narrative to make dialogue feel immediate.",
            },
            {
                "title": "Syncopated Perfect (audierunt = audiverunt)",
                "rule": "4th-conjugation verbs often drop the -v- in the perfect: audīvērunt → audiērunt (“they heard”); audīverant → audierant (1:40).",
            },
            {
                "title": "Deponent Participles & Passive dicitur",
                "rule": "sequor (“follow”) and loquor (“speak”) are deponent: secūtī sunt (“they followed”), loquentem (“speaking”). dīcitur (“is called”) is true passive (-tur).",
            },
        ],
        "practiceTitle": "John 1:35–38",
        "practice": [
            choose("l16_1", "Exercise 1.1", "Altera die iterum stabat Joannes, et ex discipulis ejus duo.", [
                "The next day again John was standing, and two of his disciples.",
                "The next day John saw Jesus coming to him.",
                "And the two disciples followed Jesus.",
                "John was baptizing across the Jordan.",
            ], "The next day again John was standing, and two of his disciples."),
            choose("l16_2", "Exercise 1.2", "Et audierunt eum duo discipuli loquentem, et secuti sunt Jesum.", [
                "And the two disciples heard him speaking, and they followed Jesus.",
                "And Jesus saw them following him.",
                "And they came and saw where he dwelt.",
                "And Andrew found his brother Simon.",
            ], "And the two disciples heard him speaking, and they followed Jesus."),
            choose("l16_3", "Exercise 1.3", "Quid quæritis?", [
                "What do you seek?",
                "Where dost thou dwell?",
                "Who art thou?",
                "What sayest thou?",
            ], "What do you seek?"),
            choose("l16_4", "Exercise 1.4", "Rabbi, ubi habitas?", [
                "Rabbi, where dost thou dwell?",
                "Rabbi, thou art the Son of God.",
                "Master, come and see.",
                "Rabbi, what do you seek?",
            ], "Rabbi, where dost thou dwell?"),
            tiles("l16_5", "Exercise 2.1", "And they followed Jesus.", ["et", "secuti", "sunt", "Jesum"], [
                [["et"], ["secuti", "sunt"], ["Jesum"]],
            ]),
            tiles("l16_6", "Exercise 2.2", "What do you seek?", ["Quid", "quæritis"], [
                [["Quid"], ["quæritis"]],
            ]),
            tiles("l16_7", "Exercise 2.3", "Rabbi, where dost thou dwell?", ["Rabbi", "ubi", "habitas"], [
                [["Rabbi"], ["ubi"], ["habitas"]],
            ]),
        ],
    }

    # ── LESSON 17: John 1:39–41 ───────────────────────────────────────────────
    lessons["17"] = {
        "id": "17",
        "title": "Venite et videte “Come and see”",
        "verses": "John 1:39–41",
        "passages": [
            tok("John 1:39", [
                ("Dicit", "he says", " "), ("eis", "to them", ": "), ("Venite", "come! (pl. imp.)", " "),
                ("et", "and", " "), ("videte", "see! (pl. imp.)", ". "), ("Venerunt", "they came (3rd pl. perf.)", ", "),
                ("et", "and", " "), ("viderunt", "they saw (3rd pl. perf.)", " "), ("ubi", "where", " "),
                ("maneret", "he was staying (3rd sg. impf. subj.)", ", "), ("et", "and", " "), ("apud", "with", " "),
                ("eum", "him", " "), ("manserunt", "they stayed (3rd pl. perf.)", " "), ("die", "day (abl. sg.)", " "),
                ("illo", "that (abl. sg.)", ": "), ("hora", "the hour (nom. sg. fem.)", " "), ("autem", "and/now", " "),
                ("erat", "was", " "), ("quasi", "about", " "), ("decima", "the tenth (nom. sg. fem.)", "."),
            ]),
            tok("John 1:40", [
                ("Erat", "was", " "), ("autem", "now", " "), ("Andreas", "Andrew", ", "), ("frater", "brother (nom. sg.)", " "),
                ("Simonis", "of Simon (gen. sg.)", " "), ("Petri", "Peter (gen. sg.)", ", "), ("unus", "one", " "),
                ("ex", "of", " "), ("duobus", "the two (abl. pl.)", " "), ("qui", "who", " "),
                ("audierant", "had heard (3rd pl. plupf.)", " "), ("a", "from", " "), ("Joanne", "John (abl. sg.)", ", "),
                ("et", "and", " "), ("secuti", "followed", " "), ("fuerant", "had", " "), ("eum", "him", "."),
            ]),
            tok("John 1:41", [
                ("Invenit", "finds / found", " "), ("hic", "this one (he)", " "), ("primum", "first (adv.)", " "),
                ("fratrem", "brother (acc. sg.)", " "), ("suum", "his own (acc. sg.)", " "), ("Simonem", "Simon (acc. sg.)", ", "),
                ("et", "and", " "), ("dicit", "says", " "), ("ei", "to him", ": "), ("Invenimus", "we have found (1st pl. perf.)", " "),
                ("Messiam", "the Messiah (acc. sg.)", " ("), ("quod", "which", " "), ("est", "is", " "),
                ("interpretatum", "being interpreted", " "), ("Christus", "Christ", ")."),
            ]),
        ],
        "words": [
            ["venīte / vidēte", "come! / see! (plural imperatives)"],
            ["hōra, -ae (f.)", "hour"],
            ["decimus, -a, -um", "tenth"],
            ["frāter, frātris (m.)", "brother"],
            ["inveniō, -īre, invēnī", "to find, discover"],
            ["prīmum (adv.)", "first, at first"],
            ["Mēssīas, -ae (m.)", "Messiah"],
        ],
        "chartExtra": [
            {
                "value": "plupf_active",
                "label": "Pluperfect Indicative Active (-eram, -erās, -erat, -erant)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["audier-am — I had heard", "audier-āmus — we had heard"],
                    ["audier-ās — thou hadst heard", "audier-ātis — you had heard"],
                    ["audier-at — he had heard", "audier-ant — they had heard"],
                ],
                "note": "Perfect stem + imperfect of sum (-eram, -erās, -erat, -erāmus, -erātis, -erant) = Pluperfect (“had …ed”)!",
            }
        ],
        "rules": [
            {
                "title": "Indirect Question with Subjunctive (viderunt ubi maneret)",
                "rule": "In Classical and Vulgate Latin, an embedded question (“they saw where he was staying”) takes the subjunctive: ubi manēret (imperfect subjunctive after past vīdērunt, Allen & Greenough §574).",
            },
            {
                "title": "Pluperfect Active (audierant) & Deponent (secuti fuerant)",
                "rule": "audierant (“they had heard”) and secūtī fuerant (“they had followed”) look back to an action completed before an earlier past moment.",
            },
            {
                "title": "Compound Verb invenio (in + venio = “come upon, find”)",
                "rule": "invenīre = in (“upon”) + venīre (“come”) → “to find”: Invēnimus Mēssīam (“We have found the Messiah”).",
            },
        ],
        "practiceTitle": "John 1:39–41",
        "practice": [
            choose("l17_1", "Exercise 1.1", "Dicit eis: Venite et videte.", [
                "He says to them: Come and see.",
                "He says to them: What do you seek?",
                "Philip says to him: Come and see.",
                "They came and saw where he stayed.",
            ], "He says to them: Come and see."),
            choose("l17_2", "Exercise 1.2", "Venerunt, et viderunt ubi maneret, et apud eum manserunt die illo.", [
                "They came and saw where he stayed, and they remained with him that day.",
                "They heard him speaking and followed Jesus.",
                "He dwelt among us, and we saw his glory.",
                "It was about the tenth hour.",
            ], "They came and saw where he stayed, and they remained with him that day."),
            choose("l17_3", "Exercise 1.3", "Hora autem erat quasi decima.", [
                "And it was about the tenth hour.",
                "And it was the next day.",
                "And they stayed with him that day.",
                "And there were two disciples.",
            ], "And it was about the tenth hour."),
            choose("l17_4", "Exercise 1.4", "Invenimus Messiam (quod est interpretatum Christus).", [
                "We have found the Messiah (which is interpreted Christ).",
                "He found his own brother Simon first.",
                "We have found Jesus, son of Joseph.",
                "This is the Son of God.",
            ], "We have found the Messiah (which is interpreted Christ)."),
            tiles("l17_5", "Exercise 2.1", "Come and see (to several people).", ["Venite", "et", "videte"], [
                [["Venite"], ["et"], ["videte"]],
            ]),
            tiles("l17_6", "Exercise 2.2", "We have found the Messiah.", ["Invenimus", "Messiam"], [
                [["Invenimus"], ["Messiam"]],
            ]),
            tiles("l17_7", "Exercise 2.3", "And they stayed with him that day.", ["et", "apud", "eum", "manserunt", "die", "illo"], [
                [["et"], ["apud", "eum"], ["manserunt"], ["die", "illo"]],
            ]),
        ],
    }

    # ── LESSON 18: John 1:42–45 ───────────────────────────────────────────────
    lessons["18"] = {
        "id": "18",
        "title": "tu vocaberis Cephas “you shall be called Cephas”",
        "verses": "John 1:42–45",
        "passages": [
            tok("John 1:42", [
                ("Et", "and", " "), ("adduxit", "he brought (3rd sg. perf.)", " "), ("eum", "him", " "),
                ("ad", "to", " "), ("Jesum", "Jesus", ". "), ("Intuitus", "having looked upon (deponent part.)", " "),
                ("autem", "and", " "), ("eum", "him", " "), ("Jesus", "Jesus", ", "), ("dixit", "said", ": "),
                ("Tu", "thou", " "), ("es", "art", " "), ("Simon", "Simon", ", "), ("filius", "son", " "),
                ("Jona", "of Jonah", "; "), ("tu", "thou", " "), ("vocaberis", "shalt be called (2nd sg. fut. pass.)", " "),
                ("Cephas", "Cephas", ", "), ("quod", "which", " "), ("interpretatur", "is interpreted (3rd sg. pres. pass.)", " "),
                ("Petrus", "Peter", "."),
            ]),
            tok("John 1:43", [
                ("In", "on", " "), ("crastinum", "the morrow / next day", " "), ("voluit", "he willed / wanted (3rd sg. perf. of volō)", " "),
                ("exire", "to go forth (pres. inf.)", " "), ("in", "into", " "), ("Galilæam", "Galilee (acc. sg.)", ", "),
                ("et", "and", " "), ("invenit", "found", " "), ("Philippum", "Philip (acc. sg.)", ". "),
                ("Et", "and", " "), ("dicit", "says", " "), ("ei", "to him", " "), ("Jesus", "Jesus", ": "),
                ("Sequere", "follow! (sg. deponent imp.)", " "), ("me", "me", "."),
            ]),
            tok("John 1:44", [
                ("Erat", "was", " "), ("autem", "now", " "), ("Philippus", "Philip", " "), ("a", "from", " "),
                ("Bethsaida", "Bethsaida", ", "), ("civitate", "the city (abl. sg. in apposition)", " "),
                ("Andreæ", "of Andrew (gen. sg.)", " "), ("et", "and", " "), ("Petri", "of Peter (gen. sg.)", "."),
            ]),
            tok("John 1:45", [
                ("Invenit", "found", " "), ("Philippus", "Philip", " "), ("Nathanaël", "Nathanael", ", "),
                ("et", "and", " "), ("dicit", "says", " "), ("ei", "to him", ": "), ("Quem", "him whom (acc. sg.)", " "),
                ("scripsit", "wrote of (3rd sg. perf.)", " "), ("Moyses", "Moses", " "), ("in", "in", " "),
                ("lege", "the law (abl. sg.)", ", "), ("et", "and", " "), ("prophetæ", "the prophets (nom. pl.)", ", "),
                ("invenimus", "we have found", " "), ("Jesum", "Jesus", " "), ("filium", "son (acc. sg.)", " "),
                ("Joseph", "of Joseph", " "), ("a", "from", " "), ("Nazareth", "Nazareth", "."),
            ]),
        ],
        "words": [
            ["addūcō, -ere, addūxī", "to lead to, bring to"],
            ["intueor, -ērī, intuitus sum", "to look upon, gaze at (deponent)"],
            ["vocō, -āre, -āvī", "to call, name (vocāberis = you shall be called)"],
            ["crāstinus, -a, -um", "of tomorrow (in crastinum = the next day)"],
            ["volō, velle, voluī", "to wish, want, will"],
            ["exeō, exīre, exiī", "to go out, go forth"],
            ["sequere! (imp. of sequor)", "follow! (deponent imperative)"],
            ["cīvitās, -tātis (f.)", "city, state"],
            ["scrībō, -ere, scrīpsī", "to write"],
        ],
        "chartExtra": [
            {
                "value": "future_1_2",
                "label": "Future Tense in -b- (1st & 2nd Conjugations)",
                "columns": ["Active (videō / vocō)", "Passive (vocor)"],
                "rows": [
                    ["vidē-bō — I shall see", "vocā-bor — I shall be called"],
                    ["vidē-bis — thou shalt see", "vocā-beris — thou shalt be called"],
                    ["vidē-bit — he shall see", "vocā-bitur — he shall be called"],
                    ["vidē-bimus — we shall see", "vocā-bimur — we shall be called"],
                    ["vidē-bitis — you shall see", "vocā-biminī — you shall be called"],
                    ["vidē-bunt — they shall see", "vocā-buntur — they shall be called"],
                ],
                "note": "Allen & Greenough §181. -bō/-bis/-bit marks Future Active; -bor/-beris/-bitur marks Future Passive!",
            }
        ],
        "rules": [
            {
                "title": "Future Passive (tu vocaberis Cephas)",
                "rule": "In 1st & 2nd conjugations, -b- + passive endings (-bor, -beris, -bitur) forms the future passive: vocāberis = “you shall be called.”",
            },
            {
                "title": "Deponent Singular Imperative (-re: Sequere me)",
                "rule": "Deponent singular imperatives look just like active infinitives: sequere (“follow!”) from sequor. Don’t confuse sequere! with an infinitive!",
            },
            {
                "title": "Complementary Infinitive with volo (voluit exire)",
                "rule": "volō (“wish, want”) takes a present infinitive: voluit exīre in Galilaeam (“he wanted to go forth into Galilee”).",
            },
        ],
        "practiceTitle": "John 1:42–45",
        "practice": [
            choose("l18_1", "Exercise 1.1", "Tu es Simon, filius Jona; tu vocaberis Cephas.", [
                "Thou art Simon, son of Jonah; thou shalt be called Cephas.",
                "Thou art the Son of God, thou art the King of Israel.",
                "We have found the Messiah, which is interpreted Christ.",
                "He brought him to Jesus.",
            ], "Thou art Simon, son of Jonah; thou shalt be called Cephas."),
            choose("l18_2", "Exercise 1.2", "Et dicit ei Jesus: Sequere me.", [
                "And Jesus says to him: Follow me.",
                "And Jesus says to them: Come and see.",
                "And Philip says to him: Come and see.",
                "And the two disciples followed Jesus.",
            ], "And Jesus says to him: Follow me."),
            choose("l18_3", "Exercise 1.3", "In crastinum voluit exire in Galilæam, et invenit Philippum.", [
                "The next day he wanted to go forth into Galilee, and he found Philip.",
                "Philip was from Bethsaida, the city of Andrew and Peter.",
                "Philip found Nathanael and said to him.",
                "The next day John saw Jesus coming to him.",
            ], "The next day he wanted to go forth into Galilee, and he found Philip."),
            choose("l18_4", "Exercise 1.4", "Quem scripsit Moyses in lege, et prophetæ, invenimus Jesum.", [
                "We have found Jesus, of whom Moses wrote in the law, and the prophets.",
                "The law was given through Moses.",
                "As Isaiah the prophet said.",
                "Can anything good come from Nazareth?",
            ], "We have found Jesus, of whom Moses wrote in the law, and the prophets."),
            tiles("l18_5", "Exercise 2.1", "Thou shalt be called Cephas.", ["tu", "vocaberis", "Cephas"], [
                [["tu"], ["vocaberis"], ["Cephas"]],
            ]),
            tiles("l18_6", "Exercise 2.2", "Follow me.", ["Sequere", "me"], [
                [["Sequere"], ["me"]],
            ]),
            tiles("l18_7", "Exercise 2.3", "He wanted to go forth into Galilee.", ["voluit", "exire", "in", "Galilæam"], [
                [["voluit"], ["exire"], ["in", "Galilæam"]],
            ]),
        ],
    }

    # ── LESSON 19: John 1:46–51 ───────────────────────────────────────────────
    lessons["19"] = {
        "id": "19",
        "title": "Veni et vide “Come and see”",
        "verses": "John 1:46–51",
        "passages": [
            tok("John 1:46", [
                ("Et", "and", " "), ("dixit", "said", " "), ("ei", "to him", " "), ("Nathanaël", "Nathanael", ": "),
                ("A", "from", " "), ("Nazareth", "Nazareth", " "), ("potest", "can / is able (3rd sg. pres. of possum)", " "),
                ("aliquid", "anything (nom. sg. neut.)", " "), ("boni", "of good (partitive gen.)", " "), ("esse", "to be (pres. inf.)", "? "),
                ("Dicit", "says", " "), ("ei", "to him", " "), ("Philippus", "Philip", ": "),
                ("Veni", "come! (sg. imp.)", " "), ("et", "and", " "), ("vide", "see! (sg. imp.)", "."),
            ]),
            tok("John 1:47", [
                ("Vidit", "saw", " "), ("Jesus", "Jesus", " "), ("Nathanaël", "Nathanael", " "),
                ("venientem", "coming", " "), ("ad", "to", " "), ("se", "himself", ", "), ("et", "and", " "),
                ("dicit", "says", " "), ("de", "of", " "), ("eo", "him", ": "), ("Ecce", "behold", " "),
                ("vere", "truly, indeed (adv.)", " "), ("Israëlita", "an Israelite", ", "), ("in", "in", " "),
                ("quo", "whom (abl. sg.)", " "), ("dolus", "guile, deceit (nom. sg.)", " "), ("non", "not", " "), ("est", "is", "."),
            ]),
            tok("John 1:48", [
                ("Dicit", "says", " "), ("ei", "to him", " "), ("Nathanaël", "Nathanael", ": "),
                ("Unde", "whence? from where?", " "), ("me", "me", " "), ("nosti", "dost thou know? (syncopated nōvistī)", "? "),
                ("Respondit", "answered", " "), ("Jesus", "Jesus", ", "), ("et", "and", " "), ("dixit", "said", " "),
                ("ei", "to him", ": "), ("Priusquam", "before", " "), ("te", "thee (acc. sg.)", " "),
                ("Philippus", "Philip", " "), ("vocavit", "called", ", "), ("cum", "when (+ subj.)", " "),
                ("esses", "thou wast (2nd sg. impf. subj. of sum)", " "), ("sub", "under (+ abl.)", " "),
                ("ficu", "the fig tree (abl. sg.)", ", "), ("vidi", "I saw", " "), ("te", "thee", "."),
            ]),
            tok("John 1:49", [
                ("Respondit", "answered", " "), ("ei", "him", " "), ("Nathanaël", "Nathanael", ", "),
                ("et", "and", " "), ("ait", "said", ": "), ("Rabbi", "Rabbi", ", "), ("tu", "thou", " "),
                ("es", "art", " "), ("Filius", "the Son", " "), ("Dei", "of God", ", "), ("tu", "thou", " "),
                ("es", "art", " "), ("rex", "the King (nom. sg.)", " "), ("Israël", "of Israel", "."),
            ]),
            tok("John 1:50–51", [
                ("Respondit", "answered", " "), ("Jesus", "Jesus", ", "), ("et", "and", " "), ("dixit", "said", " "),
                ("ei", "to him", ": "), ("Quia", "because", " "), ("dixi", "I said", " "), ("tibi", "to thee (dat.)", ": "),
                ("Vidi", "I saw", " "), ("te", "thee", " "), ("sub", "under", " "), ("ficu", "the fig tree", ", "),
                ("credis", "thou believest (2nd sg. pres.)", "; "), ("majus", "greater [things] (comp. neut.)", " "),
                ("his", "than these (abl. of comparison)", " "), ("videbis", "thou shalt see (2nd sg. fut.)", ". "),
                ("Amen", "truly, amen", ", "), ("amen", "amen", " "), ("dico", "I say", " "), ("vobis", "to you (dat. pl.)", ", "),
                ("videbitis", "you shall see (2nd pl. fut.)", " "), ("cælum", "heaven (acc. sg.)", " "),
                ("apertum", "opened (acc. sg.)", ", "), ("et", "and", " "), ("angelos", "the angels (acc. pl.)", " "),
                ("Dei", "of God", " "), ("ascendentes", "ascending (acc. pl. pres. part.)", ", "), ("et", "and", " "),
                ("descendentes", "descending (acc. pl. pres. part.)", " "), ("supra", "upon (+ acc.)", " "),
                ("Filium", "the Son (acc. sg.)", " "), ("hominis", "of man (gen. sg.)", "."),
            ]),
        ],
        "words": [
            ["possum, posse, potuī", "to be able, can (potest = can)"],
            ["aliquid bonī", "anything good (partitive genitive)"],
            ["venī / vidē", "come! / see! (singular imperatives)"],
            ["vērē (adv.)", "truly, indeed"],
            ["dolus, -ī (m.)", "guile, deceit, trickery"],
            ["unde", "from where? how?"],
            ["nōstī (= nōvistī)", "you know (syncopated perf. of nōscō)"],
            ["priusquam", "before"],
            ["sub (+ abl.)", "under, beneath"],
            ["fīcus, -ūs / -ī (f.)", "fig tree"],
            ["rēx, rēgis (m.)", "king"],
            ["mājus (comp. of magnus)", "greater"],
            ["aperiō, -īre, aperuī, apertus", "to open (apertum = opened)"],
            ["angelus, -ī (m.)", "angel, messenger"],
            ["ascendō, -ere", "to go up, ascend"],
        ],
        "chartExtra": [
            {
                "value": "imperatives_sg_pl",
                "label": "Singular vs. Plural Imperatives in John 1",
                "columns": ["Singular (to one person)", "Plural (to several)"],
                "rows": [
                    ["venī! — come! (1:46)", "venīte! — come! (1:39)"],
                    ["vidē! — see! (1:46)", "vidēte! — see! (1:39)"],
                    ["dīrige! — make straight!", "dīrigite! — make straight! (1:23)"],
                    ["sequere! — follow! (1:43, dep.)", "sequiminī! — follow! (dep.)"],
                ],
                "note": "Drop -re from the infinitive for the singular imperative (vidēre → vidē!), and add -te for the plural (vidēte!).",
            }
        ],
        "rules": [
            {
                "title": "Singular vs. Plural Imperative (Veni et vide vs. Venite et videte)",
                "rule": "In 1:39 Jesus tells two disciples Venīte et vidēte (plural -te); in 1:46 Philip tells Nathanael alone Venī et vidē (singular).",
            },
            {
                "title": "Partitive Genitive (aliquid boni) & Ablative of Comparison (majus his)",
                "rule": "aliquid bonī literally means “something of good” (“anything good”). mājus hīs uses the ablative of comparison without quam (“greater than these things”, just like prior mē in 1:15).",
            },
            {
                "title": "cum + Imperfect Subjunctive (cum esses sub ficu)",
                "rule": "In past narrative, cum (“when”) describing circumstances takes the imperfect subjunctive: cum essēs sub fīcū = “when thou wast under the fig tree” (Allen & Greenough §546).",
            },
        ],
        "practiceTitle": "John 1:46–51",
        "practice": [
            choose("l19_1", "Exercise 1.1", "A Nazareth potest aliquid boni esse? Dicit ei Philippus: Veni et vide.", [
                "Can anything good come from Nazareth? Philip says to him: Come and see.",
                "Who art thou? Come and see where he dwells.",
                "Behold a true Israelite, in whom there is no guile.",
                "How dost thou know me?",
            ], "Can anything good come from Nazareth? Philip says to him: Come and see."),
            choose("l19_2", "Exercise 1.2", "Ecce vere Israëlita, in quo dolus non est.", [
                "Behold a true Israelite, in whom there is no guile.",
                "Behold the Lamb of God, who takes away the sin of the world.",
                "Thou art the Son of God, thou art the King of Israel.",
                "When thou wast under the fig tree, I saw thee.",
            ], "Behold a true Israelite, in whom there is no guile."),
            choose("l19_3", "Exercise 1.3", "Cum esses sub ficu, vidi te.", [
                "When thou wast under the fig tree, I saw thee.",
                "Before Philip called thee, thou didst believe.",
                "Greater things than these thou shalt see.",
                "How dost thou know me?",
            ], "When thou wast under the fig tree, I saw thee."),
            choose("l19_4", "Exercise 1.4", "Rabbi, tu es Filius Dei, tu es rex Israël.", [
                "Rabbi, thou art the Son of God, thou art the King of Israel.",
                "Thou art Simon, son of Jonah; thou shalt be called Cephas.",
                "I have seen and borne witness that this is the Son of God.",
                "Amen, amen I say to you, you shall see heaven opened.",
            ], "Rabbi, thou art the Son of God, thou art the King of Israel."),
            choose("l19_5", "Exercise 1.5", "Videbitis cælum apertum, et angelos Dei ascendentes et descendentes.", [
                "You shall see heaven opened, and the angels of God ascending and descending.",
                "I saw the Spirit descending like a dove from heaven.",
                "Greater things than these thou shalt see.",
                "We saw his glory, full of grace and truth.",
            ], "You shall see heaven opened, and the angels of God ascending and descending."),
            tiles("l19_6", "Exercise 2.1", "Come and see (to one person).", ["Veni", "et", "vide"], [
                [["Veni"], ["et"], ["vide"]],
            ]),
            tiles("l19_7", "Exercise 2.2", "Thou art the Son of God, thou art the King of Israel.", ["tu", "es", "Filius", "Dei", "tu", "es", "rex", "Israël"], [
                [["tu"], ["es"], ["Filius", "Dei"]],
                [["tu"], ["es"], ["rex", "Israël"]],
            ]),
            tiles("l19_8", "Exercise 2.3", "Greater things than these thou shalt see.", ["majus", "his", "videbis"], [
                [["majus", "his"], ["videbis"]],
            ]),
        ],
    }

    # ── LESSON 20: Review of John 1 (Lessons I–XIX) ───────────────────────────
    all_words = []
    seen = set()
    for n in range(1, 20):
        for pair in lessons[str(n)]["words"]:
            if pair[0] not in seen:
                seen.add(pair[0])
                all_words.append(pair)

    lessons["20"] = {
        "id": "20",
        "title": "Review of John 1 (Lessons I–XIX)",
        "verses": "John 1:1–51",
        "passages": [
            tok("John 1:29", [(t["word"], t["gloss"], t["after"]) for t in lessons["14"]["passages"][0]["tokens"]]),
            tok("John 1:49", [(t["word"], t["gloss"], t["after"]) for t in lessons["19"]["passages"][3]["tokens"]]),
            tok("John 1:51", [(t["word"], t["gloss"], t["after"]) for t in lessons["19"]["passages"][4]["tokens"]]),
        ],
        "words": all_words,
        "chartExtra": [
            {
                "value": "ch1_tenses_summary",
                "label": "Chapter 1 Tense & Mood Map (All 6 Core Forms)",
                "columns": ["Tense / Mood", "Signature Marker", "Example from John 1"],
                "rows": [
                    ["Present Active", "-ō, -s, -t, -mus, -tis, -nt", "lucet (1:5), baptizo (1:26), credunt (1:12)"],
                    ["Imperfect Active", "-ba- (or erat)", "erat (1:1), nesciebam (1:31), stabat (1:35)"],
                    ["Future Active / Pass.", "-bō/-bis/-bitis · -beris", "videbis (1:50), videbitis (1:51), vocaberis (1:42)"],
                    ["Perfect Active", "-ī, -istī, -it, -imus, -ērunt", "vidi (1:32), vidimus (1:14), miserunt (1:19)"],
                    ["Pluperfect", "-eram/-erant · fuerant", "audierant (1:40), missi fuerant (1:24)"],
                    ["Subjunctive (ut / cum)", "inf. + -m/-s/-t/-nt", "perhiberet (1:7), maneret (1:39), esses (1:48)"],
                ],
                "note": "You have now read the entire first chapter of the Gospel of John in St. Jerome’s Vulgate!",
            }
        ],
        "rules": [
            {
                "title": "1. All Five Declensions Met in John 1",
                "rule": "1st (vīta, aqua, grātia, prophēta), 2nd (Deus, Verbum, mundus, agnus), 3rd (lūx, homō, nōmen, rēx, lēx, cīvitās), 4th (Spīritus, sinus), 5th (diēs).",
            },
            {
                "title": "2. Active, Passive & Deponent Verbs",
                "rule": "Active (-t/-nt), Passive (-tur/-ntur, factum est, data est, vocāberis), and Deponent (passive form, active meaning: cōnfessus est, nātī sunt, secūtī sunt, sequere!).",
            },
            {
                "title": "3. Key Clauses & Vulgate Idioms",
                "rule": "Purpose (ut + subj.), Indirect Question (ubi manēret), Circumstantial cum (cum essēs), Accusative + Participle (vidi Spiritum descendentem), and Vulgate quia (“that”) & crēdere in.",
            },
        ],
        "practiceTitle": "Review of John Chapter 1",
        "practice": [
            choose("l20_1", "Review 1.1", "Et confessus est, et non negavit: Quia non sum ego Christus.", [
                "And he confessed, and did not deny: I am not the Christ.",
                "And he said: I am the voice of one crying in the wilderness.",
                "And he answered: Art thou the prophet?",
                "And he bore witness that this is the Son of God.",
            ], "And he confessed, and did not deny: I am not the Christ."),
            choose("l20_2", "Review 1.2", "Ego vox clamantis in deserto: Dirigite viam Domini.", [
                "I am the voice of one crying in the wilderness: Make straight the way of the Lord.",
                "I baptize in water across the Jordan.",
                "Behold the Lamb of God, who takes away the sin of the world.",
                "He who comes after me is preferred before me.",
            ], "I am the voice of one crying in the wilderness: Make straight the way of the Lord."),
            choose("l20_3", "Review 1.3", "Ecce agnus Dei, ecce qui tollit peccatum mundi.", [
                "Behold the Lamb of God, behold him who takes away the sin of the world.",
                "Behold a true Israelite, in whom there is no guile.",
                "This is he who baptizes in the Holy Spirit.",
                "We have found the Messiah.",
            ], "Behold the Lamb of God, behold him who takes away the sin of the world."),
            choose("l20_4", "Review 1.4", "Vidi Spiritum descendentem quasi columbam de cælo, et mansit super eum.", [
                "I saw the Spirit descending like a dove from heaven, and it remained upon him.",
                "You shall see heaven opened and the angels of God descending.",
                "And the Word was made flesh and dwelt among us.",
                "And they remained with him that day.",
            ], "I saw the Spirit descending like a dove from heaven, and it remained upon him."),
            choose("l20_5", "Review 1.5", "Venerunt, et viderunt ubi maneret, et apud eum manserunt die illo.", [
                "They came and saw where he stayed, and they remained with him that day.",
                "They heard him speaking and followed Jesus.",
                "He wanted to go forth into Galilee, and found Philip.",
                "When thou wast under the fig tree, I saw thee.",
            ], "They came and saw where he stayed, and they remained with him that day."),
            choose("l20_6", "Review 1.6", "Rabbi, tu es Filius Dei, tu es rex Israël.", [
                "Rabbi, thou art the Son of God, thou art the King of Israel.",
                "Thou art Simon, son of Jonah; thou shalt be called Cephas.",
                "Master, where dost thou dwell?",
                "Can anything good come from Nazareth?",
            ], "Rabbi, thou art the Son of God, thou art the King of Israel."),
            tiles("l20_7", "Review 2.1", "Behold the Lamb of God.", ["Ecce", "agnus", "Dei"], [
                [["Ecce"], ["agnus", "Dei"]],
            ]),
            tiles("l20_8", "Review 2.2", "Come and see (to several people).", ["Venite", "et", "videte"], [
                [["Venite"], ["et"], ["videte"]],
            ]),
            tiles("l20_9", "Review 2.3", "Follow me.", ["Sequere", "me"], [
                [["Sequere"], ["me"]],
            ]),
            tiles("l20_10", "Review 2.4", "Greater things than these thou shalt see.", ["majus", "his", "videbis"], [
                [["majus", "his"], ["videbis"]],
            ]),
        ],
    }

    unit_map_extra = [
        {"lesson": "XI", "verses": "John 1:20–22", "about": "Deponent confessus est; Vulgate quia (“that”); ut + pres. subj. (demus)", "status": "Ready"},
        {"lesson": "XII", "verses": "John 1:23–25", "about": "Genitive participle (vox clamantis); plural imperative (Dirigite); missi fuerant", "status": "Ready"},
        {"lesson": "XIII", "verses": "John 1:26–28", "about": "1st conjugation baptizo; partitive vestrum; dignus ut solvam; haec facta sunt", "status": "Ready"},
        {"lesson": "XIV", "verses": "John 1:29–31", "about": "Ablative of time (Altera die); imperfect -ba- (nesciebam); passive ut manifestetur", "status": "Ready"},
        {"lesson": "XV", "verses": "John 1:32–34", "about": "4th declension (Spiritus, -us); acc. + participle (descendentem); future perf. videris", "status": "Ready"},
        {"lesson": "XVI", "verses": "John 1:35–38", "about": "Historical present (dicit); syncopated audierunt; deponent secuti sunt; Quid quaeritis?", "status": "Ready"},
        {"lesson": "XVII", "verses": "John 1:39–41", "about": "Plural imperatives (Venite et videte); indirect question (ubi maneret); pluperfect audierant", "status": "Ready"},
        {"lesson": "XVIII", "verses": "John 1:42–45", "about": "Future passive (vocaberis); deponent imperative (Sequere me); voluit exire", "status": "Ready"},
        {"lesson": "XIX", "verses": "John 1:46–51", "about": "Singular Veni et vide; aliquid boni; cum + subj. (cum esses); future videbis / videbitis", "status": "Ready"},
        {"lesson": "XX", "verses": "John 1:1–51", "about": "Complete Review of John Chapter 1 (all 5 declensions, 6 tenses & moods)", "status": "Ready"},
    ]

    data["johnLessons"] = [str(i) for i in range(1, 21)]
    data["unitMap"] = data["unitMap"][:10] + unit_map_extra
    data["title"] = "Reading John · Latin (Beta)"
    data["summary"] = "Lessons I–XX: Complete Gospel of John Chapter 1 (John 1:1–51) in the Clementine Vulgate, grounded in Allen & Greenough (1903) and H. P. V. Nunn (1922)."
    data["sources"]["text"] = "Lessons I–XX (John 1:1–51, Beta). Latin text: Sixto-Clementine Vulgate (1592, public domain) with Douay-Rheims (1899). Grammar grounded in Allen & Greenough’s New Latin Grammar (1903, public domain) and H. P. V. Nunn’s Introduction to Ecclesiastical Latin (1922, public domain). Vocabulary verified against Lewis & Short and Whitaker’s Words."

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    total_ex = sum(len(lessons[str(i)]["practice"]) for i in range(1, 21))
    print(f"Extended {PATH}: 20 lessons (John 1:1-51), {total_ex} total exercises, {len(all_words)} unique vocab words.")


if __name__ == "__main__":
    main()
