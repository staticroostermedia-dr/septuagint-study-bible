#!/usr/bin/env python3
"""
Extend workbook/data/latin_unit1.json with Batch 2: Lessons 32–40 (John 5:1–9:41 + Review).
Reuses the authentic Clementine Vulgate passage/gloss engine from extend_latin_workbook_21_31.py.
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from extend_latin_workbook_21_31 import (
    WB_PATH,
    load_latin_lex_helpers,
    build_passages,
    make_choose,
)


def make_tiles(eid, ref, english, prompt, tiles, target, yes, no):
    return {
        "id": eid, "kind": "tiles", "ref": ref, "english": english,
        "prompt": prompt, "tiles": list(tiles), "target": list(target), "yes": yes, "no": no,
    }

ROMAN = {
    32: "XXXII", 33: "XXXIII", 34: "XXXIV", 35: "XXXV", 36: "XXXVI",
    37: "XXXVII", 38: "XXXVIII", 39: "XXXIX", 40: "XL",
}


def audit_lessons(data, expected_count):
    errors = []
    if len(data["johnLessons"]) != expected_count:
        errors.append(f"Expected {expected_count} johnLessons, got {len(data['johnLessons'])}")
    if len(data["unitMap"]) != expected_count:
        errors.append(f"Expected {expected_count} unitMap entries, got {len(data['unitMap'])}")
    seen_ids = set()
    total_ex = 0
    for k in data["johnLessons"]:
        les = data["lessons"].get(k)
        if not les:
            errors.append(f"Missing lesson {k}")
            continue
        if not les.get("passages"):
            errors.append(f"Lesson {k} has no passages")
        if not les.get("practice"):
            errors.append(f"Lesson {k} has no practice")
        for ex in les.get("practice", []):
            eid = ex["id"]
            if eid in seen_ids:
                errors.append(f"Duplicate exercise id {eid}")
            seen_ids.add(eid)
            total_ex += 1
            if ex["kind"] == "choose":
                if ex["answer"] not in ex["options"]:
                    errors.append(f"Answer missing in options for {eid}")
            elif ex["kind"] == "tiles":
                if sorted(ex["tiles"]) != sorted(ex["target"]):
                    errors.append(f"Tiles mismatch target in {eid}: {ex['tiles']} vs {ex['target']}")
    return errors, total_ex

LESSONS_SPEC = [
    # ------------------------------------------------------------------
    # LESSON 32: John 5:1–23 — Pluperfect Subjunctive & Cum-Circumstantial
    # ------------------------------------------------------------------
    {
        "id": "32",
        "verses": "John 5:1–23",
        "title": "Surge, tolle grabatum tuum et ambula “arise, take up your bed, and walk”",
        "about": "Pluperfect Subjunctive, Cum-Circumstantial Clauses & Deponent operor",
        "specs": [(5, [2, 6, 8, 9, 14, 17, 19, 21])],
        "words": [
            ["surgo, surgere, surrexi, surrectum", "to rise, arise, get up"],
            ["tollo, tollere, sustuli, sublatum", "to lift up, take up, carry away"],
            ["grabatus, -i (m.)", "pallet, mat, bed"],
            ["ambulo, -are, -avi, -atum", "to walk, go about"],
            ["sanus, -a, -um", "whole, healthy, healed"],
            ["operor, -ari, -atus sum", "to work, labor (1st conj. deponent)"],
            ["suscito, -are, -avi, -atum", "to raise up, awaken"],
        ],
        "chartExtra": [
            {
                "value": "cum-plup",
                "label": "Pluperfect Subjunctive & Cum-Clauses",
                "columns": ["Person", "video (vidisse-)", "cognosco (cognovisse-)", "sum (fuisse-)"],
                "rows": [
                    ["1 sg.", "vidissem", "cognovissem", "fuissem"],
                    ["2 sg.", "vidisses", "cognovisses", "fuisses"],
                    ["3 sg.", "vidisset", "cognovisset", "fuisset"],
                    ["1 pl.", "vidissemus", "cognovissemus", "fuissemus"],
                    ["2 pl.", "vidissetis", "cognovissetis", "fuissetis"],
                    ["3 pl.", "vidissent", "cognovissent", "fuissent"],
                ],
                "note": "Form the pluperfect subjunctive by adding personal endings (-m, -s, -t, -mus, -tis, -nt) directly to the perfect active infinitive (vidisse + -t = vidisset). With cum in past narrative, it expresses 'when he had seen' (John 5:6).",
            }
        ],
        "rules": [
            {
                "title": "Cum-Circumstantial Clauses in Narrative",
                "rule": "In past narration, cum + imperfect or pluperfect subjunctive describes the circumstances of the main action: cum vidisset Jesus jacentem, et cognovisset quia jam multum tempus haberet ('when Jesus had seen him lying there, and had known that he already had much time', John 5:6).",
            },
            {
                "title": "Three Present Imperatives & Deponent operor",
                "rule": "Jesus's command Surge, tolle grabatum tuum et ambula (John 5:8) chains three 2nd-singular active imperatives. In 5:17, Pater meus usque modo operatur, et ego operor uses the 1st-conjugation deponent operor (passive endings, active meaning 'works / work').",
            },
        ],
        "practiceTitle": "Practice: Pluperfect Subjunctive & Deponent operor (John 5:1–23)",
        "practice": [
            make_choose(
                "l32_q1", "John 5:6",
                "Hunc autem cum vidisset Jesus jacentem",
                "What tense and mood is vidisset?",
                ["Pluperfect active subjunctive (3rd sg.)", "Imperfect active subjunctive (3rd sg.)", "Perfect active indicative (3rd sg.)", "Future perfect indicative (3rd sg.)"],
                "Pluperfect active subjunctive (3rd sg.)",
                "Correct! Perfect infinitive vidisse + -t = vidisset ('when he had seen').",
                "Spot the -isse- marker inside vidisset: perfect active infinitive + personal ending = pluperfect subjunctive.",
            ),
            make_choose(
                "l32_q2", "John 5:6",
                "et cognovisset quia jam multum tempus haberet",
                "Why is haberet in the imperfect subjunctive here?",
                ["Secondary sequence subordinate clause (ongoing state at the time Jesus knew)", "Direct command to the sick man", "Future action after the healing", "Passive voice of habeo"],
                "Secondary sequence subordinate clause (ongoing state at the time Jesus knew)",
                "Yes! Under the past verb cognovisset, haberet (imperfect subjunctive) expresses a state continuing at that moment.",
                "In Latin sequence of tenses, imperfect subjunctive haberet denotes contemporaneous ongoing state under a past verb.",
            ),
            make_choose(
                "l32_q3", "John 5:8",
                "Surge, tolle grabatum tuum et ambula.",
                "What form do Surge, tolle, and ambula all share?",
                ["2nd-person singular present active imperative", "3rd-person singular present indicative", "Present active infinitive", "2nd-person plural imperative"],
                "2nd-person singular present active imperative",
                "Right! Strip -re from surgere, tollere, ambulare to get the 2nd-sg. imperatives surge, tolle, ambula.",
                "All three are direct singular commands formed from the bare present stem.",
            ),
            make_choose(
                "l32_q4", "John 5:17",
                "Pater meus usque modo operatur, et ego operor.",
                "How should operatur and operor be translated, given their passive endings?",
                ["Active ('works' / 'I work'), because operor is a deponent verb", "Passive ('is worked' / 'I am worked')", "Future ('will work')", "Past ('worked')"],
                "Active ('works' / 'I work'), because operor is a deponent verb",
                "Exactly! operor, operari, operatus sum is deponent: passive in form, active in meaning.",
                "operor is a 1st-conjugation deponent verb — passive endings, active meaning.",
            ),
            make_choose(
                "l32_q5", "John 5:6",
                "Vis sanus fieri?",
                "What is the irregular form Vis?",
                ["2nd-person singular present indicative of volo ('do you wish/want?')", "Noun meaning 'strength, force'", "3rd-person singular of video", "Imperative of venio"],
                "2nd-person singular present indicative of volo ('do you wish/want?')",
                "Correct! volo, vis, vult ('I wish, you wish, he wishes') + complementary infinitive fieri ('to become whole').",
                "Check the verb paradigm of volo: volo, vis, vult, volumus, vultis, volunt.",
            ),
            make_tiles(
                "l32_q6", "John 5:8",
                "Arise, take up your bed, and walk.",
                "Assemble Jesus's three-part command in John 5:8:",
                ["ambula.", "Surge,", "tuum", "grabatum", "et", "tolle"],
                ["Surge,", "tolle", "grabatum", "tuum", "et", "ambula."],
                "Well done! Surge, tolle grabatum tuum et ambula.",
                "Start with Surge, then tolle grabatum tuum, and end with et ambula.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 33: John 5:24–47 — Future Perfect, Deponent Imperative & Compounds of eo
    # ------------------------------------------------------------------
    {
        "id": "33",
        "verses": "John 5:24–47",
        "title": "transiit a morte in vitam “he has passed from death into life”",
        "about": "Future Perfect Indicative, Deponent Imperatives & Compounds of eo",
        "specs": [(5, [24, 25, 28, 29, 30, 39, 46])],
        "words": [
            ["transeo, -ire, -ii, -itum", "to pass over, cross from ... into"],
            ["mors, mortis (f.)", "death"],
            ["judicium, -ii (n.)", "judgment, trial"],
            ["monumentum, -i (n.)", "tomb, sepulcher, memorial"],
            ["scrutor, -ari, -atus sum", "to search, examine (deponent)"],
            ["perhibeo, -ere, -ui, -itum", "to bear, give (witness)"],
            ["resurrectio, -onis (f.)", "resurrection, rising again"],
        ],
        "chartExtra": [
            {
                "value": "futperf-eo",
                "label": "Future Perfect Indicative & Compounds of eo",
                "columns": ["Form", "audio (audiv-/audi-)", "transeo (transi-)", "Meaning"],
                "rows": [
                    ["Fut. Perf. 1 sg.", "audiero", "transiero", "I shall have heard / crossed"],
                    ["Fut. Perf. 3 sg.", "audierit", "transierit", "he/she will have heard / crossed"],
                    ["Fut. Perf. 3 pl.", "audierint", "transierint", "they will have heard / crossed"],
                    ["Perf. Ind. 3 sg.", "audivit / audiit", "transiit", "he/she has heard / passed"],
                    ["Deponent Impv. pl.", "scrutamini", "—", "search! (2nd pl. deponent)"],
                ],
                "note": "Future perfect = perfect stem + -ero, -eris, -erit, -erimus, -eritis, -erint. In John 5:25, qui audierint, vivent ('those who shall have heard will live') shows Latin's precision in marking prior future action.",
            }
        ],
        "rules": [
            {
                "title": "Future Perfect for Prior Future Action",
                "rule": "English says 'those who hear will live', using present tense; Latin uses the future perfect when the subordinate action finishes before the main future verb: et qui audierint, vivent ('and those who shall have heard will live', John 5:25).",
            },
            {
                "title": "Deponent Plural Imperative (-mini)",
                "rule": "Deponent verbs form their 2nd-person plural imperative identically to the 2nd-person plural present indicative: Scrutamini Scripturas ('Search the Scriptures!', John 5:39).",
            },
        ],
        "practiceTitle": "Practice: Future Perfect & Deponent Imperatives (John 5:24–47)",
        "practice": [
            make_choose(
                "l33_q1", "John 5:25",
                "mortui audient vocem Filii Dei: et qui audierint, vivent.",
                "Why does Latin contrast audient (future) with audierint (future perfect)?",
                ["audierint marks hearing that is completed prior to the future verb vivent", "audierint is past tense ('they heard')", "audierint is passive ('they are heard')", "audient is singular and audierint is plural"],
                "audierint marks hearing that is completed prior to the future verb vivent",
                "Spot on! First they 'shall have heard' (audierint, fut. perf.), then they 'will live' (vivent, fut.).",
                "Look at the -eri- + -nt ending: future perfect indicative for an action completed before a future main verb.",
            ),
            make_choose(
                "l33_q2", "John 5:24",
                "sed transiit a morte in vitam.",
                "What verb and tense is transiit?",
                ["Perfect active indicative (3rd sg.) of transeo ('has passed over')", "Present indicative of transeo", "Imperfect indicative of transeo", "Future indicative of transeo"],
                "Perfect active indicative (3rd sg.) of transeo ('has passed over')",
                "Correct! transeo, transire, transii (perfect stem transi- + -it = transiit).",
                "Notice the double -ii- in transiit: perfect stem transi- + 3rd-sg. ending -it.",
            ),
            make_choose(
                "l33_q3", "John 5:39",
                "Scrutamini Scripturas, quia vos putatis in ipsis vitam æternam habere",
                "What grammatical form is Scrutamini?",
                ["2nd-person plural imperative (or present indicative) of deponent scrutor ('search!')", "1st-person plural passive indicative", "Perfect passive participle", "Infinitive of scrutor"],
                "2nd-person plural imperative (or present indicative) of deponent scrutor ('search!')",
                "Yes! Deponent verbs use -mini for 2nd-plural imperative/indicative ('Search the Scriptures' / 'You search the Scriptures').",
                "The ending -mini is always 2nd-person plural passive/deponent.",
            ),
            make_choose(
                "l33_q4", "John 5:39",
                "quia vos putatis in ipsis vitam æternam habere",
                "What construction is vitam æternam habere after putatis?",
                ["Indirect statement / complementary infinitive ('you think you have eternal life')", "Ablative absolute", "Purpose clause", "Direct command"],
                "Indirect statement / complementary infinitive ('you think you have eternal life')",
                "Right! Verbs of thinking (puto) take an infinitive construction ('you think to have / that you have').",
                "putatis ('you think') + infinitive habere ('to have') expresses reported thought.",
            ),
            make_choose(
                "l33_q5", "John 5:46",
                "Si enim crederetis Moysi, crederetis forsitan et mihi",
                "What type of condition is Si crederetis ... crederetis (imperfect subjunctive in both halves)?",
                ["Present contrary-to-fact condition ('If you were believing Moses, you would believe me')", "Future more vivid condition", "Simple past fact", "Indirect question"],
                "Present contrary-to-fact condition ('If you were believing Moses, you would believe me')",
                "Exactly! Imperfect subjunctive in both protasis and apodosis = present contrary-to-fact condition.",
                "Remember: si + imperfect subjunctive ... imperfect subjunctive = contrary to present fact.",
            ),
            make_tiles(
                "l33_q6", "John 5:24",
                "but he has passed from death into life.",
                "Assemble the concluding clause of John 5:24:",
                ["morte", "transiit", "in", "sed", "vitam.", "a"],
                ["sed", "transiit", "a", "morte", "in", "vitam."],
                "Excellent! sed transiit a morte in vitam.",
                "Order: sed + verb transiit + a morte (abl.) + in vitam (acc.).",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 34: John 6:1–40 — Present Participles & Irregular volo
    # ------------------------------------------------------------------
    {
        "id": "34",
        "verses": "John 6:1–40",
        "title": "Ego sum panis vitæ “I am the bread of life”",
        "about": "Present Active Participles (-ns, -ntis) & Irregular volo, velle",
        "specs": [(6, [9, 11, 14, 20, 32, 35, 37, 40])],
        "words": [
            ["panis, panis (m.)", "bread, loaf"],
            ["piscis, piscis (m.)", "fish"],
            ["discumbo, -ere, -cubui", "to recline at table, sit down to eat"],
            ["volo, velle, volui", "to wish, want, be willing"],
            ["esurio, -ire, -ivi", "to be hungry, hunger"],
            ["sitio, -ire, -ivi", "to be thirsty, thirst"],
            ["ejicio, -ere, ejeci, ejectum", "to cast out, drive out"],
        ],
        "chartExtra": [
            {
                "value": "pres-ptcp",
                "label": "Present Active Participle (-ns, -ntis)",
                "columns": ["Case", "Singular (m./f.)", "Plural (m./f.)", "Vulgate Example"],
                "rows": [
                    ["Nom.", "veniens", "venientes", "qui venit / veniens"],
                    ["Gen.", "venientis", "venientium", "aquæ salientis (4:14)"],
                    ["Dat.", "venienti", "venientibus", "discumbentibus (6:11)"],
                    ["Acc.", "venientem", "venientes", "eum qui venit (6:37)"],
                    ["Abl.", "veniente / -i", "venientibus", "die festo mediante (7:14)"],
                ],
                "note": "Present active participles decline like 3rd-declension i-stem adjectives. Used without a noun, discumbentibus (dat. pl.) means 'to those reclining at table' (John 6:11).",
            }
        ],
        "rules": [
            {
                "title": "Substantive Present Participles",
                "rule": "A Latin present participle (-ns, -ntis) often stands alone as a noun ('the one doing X' / 'those doing X'): distribuit discumbentibus ('he distributed to those reclining', John 6:11).",
            },
            {
                "title": "4th-Conjugation Future (-iam, -ies, -iet)",
                "rule": "Unlike 1st/2nd conjugation (-bo, -bis, -bit), 3rd and 4th conjugation verbs form the future with -a-/-e-: esurio -> non esuriet ('will not hunger'), sitio -> non sitiet ('will not thirst', John 6:35).",
            },
        ],
        "practiceTitle": "Practice: Participles & 4th-Conjugation Futures (John 6:1–40)",
        "practice": [
            make_choose(
                "l34_q1", "John 6:11",
                "et cum gratias egisset, distribuit discumbentibus",
                "What case, number, and function is discumbentibus?",
                ["Dative plural present participle used as a noun ('to those reclining')", "Ablative singular noun", "Nominative plural verb", "Accusative plural adjective"],
                "Dative plural present participle used as a noun ('to those reclining')",
                "Correct! From discumbo: discumbentibus is dative plural ('to those sitting down / reclining') after distribuit.",
                "Look at the -nt- (present participle) + -ibus (dative/ablative plural) after distribuit ('distributed to').",
            ),
            make_choose(
                "l34_q2", "John 6:11",
                "similiter et ex piscibus quantum volebant.",
                "What tense and verb is volebant?",
                ["Imperfect indicative (3rd pl.) of volo ('they wanted / were wishing')", "Future indicative of volo", "Perfect indicative of volo", "Present subjunctive of volo"],
                "Imperfect indicative (3rd pl.) of volo ('they wanted / were wishing')",
                "Yes! volebam, volebas, volebat ... volebant ('as much as they wanted').",
                "The -ba- infix marks the imperfect indicative.",
            ),
            make_choose(
                "l34_q3", "John 6:35",
                "qui venit ad me, non esuriet, et qui credit in me, non sitiet umquam.",
                "What tense are esuriet and sitiet?",
                ["Future active indicative (3rd sg.) of 4th-conjugation verbs", "Present subjunctive (3rd sg.)", "Imperfect indicative (3rd sg.)", "Perfect indicative (3rd sg.)"],
                "Future active indicative (3rd sg.) of 4th-conjugation verbs",
                "Right! 4th-conjugation futures use -iam, -ies, -iet: non esuriet ('will not hunger'), non sitiet ('will not thirst').",
                "In 3rd and 4th conjugations, -e- before the ending (esuri-e-t, siti-e-t) signals the future indicative.",
            ),
            make_choose(
                "l34_q4", "John 6:11",
                "cum gratias egisset",
                "What idiom is gratias agere (here pluperfect subjunctive gratias egisset)?",
                ["To give thanks ('when he had given thanks')", "To ask for grace", "To drive out crowds", "To make bread"],
                "To give thanks ('when he had given thanks')",
                "Spot on! gratias agere (perf. egi, plup. subj. egisset) is the standard Latin idiom for 'to give thanks'.",
                "agere + gratias literally 'to drive/render thanks' = 'to give thanks'.",
            ),
            make_choose(
                "l34_q5", "John 6:37",
                "et eum qui venit ad me, non ejiciam foras",
                "What tense and person is ejiciam?",
                ["1st-person singular future active indicative ('I will not cast out')", "3rd-person singular present indicative", "1st-person singular imperfect indicative", "Present active infinitive"],
                "1st-person singular future active indicative ('I will not cast out')",
                "Correct! ejicio (3rd-io) forms its 1st-sg. future in -am: non ejiciam ('I will not cast out').",
                "3rd-io verbs use -am, -es, -et in the future indicative.",
            ),
            make_tiles(
                "l34_q6", "John 6:35",
                "I am the bread of life.",
                "Assemble Jesus's declaration in John 6:35:",
                ["panis", "Ego", "vitæ.", "sum"],
                ["Ego", "sum", "panis", "vitæ."],
                "Well done! Ego sum panis vitæ.",
                "Subject Ego + verb sum + predicate nominative panis + genitive vitæ.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 35: John 6:41–71 — Gerund (ad + -ndum), nisi + Fut. Perf., Numquid
    # ------------------------------------------------------------------
    {
        "id": "35",
        "verses": "John 6:41–71",
        "title": "verba vitæ æternæ habes “you have the words of eternal life”",
        "about": "Gerund of Purpose (ad + -ndum), nisi + Future Perfect & Numquid Questions",
        "specs": [(6, [44, 51, 53, 55, 64, 68, 69, 70])],
        "words": [
            ["traho, -ere, traxi, tractum", "to draw, drag, pull"],
            ["resuscito, -are, -avi, -atum", "to raise up again"],
            ["manduco, -are, -avi, -atum", "to eat (Late/Vulgate Latin)"],
            ["caro, carnis (f.)", "flesh"],
            ["prosum, prodesse, profui", "to benefit, profit, be useful"],
            ["abeo, -ire, -ii, -itum", "to go away, depart"],
            ["numquid", "(question word expecting 'no') surely not?"],
        ],
        "chartExtra": [
            {
                "value": "gerund-numquid",
                "label": "The Gerund (Verbal Noun) & Question Words",
                "columns": ["Form / Word", "Latin Example", "Meaning / Force"],
                "rows": [
                    ["Acc. Gerund (ad + -ndum)", "ad manducandum (6:53)", "for eating / to eat (purpose)"],
                    ["Gen. Gerund (-ndi)", "tempus loquendi", "a time of/for speaking"],
                    ["Abl. Gerund (-ndo)", "docendo discimus", "by teaching we learn"],
                    ["numquid ...?", "Numquid et vos vultis abire? (6:68)", "Expects 'No': 'You don't also want to leave, do you?'"],
                    ["nonne ...?", "Nonne ego vos duodecim elegi? (6:71)", "Expects 'Yes': 'Did I not choose you twelve?'"],
                ],
                "note": "The gerund is a neuter singular verbal noun (gen. -ndi, dat. -ndo, acc. -ndum, abl. -ndo). With ad, it expresses purpose ('to eat').",
            }
        ],
        "rules": [
            {
                "title": "ad + Accusative Gerund Expresses Purpose",
                "rule": "Latin does not normally use a bare infinitive to express purpose; instead it uses ad + accusative gerund (-ndum): carnem suam dare ad manducandum ('to give his flesh to eat', John 6:53).",
            },
            {
                "title": "Numquid Expects a Negative Answer",
                "rule": "When a Latin question opens with num or numquid, the speaker expects the answer 'No': Numquid et vos vultis abire? ('Surely you do not also wish to go away?', John 6:68).",
            },
        ],
        "practiceTitle": "Practice: Gerunds, nisi + Fut. Perf. & Numquid (John 6:41–71)",
        "practice": [
            make_choose(
                "l35_q1", "John 6:53",
                "Quomodo potest hic nobis carnem suam dare ad manducandum?",
                "What grammatical form is ad manducandum?",
                ["Accusative gerund with ad expressing purpose ('to eat / for eating')", "Perfect passive participle", "3rd-person plural indicative", "Comparative adverb"],
                "Accusative gerund with ad expressing purpose ('to eat / for eating')",
                "Correct! ad + gerund (-ndum) is one of Latin's cleanest ways to express purpose ('to eat').",
                "Look for ad + -ndum: that is the accusative gerund of purpose.",
            ),
            make_choose(
                "l35_q2", "John 6:44",
                "nemo potest venire ad me, nisi Pater, qui misit me, traxerit eum",
                "What tense and verb is traxerit?",
                ["Future perfect indicative (or perf. subj.) of traho ('unless the Father draws/has drawn him')", "Imperfect indicative of traho", "Present indicative of traho", "Future passive of traho"],
                "Future perfect indicative (or perf. subj.) of traho ('unless the Father draws/has drawn him')",
                "Yes! traho, trahere, traxi -> perfect stem trax- + -erit = traxerit.",
                "Identify the perfect stem trax- (from traho, traxi) + -erit.",
            ),
            make_choose(
                "l35_q3", "John 6:68",
                "Numquid et vos vultis abire?",
                "What answer does the question particle Numquid expect?",
                ["No ('Surely you do not also wish to go away?')", "Yes ('Surely you do wish to go away?')", "Either yes or no neutrally", "A command"],
                "No ('Surely you do not also wish to go away?')",
                "Spot on! Num / Numquid signals a question expecting 'No', whereas nonne expects 'Yes'.",
                "Remember: num / numquid = expects 'No'; nonne = expects 'Yes'.",
            ),
            make_choose(
                "l35_q4", "John 6:64",
                "Spiritus est qui vivificat: caro non prodest quidquam",
                "What verb is prodest?",
                ["3rd-person singular present indicative of prosum, prodesse ('profits / benefits')", "Perfect indicative of prodo", "Imperfect of sum", "Imperative of prodeo"],
                "3rd-person singular present indicative of prosum, prodesse ('profits / benefits')",
                "Correct! prosum inserts a -d- before forms of sum that begin with e- (prodest, prodesse).",
                "pro- + est inserts -d- to prevent hiatus -> prodest ('it profits').",
            ),
            make_choose(
                "l35_q5", "John 6:69",
                "Domine, ad quem ibimus? verba vitæ æternæ habes",
                "What tense and verb is ibimus?",
                ["1st-person plural future indicative of eo, ire ('we shall go')", "1st-person plural present indicative of eo", "1st-person plural imperfect indicative", "1st-person plural perfect indicative"],
                "1st-person plural future indicative of eo, ire ('we shall go')",
                "Yes! eo, ire has a -bo/-bis/-bit future: ibo, ibis, ibit, ibimus ('to whom shall we go?').",
                "eo, ire uses -b- in the future (ibo, ibis, ibit, ibimus) and -ba- in the imperfect (ibam).",
            ),
            make_tiles(
                "l35_q6", "John 6:69",
                "Lord, to whom shall we go? You have the words of eternal life.",
                "Assemble Peter's confession in John 6:69:",
                ["vitæ", "Domine,", "ibimus?", "verba", "ad", "habes", "quem", "æternæ"],
                ["Domine,", "ad", "quem", "ibimus?", "verba", "vitæ", "æternæ", "habes"],
                "Wonderful! Domine, ad quem ibimus? verba vitæ æternæ habes.",
                "Start with Domine, ad quem ibimus? then verba vitæ æternæ habes.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 36: John 7:1–36 — Ablative Absolute & Indirect Questions (utrum ... an)
    # ------------------------------------------------------------------
    {
        "id": "36",
        "verses": "John 7:1–36",
        "title": "Mea doctrina non est mea “my teaching is not mine”",
        "about": "Ablative Absolute & Double Indirect Questions (utrum ... an + Subjunctive)",
        "specs": [(7, [14, 15, 16, 17, 18, 24, 33])],
        "words": [
            ["medio, -are, -avi", "to be in the middle, halve"],
            ["doctrina, -æ (f.)", "teaching, doctrine, instruction"],
            ["littera, -æ (f.)", "letter; (pl.) letters, learning, scriptures"],
            ["disco, -ere, didici", "to learn"],
            ["utrum ... an", "whether ... or (in double questions)"],
            ["verax, veracis", "truthful, true"],
            ["judico, -are, -avi, -atum", "to judge"],
        ],
        "chartExtra": [
            {
                "value": "abl-abs-iq",
                "label": "Ablative Absolute & Indirect Questions",
                "columns": ["Construction", "Vulgate Example", "Literal -> Idiomatic"],
                "rows": [
                    ["Abl. Abs. (pres. ptcp.)", "die festo mediante (7:14)", "with the feast-day being in the middle -> in the midst of the feast"],
                    ["Cum-Causal/Concessive", "cum non didicerit (7:15)", "since/although he has not learned"],
                    ["Double Indirect Question", "utrum ex Deo sit, an ... loquar (7:17)", "whether it is from God, or I speak ..."],
                ],
                "note": "An Ablative Absolute consists of a noun/pronoun + participle (or second noun/adj.) in the ablative, grammatically independent of the main clause. Indirect questions ALWAYS take the subjunctive in Classical and Vulgate Latin.",
            }
        ],
        "rules": [
            {
                "title": "The Ablative Absolute",
                "rule": "A noun and participle both in the ablative set the background time, cause, or circumstance of the main clause: Jam autem die festo mediante, ascendit Jesus ('Now when the feast day was already halfway through, Jesus went up', John 7:14).",
            },
            {
                "title": "Double Indirect Questions (utrum ... an + Subjunctive)",
                "rule": "When a question is embedded after a verb of knowing or asking, its verb moves into the subjunctive. Double indirect questions use utrum ('whether') ... an ('or'): cognoscet de doctrina, utrum ex Deo sit, an ego a meipso loquar (John 7:17).",
            },
        ],
        "practiceTitle": "Practice: Ablative Absolute & Indirect Questions (John 7:1–36)",
        "practice": [
            make_choose(
                "l36_q1", "John 7:14",
                "Jam autem die festo mediante, ascendit Jesus in templum",
                "What construction is die festo mediante?",
                ["Ablative absolute ('with the feast-day being at its midpoint')", "Dative of possession", "Accusative of duration of time", "Genitive of description"],
                "Ablative absolute ('with the feast-day being at its midpoint')",
                "Correct! die festo (abl. sg.) + mediante (abl. sg. pres. ptcp.) forms a classic ablative absolute.",
                "Look at the ablative endings on die, festo, and the present participle mediante.",
            ),
            make_choose(
                "l36_q2", "John 7:17",
                "cognoscet de doctrina, utrum ex Deo sit, an ego a meipso loquar.",
                "Why are sit and loquar in the present subjunctive?",
                ["They are the verbs of a double indirect question introduced by utrum ... an", "They are direct commands", "They express past time", "They are passive infinitives"],
                "They are the verbs of a double indirect question introduced by utrum ... an",
                "Yes! Indirect questions in Latin require the subjunctive: utrum ... sit ('whether it is') an ... loquar ('or I speak').",
                "utrum ... an after cognoscet ('he will know') introduces an indirect question, which takes the subjunctive.",
            ),
            make_choose(
                "l36_q3", "John 7:15",
                "Quomodo hic litteras scit, cum non didicerit?",
                "What verb and tense is didicerit?",
                ["Perfect active subjunctive (3rd sg.) of disco ('although he has not learned')", "Present indicative of dico", "Future indicative of do", "Imperfect subjunctive of disco"],
                "Perfect active subjunctive (3rd sg.) of disco ('although he has not learned')",
                "Spot on! disco, discere, didici has a reduplicated perfect stem didic- + -erit (perfect subjunctive with cum).",
                "Watch out: dico -> dixi, but disco ('learn') -> didici (reduplicated perfect).",
            ),
            make_choose(
                "l36_q4", "John 7:17",
                "Si quis voluerit voluntatem ejus facere, cognoscet de doctrina",
                "What tense is voluerit (from volo, velle, volui)?",
                ["Future perfect indicative ('if anyone shall wish / wills')", "Imperfect indicative", "Present subjunctive", "Pluperfect indicative"],
                "Future perfect indicative ('if anyone shall wish / wills')",
                "Right! Perfect stem volu- + -erit = future perfect indicative paired with future cognoscet.",
                "volu- (perfect stem of volo) + -erit = future perfect indicative.",
            ),
            make_choose(
                "l36_q5", "John 7:24",
                "Nolite judicare secundum faciem, sed justum judicium judicate.",
                "How does the second half contrast grammatically with Nolite judicare?",
                ["Negative command (Nolite + inf.) contrasted with positive 2nd-pl. imperative (judicate)", "Both are infinitives", "Both are passive", "Both are subjunctives"],
                "Negative command (Nolite + inf.) contrasted with positive 2nd-pl. imperative (judicate)",
                "Exactly! Nolite judicare ('do not judge') vs. judicate ('judge!', 2nd-pl. present active imperative).",
                "Compare nolite + infinitive (prohibition) with judicate (-te = 2nd pl. imperative).",
            ),
            make_tiles(
                "l36_q6", "John 7:16",
                "My teaching is not mine.",
                "Assemble Jesus's opening words in John 7:16:",
                ["non", "Mea", "mea.", "doctrina", "est"],
                ["Mea", "doctrina", "non", "est", "mea."],
                "Great! Mea doctrina non est mea.",
                "Subject Mea doctrina + negation non + verb est + predicate mea.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 37: John 7:37–8:11 — Jussive Subjunctive & Cum + Imperfect Subjunctive
    # ------------------------------------------------------------------
    {
        "id": "37",
        "verses": "John 7:37–8:11",
        "title": "Si quis sitit, veniat ad me et bibat “if anyone thirsts, let him come and drink”",
        "about": "Jussive Subjunctive (3rd-Person Commands) & Cum + Imperfect Subjunctive",
        "specs": [(7, [37, 38, 39, 46]), (8, [7, 10, 11])],
        "words": [
            ["clamo, -are, -avi, -atum", "to cry out, shout"],
            ["bibo, -ere, bibi", "to drink"],
            ["flumen, fluminis (n.)", "river, stream"],
            ["fluo, -ere, fluxi", "to flow"],
            ["persevero, -are, -avi, -atum", "to persist, continue steadfastly"],
            ["lapis, lapidis (m.)", "stone"],
            ["condemno, -are, -avi, -atum", "to condemn"],
        ],
        "chartExtra": [
            {
                "value": "jussive-subj",
                "label": "The Jussive Subjunctive (3rd-Person Commands)",
                "columns": ["Conj.", "Indicative (3 sg.)", "Jussive Subj. (3 sg.)", "Meaning"],
                "rows": [
                    ["1st (clamo)", "clamat", "clamet", "let him cry out"],
                    ["2nd (habeo)", "habet", "habeat", "let him have"],
                    ["3rd (bibo / mitto)", "bibit / mittit", "bibat / mittat", "let him drink / throw"],
                    ["4th (venio)", "venit", "veniat", "let him come"],
                ],
                "note": "Latin has no everyday 3rd-person imperative; instead it uses the 3rd-person present subjunctive (Jussive Subjunctive): veniat ad me et bibat ('let him come to me and drink', 7:37); primus in illam lapidem mittat ('let him first cast a stone at her', 8:7).",
            }
        ],
        "rules": [
            {
                "title": "Jussive Subjunctive ('Let him ...')",
                "rule": "An independent present subjunctive in the 3rd person expresses a command or exhortation: Si quis sitit, veniat ad me et bibat ('If anyone thirsts, let him come to me and drink', John 7:37) and primus in illam lapidem mittat ('let him be the first to cast a stone at her', John 8:7).",
            },
            {
                "title": "Cum + Imperfect Subjunctive for Ongoing Past Action",
                "rule": "While cum + pluperfect subjunctive marks an action already completed, cum + imperfect subjunctive marks an action still in progress: Cum ergo perseverarent interrogantes eum ('So when they kept on questioning him', John 8:7).",
            },
        ],
        "practiceTitle": "Practice: Jussive Subjunctive & Cum-Clauses (John 7:37–8:11)",
        "practice": [
            make_choose(
                "l37_q1", "John 7:37",
                "Si quis sitit, veniat ad me et bibat.",
                "What mood and use are veniat and bibat?",
                ["Present jussive subjunctive ('let him come ... and let him drink')", "Future active indicative", "Imperfect indicative", "Perfect active indicative"],
                "Present jussive subjunctive ('let him come ... and let him drink')",
                "Correct! Both are 3rd-sg. present subjunctives used independently as commands (jussive subjunctive).",
                "venio -> veniat, bibo -> bibat: -a- signals present subjunctive in 3rd/4th conjugations ('let him ...').",
            ),
            make_choose(
                "l37_q2", "John 8:7",
                "Qui sine peccato est vestrum, primus in illam lapidem mittat.",
                "How should mittat be translated here?",
                ["'Let him cast' (jussive subjunctive)", "'He casts' (present indicative)", "'He will cast' (future indicative)", "'He cast' (perfect indicative)"],
                "'Let him cast' (jussive subjunctive)",
                "Yes! mitto (3rd conj.) has present indicative mittit, future mittet, and present subjunctive mittat ('let him cast').",
                "Contrast the vowel in 3rd-conjugation mitto: mittit (pres.), mittet (fut.), mittat (pres. subj. = 'let him cast').",
            ),
            make_choose(
                "l37_q3", "John 8:7",
                "Cum ergo perseverarent interrogantes eum, erexit se",
                "What tense and mood is perseverarent, and what nuance does it carry?",
                ["Imperfect subjunctive ('while/when they kept persisting')", "Pluperfect subjunctive ('after they had persisted')", "Present indicative", "Future indicative"],
                "Imperfect subjunctive ('while/when they kept persisting')",
                "Spot on! Present infinitive perseverare + -nt = imperfect subjunctive, showing ongoing action in past narrative.",
                "Remember the quick formula: present infinitive + personal endings = imperfect subjunctive.",
            ),
            make_choose(
                "l37_q4", "John 7:38",
                "flumina de ventre ejus fluent aquæ vivæ.",
                "What case, number, and gender is flumina?",
                ["Nominative plural neuter of flumen ('rivers')", "Nominative singular feminine", "Accusative singular masculine", "Genitive plural neuter"],
                "Nominative plural neuter of flumen ('rivers')",
                "Right! 3rd-declension neuter nouns in -men form their nom./acc. plural in -mina (flumen -> flumina), subject of fluent.",
                "flumen, fluminis (n.) is 3rd-declension neuter: plural ends in -a (flumina).",
            ),
            make_choose(
                "l37_q5", "John 8:11",
                "Nec ego te condemnabo: vade, et jam amplius noli peccare.",
                "What grammatical form is noli peccare?",
                ["Singular negative imperative / prohibition ('do not sin')", "Plural negative imperative", "Future indicative", "Passive infinitive"],
                "Singular negative imperative / prohibition ('do not sin')",
                "Exactly! noli (sg.) vs. nolite (pl.) + present infinitive = direct prohibition ('sin no more').",
                "noli is the singular imperative of nolo, paired with infinitive peccare.",
            ),
            make_tiles(
                "l37_q6", "John 7:37",
                "If anyone thirsts, let him come to me and drink.",
                "Assemble Jesus's invitation in John 7:37:",
                ["bibat.", "Si", "ad", "veniat", "sitit,", "me", "quis", "et"],
                ["Si", "quis", "sitit,", "veniat", "ad", "me", "et", "bibat."],
                "Well done! Si quis sitit, veniat ad me et bibat.",
                "Condition Si quis sitit, followed by jussive veniat ad me et bibat.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 38: John 8:12–59 — antequam + Subjunctive, Deponents & Future Conditions
    # ------------------------------------------------------------------
    {
        "id": "38",
        "verses": "John 8:12–59",
        "title": "antequam Abraham fieret, ego sum “before Abraham came to be, I am”",
        "about": "antequam + Subjunctive, Deponent sequor/loquor & Future Conditions",
        "specs": [(8, [12, 31, 32, 34, 36, 51, 58])],
        "words": [
            ["sequor, sequi, secutus sum", "to follow (3rd conj. deponent)"],
            ["lumen, luminis (n.)", "light, lamp"],
            ["maneo, -ere, mansi, mansum", "to remain, abide"],
            ["sermo, sermonis (m.)", "word, speech, discourse"],
            ["libero, -are, -avi, -atum", "to set free, liberate"],
            ["servus, -i (m.)", "servant, slave"],
            ["antequam", "before (conjunction)"],
        ],
        "chartExtra": [
            {
                "value": "antequam-fio",
                "label": "fio, fieri & Temporal antequam",
                "columns": ["Form", "fio ('become / be made')", "Translation"],
                "rows": [
                    ["Pres. Ind. 3 sg.", "fit", "he/it becomes / is made"],
                    ["Fut. Ind. 3 sg.", "fiet", "he/it will become"],
                    ["Impf. Subj. 3 sg.", "fieret", "came to be / might become"],
                    ["Perf. Ind. 3 sg.", "factus/a/um est", "became / was made"],
                ],
                "note": "fio serves as the passive of facio in the present system. In John 8:58, antequam Abraham fieret, ego sum contrasts Abraham's coming-into-being (imperfect subjunctive fieret) with Christ's timeless present (ego sum).",
            }
        ],
        "rules": [
            {
                "title": "antequam / priusquam + Subjunctive",
                "rule": "Temporal clauses introduced by antequam ('before') take the subjunctive in Latin when expressing anticipation or in past narrative: antequam Abraham fieret, ego sum ('before Abraham came to be, I am', John 8:58).",
            },
            {
                "title": "Future More Vivid Condition with Future Perfect",
                "rule": "In Si vos manseritis in sermone meo, vere discipuli mei eritis (John 8:31), Latin pairs future perfect manseritis ('if you abide/shall have abided') with future eritis ('you will be').",
            },
        ],
        "practiceTitle": "Practice: antequam, Deponents & Future Conditions (John 8:12–59)",
        "practice": [
            make_choose(
                "l38_q1", "John 8:58",
                "Amen, amen dico vobis, antequam Abraham fieret, ego sum.",
                "What form is fieret, and why does it contrast so starkly with ego sum?",
                ["Imperfect subjunctive of fio ('came into being') vs. timeless present indicative ego sum ('I am')", "Future indicative of facio vs. past tense", "Perfect indicative of fio vs. future tense", "Present infinitive of fio"],
                "Imperfect subjunctive of fio ('came into being') vs. timeless present indicative ego sum ('I am')",
                "Correct! fieri + -t = fieret (imperfect subjunctive after antequam), contrasting becoming with eternal being (ego sum).",
                "Recall fio, fieri ('become'): present infinitive fieri + -t = imperfect subjunctive fieret.",
            ),
            make_choose(
                "l38_q2", "John 8:12",
                "Ego sum lux mundi: qui sequitur me, non ambulat in tenebris",
                "Why does sequitur have a passive ending -tur yet take a direct object me?",
                ["sequor is a deponent verb (passive form, active transitive meaning 'follows')", "It is passive ('is followed by me')", "me is ablative of agent", "sequitur is an impersonal verb"],
                "sequor is a deponent verb (passive form, active transitive meaning 'follows')",
                "Yes! Deponent sequor, sequi, secutus sum takes an accusative direct object: qui sequitur me ('he who follows me').",
                "A passive verb cannot take an accusative direct object unless it is deponent.",
            ),
            make_choose(
                "l38_q3", "John 8:31",
                "Si vos manseritis in sermone meo, vere discipuli mei eritis",
                "What tense and verb is manseritis?",
                ["Future perfect indicative (2nd pl.) of maneo ('if you shall have remained')", "Present indicative of maneo", "Imperfect subjunctive of maneo", "Perfect passive of mitto"],
                "Future perfect indicative (2nd pl.) of maneo ('if you shall have remained')",
                "Spot on! maneo, manere, mansi -> perfect stem mans- + -eritis = future perfect 2nd pl.",
                "Break down mans-eritis: perfect stem of maneo (mans-) + future perfect 2nd-pl. ending -eritis.",
            ),
            make_choose(
                "l38_q4", "John 8:32",
                "et cognoscetis veritatem, et veritas liberabit vos.",
                "Why does cognoscetis use -e- while liberabit uses -bi- for the same future tense?",
                ["cognosco is 3rd conjugation (-e- future), whereas libero is 1st conjugation (-bo/-bis/-bit future)", "cognoscetis is present and liberabit is future", "liberabit is imperfect", "cognoscetis is subjunctive"],
                "cognosco is 3rd conjugation (-e- future), whereas libero is 1st conjugation (-bo/-bis/-bit future)",
                "Exactly! Mastering the two Latin future systems (1st/2nd -bo/-bi- vs. 3rd/4th -a-/-e-) unlocks the whole Vulgate.",
                "Remember the golden rule: 'In 1 and 2, -bo/-bi-/-bu-; in 3 and 4, -a- and -e-.'",
            ),
            make_choose(
                "l38_q5", "John 8:12",
                "Iterum ergo locutus est eis Jesus",
                "What tense and voice-meaning is locutus est?",
                ["Perfect active meaning of deponent loquor ('he spoke')", "Present passive ('he is spoken')", "Imperfect active ('he was speaking')", "Future active ('he will speak')"],
                "Perfect active meaning of deponent loquor ('he spoke')",
                "Right! loquor, loqui, locutus sum -> locutus est ('he spoke').",
                "Deponent verbs form their perfect like passives (participle + est) but translate actively.",
            ),
            make_tiles(
                "l38_q6", "John 8:32",
                "and you shall know the truth, and the truth shall make you free.",
                "Assemble John 8:32 in Latin:",
                ["veritatem,", "et", "vos.", "cognoscetis", "liberabit", "et", "veritas"],
                ["et", "cognoscetis", "veritatem,", "et", "veritas", "liberabit", "vos."],
                "Excellent! et cognoscetis veritatem, et veritas liberabit vos.",
                "First clause: et cognoscetis veritatem, second clause: et veritas liberabit vos.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 39: John 9:1–41 — Concessive cum, Result/Purpose ut & Impersonal oportet
    # ------------------------------------------------------------------
    {
        "id": "39",
        "verses": "John 9:1–41",
        "title": "cæcus cum essem, modo video “though I was blind, now I see”",
        "about": "Concessive cum + Subjunctive, ut Clauses & Impersonal oportet",
        "specs": [(9, [2, 3, 4, 5, 25, 38, 39])],
        "words": [
            ["cæcus, -a, -um", "blind"],
            ["nascor, nasci, natus sum", "to be born (3rd conj. deponent)"],
            ["pecco, -are, -avi, -atum", "to sin"],
            ["donec", "while, as long as, until"],
            ["nescio, -ire, -ivi", "not to know, be ignorant of"],
            ["modo", "now, just now, only"],
            ["procido, -ere, procidi", "to fall down, prostrate oneself"],
        ],
        "chartExtra": [
            {
                "value": "cum-three",
                "label": "The Three Uses of cum + Subjunctive",
                "columns": ["Type", "Translation of cum", "Vulgate Example"],
                "rows": [
                    ["Circumstantial", "when", "cum vidisset Jesus (5:6)"],
                    ["Causal", "since / because", "cum non didicerit (7:15)"],
                    ["Concessive", "although / though", "cæcus cum essem, modo video (9:25)"],
                ],
                "note": "Context tells you whether cum + subjunctive is circumstantial ('when'), causal ('since'), or concessive ('although'). Look for contrast words like modo ('now') or tamen ('nevertheless') to spot concessive cum!",
            }
        ],
        "rules": [
            {
                "title": "Concessive cum ('Although / Though')",
                "rule": "When a cum + subjunctive clause contrasts with the main clause, translate cum as 'although / though': unum scio, quia cæcus cum essem, modo video ('one thing I know, that though I was blind, now I see', John 9:25).",
            },
            {
                "title": "Purpose & Result Clauses with ut + Subjunctive",
                "rule": "ut + subjunctive expresses purpose ('in order that') or result ('so that'): ut cæcus nasceretur ('that he should be born blind', 9:2); ut qui non vident videant, et qui vident cæci fiant ('that those who do not see may see, and those who see may become blind', 9:39).",
            },
        ],
        "practiceTitle": "Practice: Concessive cum, ut-Clauses & oportet (John 9:1–41)",
        "practice": [
            make_choose(
                "l39_q1", "John 9:25",
                "unum scio, quia cæcus cum essem, modo video.",
                "What nuance does cum essem carry in contrast with modo video?",
                ["Concessive ('though/although I was blind, now I see')", "Purpose ('in order that I might be blind')", "Condition ('if I am blind')", "Command ('let me be blind')"],
                "Concessive ('though/although I was blind, now I see')",
                "Correct! The sharp contrast between cæcus ('blind') and modo video ('now I see') marks cum essem as concessive.",
                "Notice the contrast between past blindness (cæcus ... essem) and present sight (modo video).",
            ),
            make_choose(
                "l39_q2", "John 9:2",
                "Rabbi, quis peccavit, hic, aut parentes ejus, ut cæcus nasceretur?",
                "What form is nasceretur?",
                ["3rd-sg. imperfect subjunctive of deponent nascor ('that he was/should be born')", "Present indicative of nascor", "Future indicative of nascor", "Perfect active indicative"],
                "3rd-sg. imperfect subjunctive of deponent nascor ('that he was/should be born')",
                "Yes! Active-style stem nascere- + passive/deponent -tur = imperfect subjunctive of nascor in secondary sequence after peccavit.",
                "After past peccavit, ut takes the imperfect subjunctive nasceretur (from deponent nascor, 'to be born').",
            ),
            make_choose(
                "l39_q3", "John 9:4",
                "Me oportet operari opera ejus qui misit me, donec dies est",
                "Why is Me in the accusative case before oportet?",
                ["It is the accusative subject of the infinitive operari with impersonal oportet ('I must work')", "It is the direct object of misit", "It is an ablative of means", "It is a vocative"],
                "It is the accusative subject of the infinitive operari with impersonal oportet ('I must work')",
                "Spot on! Impersonal oportet ('it is necessary') takes accusative subject (Me) + infinitive (operari).",
                "Remember the oportet pattern from John 3:30 (Illum oportet crescere): Accusative + oportet + Infinitive.",
            ),
            make_choose(
                "l39_q4", "John 9:39",
                "ut qui non vident videant, et qui vident cæci fiant.",
                "What mood are videant and fiant, and why?",
                ["Present subjunctive (3rd pl.) in a purpose clause after ut", "Future indicative (3rd pl.)", "Present indicative (3rd pl.)", "Imperfect indicative (3rd pl.)"],
                "Present subjunctive (3rd pl.) in a purpose clause after ut",
                "Right! Compare indicative vident ('they see') with subjunctive videant ('may see') and fiant ('may become') right in the same verse!",
                "Look at the direct contrast inside the verse: vident (indicative) vs. videant / fiant (present subjunctive after ut).",
            ),
            make_choose(
                "l39_q5", "John 9:25",
                "Si peccator est, nescio; unum scio",
                "What is the relationship between nescio and scio?",
                ["nescio = ne + scio ('I do not know') vs. scio ('I know')", "nescio is the future of scio", "nescio is the passive of scio", "nescio is the plural of scio"],
                "nescio = ne + scio ('I do not know') vs. scio ('I know')",
                "Yes! Latin fuses ne- + scio into a single verb nescio, nescire ('not to know').",
                "ne- (negative prefix) + scio ('I know') = nescio ('I do not know').",
            ),
            make_tiles(
                "l39_q6", "John 9:25",
                "one thing I know, that though I was blind, now I see.",
                "Assemble the healed man's famous reply in John 9:25:",
                ["modo", "unum", "essem,", "quia", "video.", "cæcus", "scio,", "cum"],
                ["unum", "scio,", "quia", "cæcus", "cum", "essem,", "modo", "video."],
                "Masterful! unum scio, quia cæcus cum essem, modo video.",
                "Order: unum scio, quia + cæcus cum essem, + modo video.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 40: Review of John 5–9 (Lessons XXXII–XXXIX)
    # ------------------------------------------------------------------
    {
        "id": "40",
        "verses": "John 5:1–9:41",
        "title": "Review of John 5–9 (Lessons XXXII–XXXIX)",
        "about": "Cumulative Review: Cum-Clauses, Ablative Absolute, Gerunds, Jussives & Indirect Questions",
        "specs": [(5, [24]), (6, [35]), (7, [37]), (8, [58]), (9, [25])],
        "words": [
            ["transeo, -ire, -ii, -itum", "to pass over (John 5:24)"],
            ["volo, velle, volui", "to wish, will (John 5:6, 6:11, 7:17)"],
            ["sequor, sequi, secutus sum", "to follow (John 8:12)"],
            ["fio, fieri, factus sum", "to become, be made (John 5:6, 8:58, 9:39)"],
            ["oportet (impersonal)", "it is necessary, must (John 9:4)"],
            ["utrum ... an", "whether ... or (John 7:17)"],
        ],
        "chartExtra": [
            {
                "value": "rev-5-9",
                "label": "Syntax Toolkit: John 5–9 at a Glance",
                "columns": ["Construction", "Signal", "Vulgate Anchor"],
                "rows": [
                    ["Cum-Circumstantial / Concessive", "cum + impf./plup. subj.", "cum vidisset (5:6); cæcus cum essem (9:25)"],
                    ["Future Perfect", "perf. stem + -ero/-eris/-erit", "qui audierint, vivent (5:25)"],
                    ["Gerund of Purpose", "ad + -ndum", "ad manducandum (6:53)"],
                    ["Ablative Absolute", "noun + ptcp. in abl.", "die festo mediante (7:14)"],
                    ["Indirect Question", "utrum ... an + subj.", "utrum ex Deo sit, an ... loquar (7:17)"],
                    ["Jussive Subjunctive", "3rd pres. subj.", "veniat ad me et bibat (7:37)"],
                    ["Temporal antequam", "antequam + subj.", "antequam Abraham fieret (8:58)"],
                ],
                "note": "With these seven syntax patterns mastered, you can read complex subordinated Latin sentences across the entire Gospel of John without guessing.",
            }
        ],
        "rules": [
            {
                "title": "Reading Subordinated Latin Sentences",
                "rule": "When you meet a long Vulgate sentence, first spot the main indicative verb, then label each subordinate marker: cum (+ subj.), ut (+ subj.), utrum ... an (+ subj.), antequam (+ subj.), or an Ablative Absolute.",
            },
            {
                "title": "Two Future Systems & Future Perfect Precision",
                "rule": "1st/2nd conjugations use -bo/-bi-/-bu- (condemnabo, liberabit); 3rd/4th conjugations use -a-/-e- (esuriet, cognoscetis, ejiciam); and prior future actions in subordinate clauses use the future perfect (audierint, manseritis, traxerit).",
            },
        ],
        "practiceTitle": "Cumulative Review: John 5–9 (Lessons XXXII–XXXIX)",
        "practice": [
            make_choose(
                "l40_q1", "John 5:6 & 9:25",
                "cum vidisset (5:6) vs. cæcus cum essem (9:25)",
                "How do the tenses of these two cum-clauses differ?",
                ["vidisset is pluperfect subjunctive (prior action); essem is imperfect subjunctive (contemporaneous/concessive state)", "Both are present indicative", "vidisset is future and essem is present", "essem is pluperfect and vidisset is imperfect"],
                "vidisset is pluperfect subjunctive (prior action); essem is imperfect subjunctive (contemporaneous/concessive state)",
                "Correct! Pluperfect subjunctive = action completed before; imperfect subjunctive = state ongoing at the time.",
                "Compare -isse-t (pluperfect subjunctive) with esse-m (imperfect subjunctive).",
            ),
            make_choose(
                "l40_q2", "John 6:53",
                "dare ad manducandum",
                "Which grammatical construction expresses 'to eat' here?",
                ["ad + accusative gerund (-ndum)", "Ablative absolute", "Jussive subjunctive", "Indirect question"],
                "ad + accusative gerund (-ndum)",
                "Yes! ad + accusative gerund is Latin's idiomatic purpose construction.",
                "ad + -ndum = accusative gerund of purpose.",
            ),
            make_choose(
                "l40_q3", "John 7:14",
                "die festo mediante",
                "Which syntax pattern is illustrated by die festo mediante?",
                ["Ablative absolute", "Double indirect question", "Negative prohibition", "Future perfect condition"],
                "Ablative absolute",
                "Spot on! Noun (die festo) + participle (mediante) both in the ablative.",
                "Both the noun phrase and the present participle are in the ablative case.",
            ),
            make_choose(
                "l40_q4", "John 7:17",
                "utrum ex Deo sit, an ego a meipso loquar",
                "What forces sit and loquar into the subjunctive mood?",
                ["Double indirect question (utrum ... an)", "Jussive command", "Contrary-to-fact condition", "Ablative absolute"],
                "Double indirect question (utrum ... an)",
                "Correct! Indirect questions always take the subjunctive in Latin.",
                "utrum ... an ('whether ... or') marks a double indirect question.",
            ),
            make_choose(
                "l40_q5", "John 7:37 & 8:7",
                "veniat ... bibat ... mittat",
                "What shared grammatical function do these three 3rd-person present subjunctives perform?",
                ["Jussive subjunctive (3rd-person commands: 'let him come/drink/cast')", "Past narrative", "Indirect statement", "Passive voice"],
                "Jussive subjunctive (3rd-person commands: 'let him come/drink/cast')",
                "Right! Independent 3rd-person present subjunctive = jussive command.",
                "All three are 3rd-person present subjunctives issuing commands ('let him ...').",
            ),
            make_tiles(
                "l40_q6", "John 8:58",
                "before Abraham came to be, I am.",
                "Assemble the climax of John 8 in Latin:",
                ["fieret,", "ego", "antequam", "sum.", "Abraham"],
                ["antequam", "Abraham", "fieret,", "ego", "sum."],
                "Brilliant! antequam Abraham fieret, ego sum — Batch 2 mastered!",
                "Temporal clause antequam Abraham fieret, followed by ego sum.",
            ),
        ],
    },
]


def main():
    latlex, latmorph, ls_map = load_latin_lex_helpers()
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))

    unit_map_by_lesson = {row["lesson"]: row for row in wb["unitMap"]}
    for spec in LESSONS_SPEC:
        lid = spec["id"]
        passages = build_passages(spec["specs"], latlex, latmorph, ls_map)
        wb["lessons"][lid] = {
            "id": lid,
            "title": spec["title"],
            "verses": spec["verses"],
            "passages": passages,
            "words": spec["words"],
            "chartExtra": spec["chartExtra"],
            "rules": spec["rules"],
            "practiceTitle": spec["practiceTitle"],
            "practice": spec["practice"],
        }
        if lid not in wb["johnLessons"]:
            wb["johnLessons"].append(lid)
        rom = ROMAN[int(lid)]
        entry = {
            "lesson": rom,
            "verses": spec["verses"],
            "about": spec["about"],
            "status": "Ready",
        }
        if rom in unit_map_by_lesson:
            unit_map_by_lesson[rom].update(entry)
        else:
            wb["unitMap"].append(entry)
            unit_map_by_lesson[rom] = entry

    wb["johnLessons"] = sorted(wb["johnLessons"], key=lambda x: int(x))

    errors, total_ex = audit_lessons(wb, 40)
    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))
    print(f"AUDIT Batch 2 PASSED: 40 total Latin lessons (1..40), {total_ex} total verified exercises, 0 errors.")


if __name__ == "__main__":
    main()
