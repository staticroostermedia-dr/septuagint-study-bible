#!/usr/bin/env python3
"""Build 5-lesson inductive Scripture workbooks for Gothic (Wulfila), Syriac (Peshitta),
and Old Church Slavonic (Codex Marianus/Zographensis) on dev-site.
Outputs:
  workbook/data/gothic_unit1.json
  workbook/data/syriac_unit1.json
  workbook/data/slavonic_unit1.json
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "workbook", "data")

def tok(w, g, after=" "):
    return {"word": w, "gloss": g, "after": after}

def ch(pfx, lid, idx, src, ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4, f"Bad opts {pfx}{lid}_{idx}"
    return {
        "id": f"{pfx}{lid}_{idx}", "kind": "choose", "ref": f"Exercise 1.{idx}",
        "greek": src, "prompt": "Translate into English:", "options": opts, "answer": ans,
        "yes": f"Yes. {src} = {ans}", "no": f"Check the text: {src} = {ans}",
    }

def ti(pfx, lid, idx, eng, target):
    disp = " ".join(target)
    return {
        "id": f"{pfx}{lid}_{idx}", "kind": "tiles", "ref": f"Exercise 2.{idx}",
        "english": f"“{eng}”", "prompt": "Build the sentence:", "tiles": list(target), "target": list(target),
        "yes": f"Yes. {disp}", "no": f"Order: {disp}",
    }

def make_course(lang, lang_label, storage_key, title, summary, sources, lessons):
    return {
        "version": 1, "lang": lang, "langLabel": lang_label, "storageKey": storage_key,
        "title": title, "summary": summary,
        "lessonSteps": ["Read", "Words", "Rules", "Practice"],
        "eimiSteps": ["Chart"], "lessonQuiz": "Practice", "eimiQuiz": "Chart",
        "johnLessons": [str(i) for i in range(1, len(lessons) + 1)],
        "unitMap": [], "standingCharts": [], "standingChartTables": {},
        "glossParse": {}, "lessons": lessons,
        "eimi": {"title": f"{lang_label} Reference", "rows": []}, "sources": sources,
    }

# ── 1. GOTHIC (Wulfila, 4th c. AD) — 5 Lessons on Atta unsar & Luke 2 ──────
GOTHIC = make_course(
    "got", "Gothic (Wulfila)", "gallicantus-gothic-u1",
    "Reading Gothic (5 Lessons)",
    "Learn Wulfila’s 4th-century Gothic Bible — the oldest surviving Germanic Scripture — through the Lord’s Prayer (Atta unsar) and the Nativity.",
    ["Codex Argenteus (Wulfila, 4th c. AD; public domain)", "Joseph Wright, Grammar of the Gothic Language (1910, public domain)"],
    {
        "1": {
            "id": "1", "title": "Atta unsar “Our Father”", "verses": "Gothic Matthew 6:9",
            "passages": [{"ref": "Gothic Matthew 6:9", "tokens": [
                tok("Atta", "Father (voc. sg.)"), tok("unsar", "our"), tok("þu", "thou"),
                tok("in", "in (+ dat.)"), tok("himinam", "heaven(s) (dat. pl.)", ", "),
                tok("weihnai", "may it be hallowed (opt. 3sg.)"), tok("namo", "name (nom. sg.)"),
                tok("þein", "thy (nom. sg.)", "."),
            ]}],
            "words": [
                ["Atta", "Father (intimate Germanic word)", "voc. sg."],
                ["unsar", "our (cf. OE ūre, German unser)", "pron."],
                ["þu", "thou (identical to OE þū)", "nom. sg."],
                ["himinam", "in heaven(s) (dative pl. -am)", "dat. pl."],
                ["weihnai", "may it be hallowed (optative)", "opt. 3sg."],
                ["namo þein", "thy name", "nom. sg."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Gothic & Old English cousins", "body": "Gothic was written 600 years before West Saxon Old English, yet you can spot the family resemblance immediately: þu = þū, namo = nama, þein = þīn!"},
                {"title": "Dative plural -am", "body": "Where Old English uses -um (heofonum), Gothic uses -am (himinam = 'in the heavens')."},
            ],
            "practiceTitle": "Practice — Lesson I",
            "practice": [
                ch("gt", 1, 1, "Namo unsar in himinam.", "Our name in heaven.", ["Our Father in heaven.", "Thy name on earth.", "May thy name come."]),
                ch("gt", 1, 2, "Weihnai atta unsar.", "May our Father be hallowed.", ["May thy name be hallowed.", "Our Father is in heaven.", "Thou art our Father."]),
                ti("gt", 1, 3, "Our Father, thou in heaven.", ["Atta", "unsar", "þu", "in", "himinam"]),
                ti("gt", 1, 4, "Hallowed be thy name.", ["weihnai", "namo", "þein"]),
            ],
        },
        "2": {
            "id": "2", "title": "Qimai þiudinassus þeins “Thy kingdom come”", "verses": "Gothic Matthew 6:10",
            "passages": [{"ref": "Gothic Matthew 6:10", "tokens": [
                tok("Qimai", "may it come (opt. 3sg.)"), tok("þiudinassus", "kingdom (nom. sg.)"),
                tok("þeins", "thy", ". "), tok("Wairþai", "may it be done (opt. 3sg.)"),
                tok("wilja", "will (nom. sg.)"), tok("þeins", "thy", ", "),
                tok("swe", "as"), tok("in", "in"), tok("himina", "heaven (dat. sg.)"),
                tok("jah", "and / also"), tok("ana", "on"), tok("airþai", "earth (dat. sg.)", "."),
            ]}],
            "words": [
                ["qimai", "may it come (from qiman, 'come')", "opt. 3sg."],
                ["þiudinassus", "kingdom (from þiudans, 'king')", "nom. sg."],
                ["wairþai", "may it become / be done", "opt. 3sg."],
                ["wilja", "will (cf. OE willa)", "nom. sg."],
                ["jah", "and, also", "conj."],
                ["airþai", "earth (cf. OE eorþan)", "dat. sg."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Optative -ai ('May it…')", "body": "Gothic expresses wishes and prayers with the optative ending -ai: weihnai ('may it be hallowed'), qimai ('may it come'), wairþai ('may it be done')."},
            ],
            "practiceTitle": "Practice — Lesson II",
            "practice": [
                ch("gt", 2, 1, "Wairþai wilja unsar ana airþai.", "May our will be done on earth.", ["May thy kingdom come in heaven.", "Our Father is on earth.", "May thy name be hallowed on earth."]),
                ch("gt", 2, 2, "Qimai atta unsar ana airþai.", "May our Father come on earth.", ["Our Father is in heaven.", "May thy will come.", "As in heaven also on earth."]),
                ti("gt", 2, 3, "May thy kingdom come.", ["Qimai", "þiudinassus", "þeins"]),
                ti("gt", 2, 4, "As in heaven also on earth.", ["swe", "in", "himina", "jah", "ana", "airþai"]),
            ],
        },
        "3": {
            "id": "3", "title": "Hlaif unsarana gif unsis “Give us our bread”", "verses": "Gothic Matthew 6:11",
            "passages": [{"ref": "Gothic Matthew 6:11", "tokens": [
                tok("Hlaif", "bread / loaf (acc. sg.)"), tok("unsarana", "our (acc. sg.)"),
                tok("þana", "the (acc. sg.)"), tok("sinteinan", "daily (acc. sg.)"),
                tok("gif", "give! (impv. 2sg.)"), tok("unsis", "to us (dat. pl.)"),
                tok("himma", "this (dat. sg.)"), tok("daga", "day (dat. sg.)", "."),
            ]}],
            "words": [
                ["hlaif", "bread, loaf (cf. OE hlāf, OCS хлѣбъ!)", "acc. sg."],
                ["sinteinan", "daily, continual", "acc. sg."],
                ["gif", "give! (impv. of giban)", "impv. 2sg."],
                ["unsis", "to us (dat. pl.)", "dat. pl."],
                ["himma daga", "on this day / today", "dat. sg."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Accusative -ana / -an", "body": "Notice how masculine accusative adjectives and articles agree with hlaif ('bread'): unsarana þana sinteinan."},
            ],
            "practiceTitle": "Practice — Lesson III",
            "practice": [
                ch("gt", 3, 1, "Atta unsar, gif unsis hlaif himma daga.", "Our Father, give us bread today.", ["Give us thy kingdom today.", "Our bread is in heaven.", "May our bread come today."]),
                ch("gt", 3, 2, "Gif unsis þiudinassu þeinana.", "Give us thy kingdom.", ["Give us our daily bread.", "Forgive us our debts.", "Deliver us from evil."]),
                ti("gt", 3, 3, "Give us our daily bread today.", ["Hlaif", "unsarana", "þana", "sinteinan", "gif", "unsis", "himma", "daga"]),
            ],
        },
        "4": {
            "id": "4", "title": "Aflet unsis “Forgive us” & Lausei uns “Deliver us”", "verses": "Gothic Matthew 6:12–13",
            "passages": [{"ref": "Gothic Matthew 6:12–13", "tokens": [
                tok("Jah", "and"), tok("aflet", "forgive! (impv. 2sg.)"), tok("unsis", "us"),
                tok("þatei", "what"), tok("skulans", "debtors"), tok("sijaima", "we are", ". "),
                tok("Ak", "but"), tok("lausei", "deliver! (impv. 2sg.)"), tok("uns", "us"),
                tok("af", "from"), tok("þamma", "the"), tok("ubilin", "evil one", "."),
            ]}],
            "words": [
                ["aflet", "forgive! let go! (from af-letan)", "impv. 2sg."],
                ["skulans", "debtors (cf. English 'shall')", "nom. pl."],
                ["ni", "not (cf. OE ne)", "adv."],
                ["ak", "but (cf. OE ac!)", "conj."],
                ["lausei", "deliver! loose! (cf. OE ālȳs)", "impv. 2sg."],
                ["ubilin", "evil (cf. OE yfele)", "dat. sg."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Greek spelling influence: gg = /ng/", "body": "Because Wulfila adapted the Greek alphabet, Gothic spells /ng/ as gg: briggais ('bring') and aggilus ('angel') are pronounced bring-ehs and ang-ee-loos!"},
            ],
            "practiceTitle": "Practice — Lesson IV",
            "practice": [
                ch("gt", 4, 1, "Atta unsar, lausei uns af þamma ubilin.", "Our Father, deliver us from the evil one.", ["Our Father, lead us into evil.", "Forgive our debtors today.", "Give us our daily bread."]),
                ch("gt", 4, 2, "Weis afletam þaim skulam unsaraim.", "We forgive our debtors.", ["Our debtors forgive us.", "We do not forgive.", "Deliver us from our debtors."]),
                ti("gt", 4, 3, "But deliver us from the evil one.", ["ak", "lausei", "uns", "af", "þamma", "ubilin"]),
            ],
        },
        "5": {
            "id": "5", "title": "Wulþus in hauhistjam Guda “Glory to God” (Review)", "verses": "Gothic Matthew 6:13b & Luke 2:14",
            "passages": [{"ref": "Gothic Luke 2:14", "tokens": [
                tok("Wulþus", "glory (nom. sg.)"), tok("in", "in"),
                tok("hauhistjam", "the highest (dat. pl.)"), tok("Guda", "to God (dat. sg.)", ", "),
                tok("jah", "and"), tok("ana", "on"), tok("airþai", "earth (dat. sg.)"),
                tok("gawairþi", "peace (nom. sg.)"), tok("in", "among"),
                tok("mannam", "people (dat. pl.)"), tok("godis", "of good"),
                tok("wiljins", "will (gen. sg.)", "."),
            ]}],
            "words": [
                ["wulþus", "glory (cf. OE wuldor)", "nom. sg."],
                ["mahts", "power, might", "nom. sg."],
                ["Guda", "to God (dat. sg. of Guþ)", "dat. sg."],
                ["gawairþi", "peace", "nom. sg."],
                ["mannam", "people, men (dat. pl.)", "dat. pl."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Gothic Gateway Complete!", "body": "You’ve read real 4th-century Gothic from the Codex Argenteus — the oldest surviving Germanic literature on earth."},
            ],
            "practiceTitle": "Review — Lesson V",
            "practice": [
                ch("gt", 5, 1, "Þeina ist þiudangardi jah mahts jah wulþus in aiwins.", "Thine is the kingdom and the power and the glory forever.", ["Glory to God on earth.", "Give us peace forever.", "Our Father is in heaven."]),
                ch("gt", 5, 2, "Gawairþi ana airþai in mannam.", "Peace on earth among people.", ["Glory on earth among shepherds.", "Power in heaven forever.", "Deliver people from evil."]),
                ti("gt", 5, 3, "Glory to God in the highest.", ["Wulþus", "in", "hauhistjam", "Guda"]),
            ],
        },
    }
)

# ── 2. SYRIAC (Peshitta, Aramaic — RTL) — 5 Lessons ────────────────────────
SYRIAC = make_course(
    "syr", "Syriac (Peshitta)", "gallicantus-syriac-u1",
    "Reading Syriac (5 Lessons)",
    "Read the ancient Aramaic/Syriac Peshitta — closest surviving literary dialect to the language Jesus spoke — through the Lord’s Prayer and John 1.",
    ["Syriac Peshitta (2nd–5th c. AD; public domain)", "Theodor Nöldeke, Compendious Syriac Grammar (1904, public domain)"],
    {
        "1": {
            "id": "1", "title": "ܐܒܘܢ ܕܒܫܡܝܐ “Our Father in heaven”", "verses": "Syriac Matthew 6:9",
            "passages": [{"ref": "Syriac Matthew 6:9", "tokens": [
                tok("ܐܒܘܢ", "our Father (ah-BOON)"), tok("ܕܒܫܡܝܐ", "who art in heaven"),
                tok("ܢܬܩܕܫ", "may it be hallowed"), tok("ܫܡܟ", "thy name", "."),
            ]}],
            "words": [
                ["ܐܒܘܢ", "our Father (abba + -un 'our')", "noun"],
                ["ܕܒܫܡܝܐ", "who is in heaven (d- 'who' + b- 'in' + shmayo)", "phrase"],
                ["ܢܬܩܕܫ", "may it be hallowed (root q-d-sh)", "verb"],
                ["ܫܡܟ", "thy name (shma + -k 'thy')", "noun"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Semitic cousins: Syriac & Hebrew", "body": "Syriac reads right-to-left and shares nearly all its core roots with Hebrew: ܫܡܝܐ (shmayo) = Hebrew שָׁמַיִם (shamayim, 'heaven'), ܫܡܐ (shma) = שֵׁם (shem, 'name')."},
                {"title": "Prefixes ܕ (d-) and ܒ (b-)", "body": "Just like Hebrew, Syriac glues short particles to the front: ܕ = 'who/which/of', ܒ = 'in', ܘ = 'and'."},
            ],
            "practiceTitle": "Practice — Lesson I",
            "practice": [
                ch("sy", 1, 1, "ܐܒܘܢ ܕܒܫܡܝܐ", "Our Father who art in heaven", ["Hallowed be thy name", "Thy kingdom come", "Give us today our bread"]),
                ch("sy", 1, 2, "ܢܬܩܕܫ ܫܡܟ", "May thy name be hallowed", ["May thy will be done", "Our Father in heaven", "Deliver us from evil"]),
                ti("sy", 1, 3, "Our Father who art in heaven, hallowed be thy name.", ["ܐܒܘܢ", "ܕܒܫܡܝܐ", "ܢܬܩܕܫ", "ܫܡܟ"]),
            ],
        },
        "2": {
            "id": "2", "title": "ܬܐܬܐ ܡܠܟܘܬܟ “Thy kingdom come”", "verses": "Syriac Matthew 6:10",
            "passages": [{"ref": "Syriac Matthew 6:10", "tokens": [
                tok("ܬܐܬܐ", "may it come"), tok("ܡܠܟܘܬܟ", "thy kingdom"),
                tok("ܢܗܘܐ", "may it be done"), tok("ܨܒܝܢܟ", "thy will"),
                tok("ܐܝܟܢܐ", "as"), tok("ܕܒܫܡܝܐ", "in heaven"),
                tok("ܐܦ", "also"), tok("ܒܐܪܥܐ", "on earth", "."),
            ]}],
            "words": [
                ["ܡܠܟܘܬܟ", "thy kingdom (malkutak)", "noun"],
                ["ܨܒܝܢܟ", "thy will (sebyanak)", "noun"],
                ["ܒܐܪܥܐ", "on earth (b-ar'a; cf. Heb. erets)", "noun"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Possessive suffix -ܟ (-k = 'thy')", "body": "Notice how every petition ends in -ܟ ('your/thy'): ܫܡܟ (shmak, 'thy name'), ܡܠܟܘܬܟ (malkutak, 'thy kingdom'), ܨܒܝܢܟ (sebyanak, 'thy will')."},
            ],
            "practiceTitle": "Practice — Lesson II",
            "practice": [
                ch("sy", 2, 1, "ܢܗܘܐ ܨܒܝܢܟ ܒܐܪܥܐ", "May thy will be done on earth.", ["May thy kingdom come in heaven.", "Hallowed be thy name.", "Give us bread on earth."]),
                ch("sy", 2, 2, "ܬܐܬܐ ܡܠܟܘܬܟ", "May thy kingdom come.", ["May thy will be done.", "As in heaven also on earth.", "Our Father in heaven."]),
                ti("sy", 2, 3, "Thy kingdom come; thy will be done.", ["ܬܐܬܐ", "ܡܠܟܘܬܟ", "ܢܗܘܐ", "ܨܒܝܢܟ"]),
            ],
        },
        "3": {
            "id": "3", "title": "ܗܒ ܠܢ ܠܚܡܐ “Give us bread”", "verses": "Syriac Matthew 6:11–13",
            "passages": [{"ref": "Syriac Matthew 6:11, 13", "tokens": [
                tok("ܗܒ", "give!"), tok("ܠܢ", "to us"), tok("ܠܚܡܐ", "bread"),
                tok("ܕܣܘܢܩܢܢ", "of our need (daily)"), tok("ܝܘܡܢܐ", "today", ". "),
                tok("ܐܠܐ", "but"), tok("ܦܨܢ", "deliver us"), tok("ܡܢ", "from"),
                tok("ܒܝܫܐ", "the evil one", "."),
            ]}],
            "words": [
                ["ܗܒ ܠܢ", "give to us (hab lan)", "verb"],
                ["ܠܚܡܐ", "bread (lachma; cf. Bethlehem)", "noun"],
                ["ܝܘܡܢܐ", "today (yawmana)", "adv."],
                ["ܡܢ ܒܝܫܐ", "from the evil one (men bisha)", "phrase"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Suffix -ܢ (-n = 'us / our')", "body": "Look for -ܢ at the end of words for 'us / our': ܐܒܘܢ (our Father), ܠܢ (to us), ܦܨܢ (deliver us)!"},
            ],
            "practiceTitle": "Practice — Lesson III",
            "practice": [
                ch("sy", 3, 1, "ܐܒܘܢ ܗܒ ܠܢ ܠܚܡܐ ܝܘܡܢܐ", "Our Father, give us bread today.", ["Our Father, deliver us today.", "Give us thy kingdom.", "Forgive us our debts."]),
                ch("sy", 3, 2, "ܦܨܢ ܡܢ ܒܝܫܐ", "Deliver us from the evil one.", ["Lead us not into temptation.", "Give us daily bread.", "Hallowed be thy name."]),
                ti("sy", 3, 3, "Give us today our daily bread.", ["ܗܒ", "ܠܢ", "ܠܚܡܐ", "ܕܣܘܢܩܢܢ", "ܝܘܡܢܐ"]),
            ],
        },
        "4": {
            "id": "4", "title": "ܒܪܫܝܬ ܡܠܬܐ “In the beginning was the Word”", "verses": "Syriac John 1:1",
            "passages": [{"ref": "Syriac John 1:1", "tokens": [
                tok("ܒܪܫܝܬ", "in the beginning"), tok("ܐܝܬܘܗܝ", "existed"),
                tok("ܗܘܐ", "was"), tok("ܡܠܬܐ", "the Word (Melta)"),
                tok("ܠܘܬ", "with"), tok("ܐܠܗܐ", "God (Alaha)", "."),
            ]}],
            "words": [
                ["ܒܪܫܝܬ", "in the beginning (b-reshit — echoes Genesis 1:1!)", "phrase"],
                ["ܡܠܬܐ", "the Word, Logos (Melta)", "noun"],
                ["ܠܘܬ", "with, beside (lwat)", "prep."],
                ["ܐܠܗܐ", "God (Alaha)", "noun"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "B-reshit links Genesis 1:1 and John 1:1", "body": "In Syriac, John 1:1 opens with ܒܪܫܝܬ (b-reshit) — the exact cognate of Hebrew Genesis 1:1 (בְּרֵאשִׁית, bereshit)!"},
            ],
            "practiceTitle": "Practice — Lesson IV",
            "practice": [
                ch("sy", 4, 1, "ܡܠܬܐ ܠܘܬ ܐܠܗܐ", "The Word with God.", ["God in heaven.", "The light in darkness.", "The Word on earth."]),
                ch("sy", 4, 2, "ܒܪܫܝܬ ܐܠܗܐ", "In the beginning, God.", ["In heaven, our Father.", "From the evil one.", "Today, our bread."]),
                ti("sy", 4, 3, "In the beginning was the Word.", ["ܒܪܫܝܬ", "ܐܝܬܘܗܝ", "ܗܘܐ", "ܡܠܬܐ"]),
            ],
        },
        "5": {
            "id": "5", "title": "ܚܝܐ ܘܢܘܗܪܐ “Life and Light” (Review)", "verses": "Syriac John 1:4–5",
            "passages": [{"ref": "Syriac John 1:4–5", "tokens": [
                tok("ܒܗ", "in him"), tok("ܚܝܐ", "life"), tok("ܗܘܐ", "was"),
                tok("ܘܚܝܐ", "and the life"), tok("ܢܘܗܪܐ", "light"),
                tok("ܕܒܢܝܢܫܐ", "of humanity", ". "),
                tok("ܢܘܗܪܐ", "the light"), tok("ܒܚܫܘܟܐ", "in darkness"),
                tok("ܡܢܗܪ", "shines", "."),
            ]}],
            "words": [
                ["ܚܝܐ", "life (chayye; cf. Heb. chayyim)", "noun"],
                ["ܢܘܗܪܐ", "light (nuhra)", "noun"],
                ["ܚܫܘܟܐ", "darkness (chesoka; cf. Heb. choshekh)", "noun"],
                ["ܡܢܗܪ", "shines (manhar)", "verb"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Syriac Gateway Complete!", "body": "You can now recognize the core Aramaic/Syriac roots of the Lord’s Prayer and John 1 right alongside Hebrew and Greek."},
            ],
            "practiceTitle": "Review — Lesson V",
            "practice": [
                ch("sy", 5, 1, "ܢܘܗܪܐ ܒܚܫܘܟܐ ܡܢܗܪ", "The light shines in the darkness.", ["Darkness shines in heaven.", "Life was with God.", "Our Father gives light."]),
                ch("sy", 5, 2, "ܚܝܐ ܘܢܘܗܪܐ ܠܘܬ ܐܠܗܐ", "Life and light with God.", ["Darkness and evil on earth.", "Bread and kingdom today.", "Name and will in heaven."]),
                ti("sy", 5, 3, "The light shines in darkness.", ["ܢܘܗܪܐ", "ܒܚܫܘܟܐ", "ܡܢܗܪ"]),
            ],
        },
    }
)

# ── 3. OLD CHURCH SLAVONIC (Codex Zographensis/Marianus) — 5 Lessons ───────
SLAVONIC = make_course(
    "chu", "Old Church Slavonic", "gallicantus-ocs-u1",
    "Reading Old Church Slavonic (5 Lessons)",
    "Read the 9th–11th century Cyrillic Scripture of Sts. Cyril and Methodius through the Lord’s Prayer (Отьче нашь) and John 1.",
    ["Codex Zographensis & Codex Marianus (public domain)", "Horace Lunt, Old Church Slavonic Grammar (public domain)"],
    {
        "1": {
            "id": "1", "title": "Отьче нашь “Our Father”", "verses": "OCS Matthew 6:9",
            "passages": [{"ref": "OCS Matthew 6:9", "tokens": [
                tok("Отьче", "O Father (voc. sg.)"), tok("нашь", "our", ", "),
                tok("иже", "who"), tok("еси", "art (pres. 2sg.)"),
                tok("на", "in / on"), tok("небесѣхъ", "the heavens (loc. pl.)", ", "),
                tok("да", "may"), tok("свѧтитъ сѧ", "be hallowed"),
                tok("имѧ", "name"), tok("твое", "thy", "."),
            ]}],
            "words": [
                ["Отьче", "O Father! (vocative of отьць)", "voc. sg."],
                ["нашь", "our (cf. Latin noster)", "pron."],
                ["еси", "thou art (2sg. of быти)", "verb"],
                ["небесѣхъ", "in the heavens (locative plural)", "loc. pl."],
                ["имѧ твое", "thy name", "nom. sg."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Vocative case: Отьче!", "body": "Just like Greek πάτερ and Latin pater, Old Church Slavonic has a dedicated vocative case for direct address: отьць ('father') → Отьче! ('O Father!')."},
                {"title": "Optative particle да ('may…')", "body": "Old Church Slavonic translates Greek 3rd-person imperatives with да + present tense: да свѧтитъ сѧ ('may it be hallowed')."},
            ],
            "practiceTitle": "Practice — Lesson I",
            "practice": [
                ch("cs", 1, 1, "Отьче нашь на небесѣхъ", "Our Father in the heavens", ["Thy name on earth", "Thy kingdom come", "Give us our bread"]),
                ch("cs", 1, 2, "Да свѧтитъ сѧ имѧ твое", "May thy name be hallowed", ["May thy will be done", "Our Father in heaven", "Forgive us our debts"]),
                ti("cs", 1, 3, "Our Father, who art in heaven.", ["Отьче", "нашь", "иже", "еси", "на", "небесѣхъ"]),
            ],
        },
        "2": {
            "id": "2", "title": "Да придетъ цѣсарьствие твое “Thy kingdom come”", "verses": "OCS Matthew 6:10",
            "passages": [{"ref": "OCS Matthew 6:10", "tokens": [
                tok("Да", "may"), tok("придетъ", "come"), tok("цѣсарьствие", "kingdom"),
                tok("твое", "thy", ". "), tok("Да", "may"), tok("бѫдетъ", "be done"),
                tok("волѧ", "will"), tok("твоя", "thy", ", "),
                tok("яко", "as"), tok("на", "in"), tok("небеси", "heaven"),
                tok("и", "and"), tok("на", "on"), tok("земли", "earth", "."),
            ]}],
            "words": [
                ["цѣсарьствие", "kingdom (from цѣсарь, 'Caesar/king')", "nom. sg."],
                ["волѧ", "will (cf. English 'will')", "nom. sg."],
                ["земли", "on earth (locative of землѧ)", "loc. sg."],
                ["яко", "as, like", "conj."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Caesar → Цѣсарь → Tsar!", "body": "The OCS word for 'kingdom' (цѣсарьствие) comes directly from Latin Caesar — the origin of the Slavic title 'Tsar'!"},
            ],
            "practiceTitle": "Practice — Lesson II",
            "practice": [
                ch("cs", 2, 1, "Да бѫдетъ волѧ твоя на земли", "May thy will be done on earth.", ["May thy kingdom come in heaven.", "Our Father is on earth.", "May thy name be hallowed."]),
                ch("cs", 2, 2, "Яко на небеси и на земли", "As in heaven also on earth.", ["From the evil one.", "In the beginning was the Word.", "Give us today our bread."]),
                ti("cs", 2, 3, "May thy kingdom come.", ["Да", "придетъ", "цѣсарьствие", "твое"]),
            ],
        },
        "3": {
            "id": "3", "title": "Хлѣбъ нашь даждь намъ “Give us our bread”", "verses": "OCS Matthew 6:11–13",
            "passages": [{"ref": "OCS Matthew 6:11, 13", "tokens": [
                tok("Хлѣбъ", "bread / loaf"), tok("нашь", "our"),
                tok("насѫщьныи", "daily"), tok("даждь", "give! (impv.)"),
                tok("намъ", "to us"), tok("дьньсь", "today", ". "),
                tok("Нъ", "but"), tok("избави", "deliver!"), tok("ны", "us"),
                tok("отъ", "from"), tok("лѫкавааго", "the evil one", "."),
            ]}],
            "words": [
                ["хлѣбъ", "bread (cognate with Gothic hlaifs & OE hlāf!)", "acc. sg."],
                ["даждь", "give! (impv. of дати)", "impv. 2sg."],
                ["намъ", "to us (dat. pl.)", "dat. pl."],
                ["дьньсь", "today ('this day')", "adv."],
                ["избави ны", "deliver us!", "impv."],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "A 1,500-year-old loanword: Хлѣбъ = Loaf!", "body": "Early Slavs borrowed хлѣбъ ('bread') from Gothic hlaifs — the exact same word as Old English hlāf ('loaf')!"},
            ],
            "practiceTitle": "Practice — Lesson III",
            "practice": [
                ch("cs", 3, 1, "Отьче нашь, даждь намъ хлѣбъ дьньсь", "Our Father, give us bread today.", ["Our Father, deliver us today.", "Forgive us our debts.", "May thy will be done."]),
                ch("cs", 3, 2, "Избави ны отъ лѫкавааго", "Deliver us from the evil one.", ["Lead us not into temptation.", "Give us our daily bread.", "Hallowed be thy name."]),
                ti("cs", 3, 3, "Give us today our daily bread.", ["Хлѣбъ", "нашь", "насѫщьныи", "даждь", "намъ", "дьньсь"]),
            ],
        },
        "4": {
            "id": "4", "title": "Искони бѣ Слово “In the beginning was the Word”", "verses": "OCS John 1:1",
            "passages": [{"ref": "OCS John 1:1", "tokens": [
                tok("Искони", "in the beginning"), tok("бѣ", "was (imperf. 3sg.)"),
                tok("Слово", "the Word", ", "), tok("и", "and"),
                tok("Слово", "the Word"), tok("бѣ", "was"),
                tok("отъ", "with"), tok("Бога", "God (gen. sg.)", ", "),
                tok("и", "and"), tok("Богъ", "God"), tok("бѣ", "was"),
                tok("Слово", "the Word", "."),
            ]}],
            "words": [
                ["искони", "in the beginning", "adv."],
                ["бѣ", "was (imperfect 3sg. of быти)", "verb"],
                ["Слово", "the Word, Logos", "nom. sg."],
                ["Богъ / Бога", "God (nom. / gen.)", "noun"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Genitive -а after отъ", "body": "Nominative Богъ ('God') becomes genitive Бога after the preposition отъ: отъ Бога = 'with/from God'."},
            ],
            "practiceTitle": "Practice — Lesson IV",
            "practice": [
                ch("cs", 4, 1, "Искони бѣ Богъ", "In the beginning was God.", ["In the beginning was the Word.", "God was on earth.", "The Word was in darkness."]),
                ch("cs", 4, 2, "Слово бѣ отъ Бога", "The Word was with God.", ["God was with men.", "The Word shone in darkness.", "All things were made."]),
                ti("cs", 4, 3, "In the beginning was the Word.", ["Искони", "бѣ", "Слово"]),
            ],
        },
        "5": {
            "id": "5", "title": "Свѣтъ въ тьмѣ свѣтитъ сѧ “Light in darkness” (Review)", "verses": "OCS John 1:4–5",
            "passages": [{"ref": "OCS John 1:4–5", "tokens": [
                tok("Животъ", "life"), tok("бѣ", "was"), tok("свѣтъ", "the light"),
                tok("чловѣкомъ", "of men (dat. pl.)", ". "),
                tok("И", "and"), tok("свѣтъ", "the light"), tok("въ", "in"),
                tok("тьмѣ", "darkness (loc. sg.)"), tok("свѣтитъ сѧ", "shines", "."),
            ]}],
            "words": [
                ["животъ", "life (cf. Latin vīta)", "nom. sg."],
                ["свѣтъ", "light", "nom. sg."],
                ["чловѣкомъ", "of/to men (dat. pl.)", "dat. pl."],
                ["тьмѣ", "darkness (loc. sg.)", "loc. sg."],
                ["свѣтитъ сѧ", "shines", "verb"],
            ],
            "chartExtra": [],
            "rules": [
                {"title": "Old Church Slavonic Gateway Complete!", "body": "You can now read the classic Cyrillic script of the Lord’s Prayer and John 1 side-by-side with Greek, Latin, Old English, Hebrew, Gothic, and Syriac!"},
            ],
            "practiceTitle": "Review — Lesson V",
            "practice": [
                ch("cs", 5, 1, "Свѣтъ Божии въ тьмѣ свѣтитъ сѧ", "God’s light shines in the darkness.", ["Darkness shines in heaven.", "Life was in darkness.", "The Word was not light."]),
                ch("cs", 5, 2, "Животъ бѣ свѣтъ чловѣкомъ", "Life was the light of men.", ["Men were the light of heaven.", "Life was on earth.", "God gave bread to men."]),
                ti("cs", 5, 3, "And the light shines in darkness.", ["И", "свѣтъ", "въ", "тьмѣ", "свѣтитъ", "сѧ"]),
            ],
        },
    }
)

for fname, obj in [("gothic_unit1.json", GOTHIC), ("syriac_unit1.json", SYRIAC), ("slavonic_unit1.json", SLAVONIC)]:
    p = os.path.join(OUT_DIR, fname)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    ex = sum(len(l["practice"]) for l in obj["lessons"].values())
    print(f"Built {fname}: {len(obj['lessons'])} lessons, {ex} exercises.")
