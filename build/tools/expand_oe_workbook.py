#!/usr/bin/env python3
"""Expand workbook/data/old_english_unit1.json from 5 to 12 lessons with fresh,
recombined non-memorized exercises covering John 1, Genesis 1, Psalm 23, John 3:16, and the Beatitudes.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "workbook", "data", "old_english_unit1.json")

def tok(word, gloss, after=" "):
    return {"word": word, "gloss": gloss, "after": after}

def ch(lid, idx, oe, ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4
    return {
        "id": f"oe{lid}_{idx}",
        "kind": "choose",
        "ref": f"Exercise 1.{idx}",
        "greek": oe,
        "prompt": "Translate into English:",
        "options": opts,
        "answer": ans,
        "yes": f"Yes. {oe} = {ans}",
        "no": f"Check the Old English: {oe} = {ans}",
    }

def ti(lid, idx, eng, target):
    disp = " ".join(target) + "."
    return {
        "id": f"oe{lid}_{idx}",
        "kind": "tiles",
        "ref": f"Exercise 2.{idx}",
        "english": f"“{eng}”",
        "prompt": "Translate into Old English:",
        "tiles": list(target),
        "target": list(target),
        "yes": f"Yes. {disp}",
        "no": f"Order: {disp}",
    }

NEW_LESSONS = {
    "6": {
        "id": "6",
        "title": "Þæt lēoht scīnþ “The light shines”",
        "verses": "West Saxon John 1:4–5",
        "passages": [{
            "ref": "West Saxon John 1:4–5",
            "tokens": [
                tok("Þæt", "that / the (nom. sg.)"), tok("līf", "life (nom. sg.)"),
                tok("wæs", "was (past 3sg.)"), tok("manna", "of men (gen. pl.)"),
                tok("lēoht", "light (nom. sg.)", ". "),
                tok("And", "and"), tok("þæt", "the"), tok("lēoht", "light"),
                tok("scīnþ", "shines (pres. 3sg.)"), tok("on", "in (+ dat.)"),
                tok("þȳstrum", "darkness (dat. pl.)", ", "),
                tok("and", "and"), tok("þȳstro", "darkness (nom. pl.)"),
                tok("þæt", "it (acc. sg.)"), tok("ne", "not"),
                tok("ġenāmon", "grasped / comprehended (past 3pl.)", "."),
            ],
        }],
        "words": [
            ["līf", "life (neut.)", "nom. sg."],
            ["lēoht", "light (neut.)", "nom. sg."],
            ["manna", "of men (from mann)", "gen. pl."],
            ["scīnþ", "shines (from scīnan)", "pres. 3sg."],
            ["þȳstrum", "darkness (always pl. in OE)", "dat. pl."],
            ["ġenāmon", "grasped, seized (from ġeniman)", "past 3pl."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Third-person singular -þ", "body": "Old English present-tense singular verbs end in -þ (the ancestor of archaic English '-eth'): scīnþ = 'shines', cymþ = 'comes'."},
            {"title": "Genitive plural -a", "body": "The ending -a marks the genitive plural ('of …'): manna lēoht = 'the light of men'."},
            {"title": "Dative plural -um", "body": "Just like heofonum ('in heaven'), on þȳstrum uses the dative plural -um after the preposition on."},
        ],
        "practiceTitle": "Practice — Lesson VI",
        "practice": [
            ch(6, 1, "Þæt word wæs manna līf.", "The Word was the life of men.", [
                "The life of men was in darkness.",
                "Men did not grasp the Word.",
                "The light shines in heaven.",
            ]),
            ch(6, 2, "Godes lēoht scīnþ on heofonum.", "God’s light shines in heaven.", [
                "Heaven shines in the darkness of God.",
                "God’s light was not in heaven.",
                "The darkness grasped God’s light.",
            ]),
            ch(6, 3, "Þȳstro ne ġenāmon þæt word.", "The darkness did not grasp the Word.", [
                "The Word did not grasp the darkness.",
                "The Word shines in the darkness.",
                "Life was made in the darkness.",
            ]),
            ch(6, 4, "On fruman wæs līf mid Gode.", "In the beginning life was with God.", [
                "In the beginning darkness was with God.",
                "Life was without God in the beginning.",
                "God’s name shines in life.",
            ]),
            ti(6, 5, "The light shines in darkness.", ["þæt", "lēoht", "scīnþ", "on", "þȳstrum"]),
            ti(6, 6, "Life was the light of men.", ["līf", "wæs", "manna", "lēoht"]),
        ],
    },
    "7": {
        "id": "7",
        "title": "On middanġearde “In Middle-earth (the world)”",
        "verses": "West Saxon John 1:9–12",
        "passages": [{
            "ref": "West Saxon John 1:10–12",
            "tokens": [
                tok("Hē", "he (nom. sg.)"), tok("wæs", "was"),
                tok("on", "in (+ dat.)"), tok("middanġearde", "the world / Middle-earth (dat. sg.)", ", "),
                tok("and", "and"), tok("middanġeard", "the world (nom. sg.)"),
                tok("hine", "him (acc. sg.)"), tok("ne", "not"),
                tok("ġecnēow", "knew / recognized (past 3sg.)", ". "),
                tok("Hē", "he"), tok("sealde", "gave (past 3sg.)"),
                tok("him", "to them (dat. pl.)"), tok("anweald", "power / authority (acc. sg.)"),
                tok("þæt", "that"), tok("hiġ", "they"),
                tok("wǣron", "might be (past subj. 3pl.)"), tok("Godes", "of God (gen. sg.)"),
                tok("bearn", "children (nom. pl.)", "."),
            ],
        }],
        "words": [
            ["middanġeard", "world, Middle-earth (lit. middle-enclosure)", "nom. sg."],
            ["hine", "him (accusative of hē)", "acc. sg."],
            ["ġecnēow", "knew, recognized (from oncnāwan)", "past 3sg."],
            ["sealde", "gave (from sellan)", "past 3sg."],
            ["anweald", "power, authority", "acc. sg."],
            ["bearn", "child / children (Scottish 'bairn')", "nom. pl."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Middanġeard = 'Middle-earth'", "body": "The standard Old English word for 'the world' (κόσμος / mundus) is middanġeard — literally 'middle-enclosure' — which J.R.R. Tolkien later modernized as 'Middle-earth'."},
            {"title": "Pronoun cases: hē / hine / him", "body": "Nominative hē ('he'), accusative hine ('him' as direct object), dative him ('to him' or 'to them'). Notice middanġeard hine ne ġecnēow: the world (subject) did not know him (object)."},
        ],
        "practiceTitle": "Practice — Lesson VII",
        "practice": [
            ch(7, 1, "God sealde mannum lēoht on middanġearde.", "God gave men light in the world.", [
                "The world gave light to God.",
                "Men did not give light to the world.",
                "God was not in the world.",
            ]),
            ch(7, 2, "Middanġeard þæt lēoht ne ġecnēow.", "The world did not recognize the light.", [
                "The light did not recognize the world.",
                "The world gave power to the light.",
                "The children of God did not know him.",
            ]),
            ch(7, 3, "Godes bearn ġelȳfaþ on his naman.", "God’s children believe on his name.", [
                "God’s name was not in the world.",
                "The world believes on his children.",
                "His children did not know his name.",
            ]),
            ch(7, 4, "Hē cōm on middanġeard, and hiġ hine ne underfēngon.", "He came into the world, and they did not receive him.", [
                "They came into the world and received him.",
                "He did not come into the world.",
                "He gave them power before he came.",
            ]),
            ti(7, 5, "He was in the world.", ["hē", "wæs", "on", "middanġearde"]),
            ti(7, 6, "He gave them power.", ["hē", "sealde", "him", "anweald"]),
        ],
    },
    "8": {
        "id": "8",
        "title": "Flǣsc ġeworden “Became flesh”",
        "verses": "West Saxon John 1:14",
        "passages": [{
            "ref": "West Saxon John 1:14",
            "tokens": [
                tok("And", "and"), tok("þæt", "the"), tok("word", "Word"),
                tok("wæs", "was"), tok("flǣsc", "flesh (nom. sg.)"),
                tok("ġeworden", "become / made (past part.)", ", "),
                tok("and", "and"), tok("eardode", "dwelt (past 3sg.)"),
                tok("on", "among / in (+ dat.)"), tok("ūs", "us (dat. pl.)", ", "),
                tok("and", "and"), tok("wē", "we"),
                tok("ġesāwon", "saw / beheld (past 1pl.)"), tok("hys", "his (gen. sg.)"),
                tok("wuldor", "glory (acc. sg.)", ", "),
                tok("full", "full (nom. sg.)"), tok("ġyfe", "of grace (gen. sg.)"),
                tok("and", "and"), tok("sōþfæstnesse", "of truth (gen. sg.)", "."),
            ],
        }],
        "words": [
            ["flǣsc", "flesh", "nom. sg."],
            ["ġeworden", "become (past participle of ġeweorþan)", "past part."],
            ["eardode", "dwelt, lived (from eardian)", "past 3sg."],
            ["ġesāwon", "we saw, beheld (from ġesēon)", "past 1pl."],
            ["wuldor", "glory, splendor", "acc. sg."],
            ["ġyfe", "grace, gift (from ġifu)", "gen. sg."],
            ["sōþfæstnesse", "truth, faithfulness", "gen. sg."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "The past-participle prefix ġe-", "body": "Just like modern German ge-, Old English marks past participles with ġe- (pronounced 'yeh-'): ġeworden ('become'), ġehālgod ('hallowed'), ġeworht ('made')."},
            {"title": "Full + Genitive", "body": "Adjectives of fullness take the genitive case in Old English: full ġyfe and sōþfæstnesse = 'full of grace and of truth'."},
        ],
        "practiceTitle": "Practice — Lesson VIII",
        "practice": [
            ch(8, 1, "Wē ġesāwon Godes wuldor on middanġearde.", "We saw God’s glory in the world.", [
                "God saw our glory in the world.",
                "We dwelt in darkness without glory.",
                "The world saw our grace and truth.",
            ]),
            ch(8, 2, "Þæt lēoht eardode on ūs, full sōþfæstnesse.", "The light dwelt among us, full of truth.", [
                "We dwelt in the light without truth.",
                "Truth became darkness among us.",
                "The light did not dwell in the world.",
            ]),
            ch(8, 3, "Godes word wæs mid ūs on eorþan.", "God’s Word was with us on earth.", [
                "Our word was with God in heaven.",
                "God’s Word did not come to earth.",
                "We saw the earth in the beginning.",
            ]),
            ch(8, 4, "Hē sealde ūs ġyfe and sōþfæstnesse.", "He gave us grace and truth.", [
                "We gave him grace and glory.",
                "He saw our flesh and departed.",
                "Grace and truth were not with us.",
            ]),
            ti(8, 5, "The Word became flesh.", ["þæt", "word", "wæs", "flǣsc", "ġeworden"]),
            ti(8, 6, "We saw his glory.", ["wē", "ġesāwon", "hys", "wuldor"]),
        ],
    },
    "9": {
        "id": "9",
        "title": "Ġesceōp God “God created”",
        "verses": "Ælfric’s Genesis 1:1–4",
        "passages": [{
            "ref": "Ælfric’s Genesis 1:1, 3–4",
            "tokens": [
                tok("On", "in (+ dat.)"), tok("angynne", "the beginning (dat. sg.)"),
                tok("ġesceōp", "created / shaped (past 3sg.)"), tok("God", "God (nom. sg.)"),
                tok("heofenan", "the heavens (acc. pl.)"), tok("and", "and"),
                tok("eorþan", "the earth (acc. sg.)", ". "),
                tok("God", "God"), tok("cwæþ", "said (past 3sg.)"), tok("þā", "then", ": "),
                tok("Ġewurþe", "let there be (pres. subj. 3sg.)"), tok("lēoht", "light", ", "),
                tok("and", "and"), tok("lēoht", "light"),
                tok("wearþ", "became / was (past 3sg.)"), tok("ġeworht", "made (past part.)", "."),
            ],
        }],
        "words": [
            ["angynne", "beginning (from angynn)", "dat. sg."],
            ["ġesceōp", "created, shaped (past of ġescieppan)", "past 3sg."],
            ["cwæþ", "said, spoke ('quoth', from cweþan)", "past 3sg."],
            ["þā", "then, when", "adv."],
            ["wearþ", "became (past of weorþan)", "past 3sg."],
            ["ġeseah", "saw (past 3sg. of ġesēon)", "past 3sg."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Strong past verbs (vowel change)", "body": "Just like Modern English 'sing → sang', Old English strong verbs change their stem vowel for past tense: ġescieppan → ġesceōp ('shaped/created'), cweþan → cwæþ ('said'), ġesēon → ġeseah ('saw')."},
            {"title": "Subjunctive of command: Ġewurþe!", "body": "The exact same subjunctive verb you learned in the Lord’s Prayer (Ġewurþe þīn willa, 'Thy will be done') appears in Genesis 1:3: Ġewurþe lēoht = 'Let there be light!'"},
        ],
        "practiceTitle": "Practice — Lesson IX",
        "practice": [
            ch(9, 1, "God ġesceōp þæt lēoht on angynne.", "God created the light in the beginning.", [
                "The light created God in the beginning.",
                "God saw the darkness in the beginning.",
                "In the beginning there was no light.",
            ]),
            ch(9, 2, "God ġeseah þæt þæt lēoht gōd wæs.", "God saw that the light was good.", [
                "God said that the darkness was good.",
                "Men saw that the earth was empty.",
                "God divided the earth from heaven.",
            ]),
            ch(9, 3, "Þā cwæþ God: Ġewurþe līf on eorþan.", "Then God said: Let there be life on earth.", [
                "Then God saw life in heaven.",
                "God did not speak on earth.",
                "Life spoke to God in the beginning.",
            ]),
            ch(9, 4, "Hē tōdǣlde þæt lēoht fram þām þēostrum.", "He divided the light from the darkness.", [
                "The darkness divided the light from God.",
                "He called the light darkness.",
                "Light and darkness were not divided.",
            ]),
            ti(9, 5, "In the beginning God created heaven and earth.", ["on", "angynne", "ġesceōp", "God", "heofenan", "and", "eorþan"]),
            ti(9, 6, "Then God said: Let there be light.", ["God", "cwæþ", "þā", "ġewurþe", "lēoht"]),
        ],
    },
    "10": {
        "id": "10",
        "title": "Drihten mē rǣt “The Lord shepherds me”",
        "verses": "Paris Psalter — Psalm 23 (22):1–4",
        "passages": [{
            "ref": "Paris Psalter Psalm 23 (22):1–2, 4",
            "tokens": [
                tok("Drihten", "the Lord (nom. sg.)"), tok("mē", "me (acc. sg.)"),
                tok("rǣt", "guides / shepherds (pres. 3sg.)", ", "),
                tok("ne", "not"), tok("byþ", "shall be (pres. 3sg.)"),
                tok("mē", "to me (dat. sg.)"), tok("nānes", "of no (gen. sg.)"),
                tok("gōdes", "good thing (gen. sg.)"), tok("wan", "lacking", ". "),
                tok("Þēah", "though"), tok("iċ", "I (nom. sg.)"),
                tok("gā", "walk (pres. subj. 1sg.)"), tok("on", "in (+ dat.)"),
                tok("dēaþes", "of death (gen. sg.)"), tok("scēade", "shadow (dat. sg.)", ", "),
                tok("ne", "not"), tok("ondrǣde", "fear (pres. 1sg.)"),
                tok("iċ", "I"), tok("nān", "no"), tok("yfel", "evil (acc. sg.)", "."),
            ],
        }],
        "words": [
            ["Drihten", "Lord (standard OE word for Κύριος / Dominus)", "nom. sg."],
            ["rǣt", "guides, counsels, shepherds (from rǣdan)", "pres. 3sg."],
            ["iċ / mē", "I / me (1st person sg. pronoun)", "nom. / acc.-dat."],
            ["dēaþes", "of death (from dēaþ)", "gen. sg."],
            ["scēade", "shadow, shade (from scēad)", "dat. sg."],
            ["ondrǣde", "I fear, dread (from ondrǣdan)", "pres. 1sg."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Double negatives strengthen negation", "body": "Unlike modern school grammar, Old English uses double negatives naturally for emphasis: ne ondrǣde iċ nān yfel = literally 'not fear I no evil' → 'I fear no evil!'"},
            {"title": "Verb-second after 'ne'", "body": "The negative particle ne always sits right before the verb, pulling the verb ahead of the subject: ne ondrǣde iċ ('I do not fear')."},
        ],
        "practiceTitle": "Practice — Lesson X",
        "practice": [
            ch(10, 1, "Drihten mē ġelǣdde be stillum wæterum.", "The Lord led me beside still waters.", [
                "I led the Lord beside still waters.",
                "Still waters did not comfort me.",
                "The Lord left me in death’s shadow.",
            ]),
            ch(10, 2, "Ne ondrǣde iċ þȳstro, forþām þū eart mid mē.", "I do not fear darkness, for thou art with me.", [
                "I fear darkness because thou art not with me.",
                "Thou dost not fear darkness with me.",
                "Darkness fears the Lord’s name.",
            ]),
            ch(10, 3, "Þīn mildheortness mē fylġeþ ealle dagas.", "Thy mercy follows me all days.", [
                "I follow thy mercy for one day.",
                "My enemies follow thy mercy.",
                "Thy mercy is lacking to me.",
            ]),
            ch(10, 4, "Iċ eardie on Drihtnes hūse.", "I dwell in the Lord’s house.", [
                "The Lord dwells in my shadow.",
                "I do not know the Lord’s house.",
                "Thou preparedst a house for enemies.",
            ]),
            ti(10, 5, "The Lord guides me.", ["Drihten", "mē", "rǣt"]),
            ti(10, 6, "I fear no evil, for thou art with me.", ["ne", "ondrǣde", "iċ", "nān", "yfel", "forþām", "þū", "eart", "mid", "mē"]),
        ],
    },
    "11": {
        "id": "11",
        "title": "God lufode middanġeard “God loved the world”",
        "verses": "West Saxon John 3:16–17",
        "passages": [{
            "ref": "West Saxon John 3:16",
            "tokens": [
                tok("God", "God (nom. sg.)"), tok("lufode", "loved (past 3sg.)"),
                tok("middanġeard", "the world (acc. sg.)"), tok("swā", "so"),
                tok("þæt", "that"), tok("hē", "he"),
                tok("sealde", "gave (past 3sg.)"), tok("his", "his"),
                tok("āncennedan", "only-begotten (acc. sg.)"), tok("Sunu", "Son (acc. sg.)", ", "),
                tok("þæt", "so that"), tok("nān", "no one"), tok("ne", "not"),
                tok("forwurþe", "might perish (pres. subj. 3sg.)"),
                tok("þe", "who"), tok("on", "in (+ acc.)"), tok("hine", "him"),
                tok("ġelȳfþ", "believes (pres. 3sg.)", ", "),
                tok("ac", "but"), tok("hæbbe", "might have (pres. subj. 3sg.)"),
                tok("þæt", "the"), tok("ēċe", "eternal"), tok("līf", "life (acc. sg.)", "."),
            ],
        }],
        "words": [
            ["lufode", "loved (weak past of lufian)", "past 3sg."],
            ["Sunu", "Son", "nom./acc. sg."],
            ["forwurþe", "might perish (subj. of forweorþan)", "pres. subj. 3sg."],
            ["ġelȳfþ", "believes (pres. 3sg. of ġelȳfan)", "pres. 3sg."],
            ["hæbbe", "might have (subj. of habban)", "pres. subj. 3sg."],
            ["ēċe", "eternal, everlasting", "adj."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Weak past verbs (-ode / -de)", "body": "Just like Modern English '-ed', Old English weak verbs add -ode or -de for past tense: lufian → lufode ('loved'), eardian → eardode ('dwelt'), sellan → sealde ('gave')."},
            {"title": "Purpose clauses: þæt + subjunctive", "body": "After þæt ('so that'), Old English uses the subjunctive mood (ending in -e in the singular): þæt nān ne forwurþe, ac hæbbe ēċe līf ('so that none might perish, but have eternal life')."},
        ],
        "practiceTitle": "Practice — Lesson XI",
        "practice": [
            ch(11, 1, "God sende his Sunu þæt middanġeard sȳ ġehǣled.", "God sent his Son so that the world might be saved.", [
                "God sent his Son to judge the world.",
                "The world sent his Son to God.",
                "The Son did not save the world.",
            ]),
            ch(11, 2, "Se þe on þone Sunu ġelȳfþ hæfþ ēċe līf.", "He who believes in the Son has eternal life.", [
                "He who believes in the Son shall perish.",
                "No one believes in the Son of God.",
                "Eternal life was not given to men.",
            ]),
            ch(11, 3, "Menn lufodon þȳstro swīþor þonne þæt lēoht.", "Men loved darkness more than the light.", [
                "Men loved the light more than darkness.",
                "God loved darkness in the world.",
                "The light did not come into the world.",
            ]),
            ch(11, 4, "Ne sende God his Sunu þæt hē dēmde middanġearde.", "God did not send his Son to judge the world.", [
                "God sent his Son to judge all men.",
                "The world judged the Son of God.",
                "God did not love the world.",
            ]),
            ti(11, 5, "God loved the world.", ["God", "lufode", "middanġeard"]),
            ti(11, 6, "He gave his only-begotten Son.", ["hē", "sealde", "his", "āncennedan", "Sunu"]),
        ],
    },
    "12": {
        "id": "12",
        "title": "Ēadiġe synd “Blessed are…” (Unit Review)",
        "verses": "West Saxon Matthew 5:3–9 & Review",
        "passages": [{
            "ref": "West Saxon Matthew 5:7–9",
            "tokens": [
                tok("Ēadiġe", "blessed (nom. pl.)"), tok("synd", "are (pres. 3pl.)"),
                tok("þā", "the (nom. pl.)"), tok("mildheortan", "merciful ones (nom. pl.)", ", "),
                tok("forþām", "for"), tok("hiġ", "they"),
                tok("mildheortnesse", "mercy (acc. sg.)"), tok("beġytaþ", "shall obtain (pres. 3pl.)", ". "),
                tok("Ēadiġe", "blessed"), tok("synd", "are"),
                tok("þā", "the"), tok("clǣnheortan", "pure in heart (nom. pl.)", ", "),
                tok("forþām", "for"), tok("hiġ", "they"),
                tok("God", "God (acc. sg.)"), tok("ġesēoþ", "shall see (pres. 3pl.)", "."),
            ],
        }],
        "words": [
            ["ēadiġe", "blessed, happy (nom. pl. of ēadiġ)", "nom. pl."],
            ["synd", "are (pres. 3pl. of wesan)", "pres. 3pl."],
            ["mildheortan", "the merciful (weak pl. adj.)", "nom. pl."],
            ["clǣnheortan", "the pure in heart (clǣne + heorte)", "nom. pl."],
            ["beġytaþ", "obtain, receive (pres. 3pl.)", "pres. 3pl."],
            ["ġesēoþ", "see / shall see (pres. 3pl. of ġesēon)", "pres. 3pl."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Present plural verbs end in -aþ / -oþ", "body": "All three persons of the Old English present plural share one ending (-aþ / -oþ): wē forġyfaþ ('we forgive'), hiġ beġytaþ ('they obtain'), hiġ ġesēoþ ('they see')."},
            {"title": "Unit 1 Milestone", "body": "You can now read real 1,000-year-old West Saxon Scripture — recognizing nominative, genitive, dative, and accusative endings, strong and weak past verbs, and subjunctives!"},
        ],
        "practiceTitle": "Unit 1 Review — Lesson XII",
        "practice": [
            ch(12, 1, "Ēadiġe synd þā þe on Godes word ġelȳfaþ.", "Blessed are they who believe in God’s Word.", [
                "Blessed are they who do not know God’s Word.",
                "God’s Word is blessed in heaven.",
                "They saw God’s Word in darkness.",
            ]),
            ch(12, 2, "Þā ġesibbsuman bēoþ Godes bearn ġenemnde.", "The peacemakers shall be called children of God.", [
                "The children of God shall not be called merciful.",
                "The peacemakers called God their Father.",
                "The meek shall be called kings of earth.",
            ]),
            ch(12, 3, "Iċ eom weg, and sōþfæstness, and līf.", "I am the way, and the truth, and the life.", [
                "I know the way of truth and light.",
                "Thou art the way in the beginning.",
                "The way of life is in darkness.",
            ]),
            ch(12, 4, "Gōd hyrde sylþ his līf for his scēapum.", "The good shepherd gives his life for his sheep.", [
                "The sheep give their life for the shepherd.",
                "The shepherd flees from his sheep.",
                "The good shepherd does not know his sheep.",
            ]),
            ti(12, 5, "Blessed are the pure in heart, for they shall see God.", ["ēadiġe", "synd", "þā", "clǣnheortan", "forþām", "hiġ", "God", "ġesēoþ"]),
            ti(12, 6, "I am the way, and the truth, and the life.", ["iċ", "eom", "weg", "and", "sōþfæstness", "and", "līf"]),
        ],
    },
}

with open(PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

for lid, lobj in NEW_LESSONS.items():
    data["lessons"][lid] = lobj
    if lid not in data["johnLessons"]:
        data["johnLessons"].append(lid)

data["title"] = "Reading Old English (12 Lessons)"
data["summary"] = "Read 1,000-year-old West Saxon Scripture: the Lord’s Prayer, John 1, Ælfric’s Genesis 1, Psalm 23, John 3:16, and the Beatitudes."

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

total_ex = sum(len(l.get("practice", [])) for l in data["lessons"].values())
print(f"Expanded Old English workbook: {len(data['johnLessons'])} lessons, {total_ex} exercises.")
