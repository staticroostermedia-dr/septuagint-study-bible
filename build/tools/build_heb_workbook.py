#!/usr/bin/env python3
"""Build a 10-lesson Biblical Hebrew Beginner Workbook (workbook/data/hebrew_unit1.json)
modeled on William Rainey Harper's 'Elements of Hebrew by an Inductive Method' (1881, public domain),
covering Genesis 1, Deuteronomy 6 (Shema), Psalm 1, Psalm 23, and Psalm 121 with fresh recombined exercises.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "workbook", "data", "hebrew_unit1.json")

def tok(word, gloss, after=" "):
    return {"word": word, "gloss": gloss, "after": after}

def ch(lid, idx, heb, ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4
    return {
        "id": f"hb{lid}_{idx}",
        "kind": "choose",
        "ref": f"Exercise 1.{idx}",
        "greek": heb,
        "prompt": "Translate into English:",
        "options": opts,
        "answer": ans,
        "yes": f"Yes. {heb} = {ans}",
        "no": f"Check the Hebrew: {heb} = {ans}",
    }

def ti(lid, idx, eng, target):
    disp = " ".join(target)
    return {
        "id": f"hb{lid}_{idx}",
        "kind": "tiles",
        "ref": f"Exercise 2.{idx}",
        "english": f"“{eng}”",
        "prompt": "Build the Hebrew sentence (first word on the left in tile order):",
        "tiles": list(target),
        "target": list(target),
        "yes": f"Yes. {disp}",
        "no": f"Order: {disp}",
    }

LESSONS = {
    "1": {
        "id": "1",
        "title": "בְּרֵאשִׁית בָּרָא אֱלֹהִים “In the beginning God created”",
        "verses": "Genesis 1:1 (Harper, 1881)",
        "passages": [{"ref": "Genesis 1:1", "tokens": [
            tok("בְּרֵאשִׁית", "in the beginning"), tok("בָּרָא", "created (3ms)"),
            tok("אֱלֹהִים", "God"), tok("אֵת", "(direct object marker)"),
            tok("הַשָּׁמַיִם", "the heavens"), tok("וְאֵת", "and (obj. marker)"),
            tok("הָאָרֶץ", "the earth", "׃"),
        ]}],
        "words": [
            ["בְּרֵאשִׁית", "in the beginning (בְּ 'in' + רֵאשִׁית)", "prep. + noun"],
            ["בָּרָא", "he created (Qal perfect 3ms)", "verb"],
            ["אֱלֹהִים", "God", "noun"],
            ["אֵת", "marks a definite direct object (untranslated)", "particle"],
            ["הַשָּׁמַיִם", "the heavens (הַ 'the' + שָׁמַיִם)", "noun"],
            ["הָאָרֶץ", "the earth (הָ 'the' + אֶרֶץ)", "noun"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Right-to-left & vowels (Niqqud)", "body": "Hebrew reads right-to-left. The consonants carry the root meaning (ב-ר-א = 'create'), while the tiny dots and dashes above/below are vowels."},
            {"title": "Attached prefixes: בְּ, הַ, וְ", "body": "Hebrew attaches short words right onto the front of nouns: בְּ = 'in', הַ = 'the', וְ = 'and'. So וְהָאָרֶץ = 'and-the-earth'."},
            {"title": "The object marker אֵת", "body": "Whenever a verb acts on a definite noun ('the heavens'), Hebrew puts אֵת right before it. You don't translate אֵת into English — it just tells you what the direct object is!"},
        ],
        "practiceTitle": "Practice — Lesson I",
        "practice": [
            ch(1, 1, "בָּרָא אֱלֹהִים אֵת הָאָרֶץ", "God created the earth.", ["The earth created God.", "In the beginning was the earth.", "God created the heavens only."]),
            ch(1, 2, "בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם", "In the beginning God created the heavens.", ["In the beginning God created the earth.", "The heavens were in the beginning.", "God was in the heavens."]),
            ch(1, 3, "הַשָּׁמַיִם וְהָאָרֶץ", "the heavens and the earth", ["in the heavens and in the earth", "God and the earth", "in the beginning"]),
            ti(1, 4, "God created the earth.", ["בָּרָא", "אֱלֹהִים", "אֵת", "הָאָרֶץ"]),
            ti(1, 5, "In the beginning God created the heavens.", ["בְּרֵאשִׁית", "בָּרָא", "אֱלֹהִים", "אֵת", "הַשָּׁמַיִם"]),
        ],
    },
    "2": {
        "id": "2",
        "title": "וְרוּחַ אֱלֹהִים “And the Spirit of God”",
        "verses": "Genesis 1:2",
        "passages": [{"ref": "Genesis 1:2", "tokens": [
            tok("וְהָאָרֶץ", "and the earth"), tok("הָיְתָה", "was (fem. sg.)"),
            tok("תֹהוּ", "formless"), tok("וָבֹהוּ", "and void"),
            tok("וְחֹשֶׁךְ", "and darkness"), tok("עַל־פְּנֵי", "over the face of"),
            tok("תְהוֹם", "the deep"), tok("וְרוּחַ", "and the Spirit of"),
            tok("אֱלֹהִים", "God"), tok("מְרַחֶפֶת", "hovering (fem.)"),
            tok("עַל־פְּנֵי", "over the face of"), tok("הַמָּיִם", "the waters", "׃"),
        ]}],
        "words": [
            ["הָיְתָה", "was (feminine sg. past of הָיָה)", "verb"],
            ["חֹשֶׁךְ", "darkness", "noun"],
            ["עַל־פְּנֵי", "over the face/surface of", "prep. phrase"],
            ["רוּחַ", "Spirit, wind, breath (fem.)", "noun"],
            ["הַמָּיִם", "the waters", "noun"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Construct chains ('of')", "body": "Hebrew has no separate word for 'of'. Instead, two nouns sit side-by-side: רוּחַ אֱלֹהִים = 'Spirit [of] God'."},
            {"title": "Grammatical gender", "body": "Both אֶרֶץ ('earth') and רוּחַ ('Spirit/wind') are grammatically feminine in Hebrew, so they take feminine verbs (הָיְתָה, מְרַחֶפֶת)."},
        ],
        "practiceTitle": "Practice — Lesson II",
        "practice": [
            ch(2, 1, "רוּחַ אֱלֹהִים עַל־פְּנֵי הָאָרֶץ", "The Spirit of God is over the face of the earth.", ["Darkness is over the face of the earth.", "The waters are over the heavens.", "God created the Spirit."]),
            ch(2, 2, "חֹשֶׁךְ עַל־פְּנֵי הַמָּיִם", "Darkness over the face of the waters.", ["The Spirit over the face of the deep.", "The earth was over the waters.", "God saw the darkness."]),
            ch(2, 3, "בָּרָא אֱלֹהִים אֵת הַמָּיִם", "God created the waters.", ["The waters were formless.", "God created darkness.", "The Spirit hovered over the earth."]),
            ti(2, 4, "The Spirit of God over the waters.", ["רוּחַ", "אֱלֹהִים", "עַל־פְּנֵי", "הַמָּיִם"]),
        ],
    },
    "3": {
        "id": "3",
        "title": "יְהִי אוֹר “Let there be light”",
        "verses": "Genesis 1:3–4",
        "passages": [{"ref": "Genesis 1:3–4", "tokens": [
            tok("וַיֹּאמֶר", "and he said"), tok("אֱלֹהִים", "God"),
            tok("יְהִי", "let there be"), tok("אוֹר", "light"),
            tok("וַיְהִי־אוֹר", "and there was light", "׃ "),
            tok("וַיַּרְא", "and he saw"), tok("אֱלֹהִים", "God"),
            tok("אֶת־הָאוֹר", "the light"), tok("כִּי־טוֹב", "that it was good", "׃"),
        ]}],
        "words": [
            ["וַיֹּאמֶר", "and he said (narrative past of אָמַר)", "verb"],
            ["יְהִי", "let there be! (jussive of הָיָה)", "verb"],
            ["אוֹר", "light", "noun"],
            ["וַיַּרְא", "and he saw (narrative past of רָאָה)", "verb"],
            ["כִּי־טוֹב", "that [it was] good", "conj. + adj."],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Wayyiqtol (the storytelling verb)", "body": "Hebrew stories chain events together with וַיִּ- ('and he ...'): וַיֹּאמֶר ('and he said'), וַיַּרְא ('and he saw'), וַיְהִי ('and there was')."},
            {"title": "No verb 'is' needed", "body": "Hebrew omits present-tense 'is/was' in short statements: כִּי־טוֹב = literally 'that good' → 'that it was good'."},
        ],
        "practiceTitle": "Practice — Lesson III",
        "practice": [
            ch(3, 1, "וַיַּרְא אֱלֹהִים אֶת־הָאָרֶץ כִּי־טוֹב", "And God saw the earth, that it was good.", ["And God said: Let there be earth.", "And God saw the darkness.", "And the earth was without light."]),
            ch(3, 2, "וַיֹּאמֶר אֱלֹהִים יְהִי אוֹר עַל־פְּנֵי הָאָרֶץ", "And God said: Let there be light over the face of the earth.", ["And God saw darkness over the earth.", "And there was water over the earth.", "And God created the heavens."]),
            ch(3, 3, "הָאוֹר טוֹב", "The light is good.", ["The darkness is good.", "Let there be light.", "God saw the light."]),
            ti(3, 4, "And God said: Let there be light.", ["וַיֹּאמֶר", "אֱלֹהִים", "יְהִי", "אוֹר"]),
        ],
    },
    "4": {
        "id": "4",
        "title": "יוֹם אֶחָד “Day One”",
        "verses": "Genesis 1:5",
        "passages": [{"ref": "Genesis 1:5", "tokens": [
            tok("וַיִּקְרָא", "and he called"), tok("אֱלֹהִים", "God"),
            tok("לָאוֹר", "the light"), tok("יוֹם", "Day"),
            tok("וְלַחֹשֶׁךְ", "and the darkness"), tok("קָרָא", "he called"),
            tok("לָיְלָה", "Night"), tok("וַיְהִי־עֶרֶב", "and there was evening"),
            tok("וַיְהִי־בֹקֶר", "and there was morning"), tok("יוֹם", "day"),
            tok("אֶחָד", "one", "׃"),
        ]}],
        "words": [
            ["וַיִּקְרָא", "and he called / named (from קָרָא)", "verb"],
            ["יוֹם", "day", "noun"],
            ["לָיְלָה", "night", "noun"],
            ["עֶרֶב", "evening", "noun"],
            ["בֹּקֶר", "morning", "noun"],
            ["אֶחָד", "one", "numeral"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Preposition לְ ('to / for')", "body": "Just like בְּ ('in'), לְ attaches to the front of a noun: לָאוֹר = 'to the light' (the object of 'called')."},
        ],
        "practiceTitle": "Practice — Lesson IV",
        "practice": [
            ch(4, 1, "וַיַּרְא אֱלֹהִים אֶת־הַיּוֹם כִּי־טוֹב", "And God saw the day, that it was good.", ["And God called the day Night.", "And there was evening and morning.", "And God saw the night."]),
            ch(4, 2, "וַיְהִי־בֹקֶר וַיְהִי־אוֹר", "And there was morning, and there was light.", ["And there was evening, and there was darkness.", "And God called the light Morning.", "Day one was darkness."]),
            ch(4, 3, "בָּרָא אֱלֹהִים אֶת־הַיּוֹם וְאֶת־הַלָּיְלָה", "God created the day and the night.", ["God separated the heavens and the earth.", "Day and night were formless.", "God called the earth Day."]),
            ti(4, 4, "And there was evening and there was morning, day one.", ["וַיְהִי־עֶרֶב", "וַיְהִי־בֹקֶר", "יוֹם", "אֶחָד"]),
        ],
    },
    "5": {
        "id": "5",
        "title": "שְׁמַע יִשְׂרָאֵל “Hear, O Israel” (The Shema)",
        "verses": "Deuteronomy 6:4–5",
        "passages": [{"ref": "Deuteronomy 6:4–5", "tokens": [
            tok("שְׁמַע", "Hear! (impv.)"), tok("יִשְׂרָאֵל", "O Israel"),
            tok("יְהוָה", "the LORD"), tok("אֱלֹהֵינוּ", "our God"),
            tok("יְהוָה", "the LORD"), tok("אֶחָד", "is one", "׃ "),
            tok("וְאָהַבְתָּ", "and you shall love"), tok("אֵת", "(obj.)"),
            tok("יְהוָה", "the LORD"), tok("אֱלֹהֶיךָ", "your God", "׃"),
        ]}],
        "words": [
            ["שְׁמַע", "Hear! Listen! (impv. of שָׁמַע)", "verb"],
            ["יִשְׂרָאֵל", "Israel", "noun"],
            ["יְהוָה", "the LORD (traditionally read Adonai)", "divine name"],
            ["אֱלֹהֵינוּ", "our God (-נוּ = 'our')", "noun"],
            ["אֱלֹהֶיךָ", "your God (-ךָ = 'your')", "noun"],
            ["וְאָהַבְתָּ", "and you shall love (from אָהַב)", "verb"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Possessive suffixes", "body": "Hebrew attaches 'my / your / our' to the END of nouns: אֱלֹהֵינוּ ('our God'), אֱלֹהֶיךָ ('your God'), שְׁמוֹ ('his name')."},
        ],
        "practiceTitle": "Practice — Lesson V",
        "practice": [
            ch(5, 1, "יְהוָה אֱלֹהֵינוּ בָּרָא אֶת־הַשָּׁמַיִם", "The LORD our God created the heavens.", ["The LORD your God created the light.", "Hear, O Israel, the heavens are one.", "You shall love the heavens."]),
            ch(5, 2, "שְׁמַע יִשְׂרָאֵל יְהוָה אֱלֹהֶיךָ טוֹב", "Hear, O Israel: the LORD your God is good.", ["Hear, O Israel: the LORD is one.", "And you shall love the LORD our God.", "The LORD created Israel."]),
            ch(5, 3, "וְאָהַבְתָּ אֵת יְהוָה אֱלֹהֵינוּ", "And you shall love the LORD our God.", ["And God loved Israel.", "Hear the LORD our God.", "Our God is one."]),
            ti(5, 4, "Hear, O Israel: the LORD our God, the LORD is one.", ["שְׁמַע", "יִשְׂרָאֵל", "יְהוָה", "אֱלֹהֵינוּ", "יְהוָה", "אֶחָד"]),
        ],
    },
    "6": {
        "id": "6",
        "title": "יְהוָה רֹעִי “The LORD is my Shepherd”",
        "verses": "Psalm 23:1–3",
        "passages": [{"ref": "Psalm 23:1, 3", "tokens": [
            tok("יְהוָה", "the LORD"), tok("רֹעִי", "is my shepherd"),
            tok("לֹא", "not"), tok("אֶחְסָר", "I shall lack", "׃ "),
            tok("נַפְשִׁי", "my soul"), tok("יְשׁוֹבֵב", "he restores"),
            tok("לְמַעַן", "for the sake of"), tok("שְׁמוֹ", "his name", "׃"),
        ]}],
        "words": [
            ["רֹעִי", "my shepherd (-ִי = 'my')", "participle"],
            ["לֹא", "not, no", "adverb"],
            ["אֶחְסָר", "I shall lack (impf. 1sg.)", "verb"],
            ["נַפְשִׁי", "my soul / life (נֶפֶשׁ + 'my')", "noun"],
            ["שְׁמוֹ", "his name (שֵׁם + 'his')", "noun"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "First-person suffix -ִי ('my')", "body": "Adding -ִי (ee) to the end of a noun means 'my': רֹעִי ('my shepherd'), נַפְשִׁי ('my soul'), עֶזְרִי ('my help')."},
        ],
        "practiceTitle": "Practice — Lesson VI",
        "practice": [
            ch(6, 1, "אֱלֹהֵינוּ רֹעִי וְטוֹב שְׁמוֹ", "Our God is my shepherd, and good is his name.", ["I shall lack his name.", "My soul is not with God.", "God called my name."]),
            ch(6, 2, "יְהוָה לֹא יִשְׁכַּח אֶת־נַפְשִׁי", "The LORD will not forget my soul.", ["The LORD restores my soul.", "My soul is in darkness.", "Hear my name, O LORD."]),
            ch(6, 3, "בָּרָא יְהוָה אֶת־נַפְשִׁי", "The LORD created my soul.", ["My soul created light.", "The LORD is not my shepherd.", "For his name's sake."]),
            ti(6, 4, "The LORD is my shepherd; I shall not want.", ["יְהוָה", "רֹעִי", "לֹא", "אֶחְסָר"]),
        ],
    },
    "7": {
        "id": "7",
        "title": "טוֹב וָחֶסֶד “Goodness and Steadfast Love”",
        "verses": "Psalm 23:4, 6",
        "passages": [{"ref": "Psalm 23:4, 6", "tokens": [
            tok("לֹא־אִירָא", "I will not fear"), tok("רָע", "evil"),
            tok("כִּי־אַתָּה", "for you"), tok("עִמָּדִי", "are with me", "׃ "),
            tok("אַךְ", "surely"), tok("טוֹב", "goodness"),
            tok("וָחֶסֶד", "and steadfast love"), tok("יִרְדְּפוּנִי", "shall follow me"),
            tok("כָּל־יְמֵי", "all the days of"), tok("חַיָּי", "my life", "׃"),
        ]}],
        "words": [
            ["לֹא־אִירָא", "I will not fear (from יָרֵא)", "verb"],
            ["רָע", "evil, harm", "noun"],
            ["אַתָּה", "you (masc. sg.)", "pronoun"],
            ["עִמָּדִי", "with me", "prep."],
            ["חֶסֶד", "steadfast love, covenant mercy", "noun"],
            ["כָּל־יְמֵי", "all the days of", "phrase"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "חֶסֶד (Chesed — covenant faithfulness)", "body": "One of the richest words in Biblical Hebrew, חֶסֶד combines loyalty, mercy, and steadfast covenant love — translated ἔλεος in Greek and misericordia in Latin."},
        ],
        "practiceTitle": "Practice — Lesson VII",
        "practice": [
            ch(7, 1, "אַתָּה אֱלֹהֵינוּ וְטוֹב חֶסְדְּךָ", "You are our God, and good is your steadfast love.", ["I fear evil all my days.", "You are not with me.", "Evil follows me all my days."]),
            ch(7, 2, "לֹא־אִירָא חֹשֶׁךְ כִּי־אַתָּה עִמָּדִי", "I will not fear darkness, for you are with me.", ["I fear darkness because it is night.", "You are in darkness with me.", "Goodness and mercy are not with me."]),
            ch(7, 3, "יְהוָה עִמָּדִי כָּל־יְמֵי חַיָּי", "The LORD is with me all the days of my life.", ["I dwell in darkness all my days.", "The LORD called the day good.", "All my days are evening."]),
            ti(7, 4, "I will not fear evil, for you are with me.", ["לֹא־אִירָא", "רָע", "כִּי־אַתָּה", "עִמָּדִי"]),
        ],
    },
    "8": {
        "id": "8",
        "title": "אַשְׁרֵי הָאִישׁ “Blessed is the Man”",
        "verses": "Psalm 1:1–2, 6",
        "passages": [{"ref": "Psalm 1:1–2, 6", "tokens": [
            tok("אַשְׁרֵי", "blessed is"), tok("הָאִישׁ", "the man"),
            tok("בְּתוֹרַת", "in the Torah of"), tok("יְהוָה", "the LORD"),
            tok("חֶפְצוֹ", "his delight", "׃ "),
            tok("כִּי־יוֹדֵעַ", "for knows"), tok("יְהוָה", "the LORD"),
            tok("דֶּרֶךְ", "the way of"), tok("צַדִּיקִים", "the righteous", "׃"),
        ]}],
        "words": [
            ["אַשְׁרֵי", "blessed, happy is", "noun"],
            ["הָאִישׁ", "the man", "noun"],
            ["תּוֹרָה", "Torah, instruction, law", "noun"],
            ["דֶּרֶךְ", "way, path", "noun"],
            ["צַדִּיקִים", "righteous ones (-ִים = masc. pl.)", "adj. pl."],
            ["יוֹדֵעַ", "knows (participle of יָדַע)", "verb"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Masculine plural -ִים (-im)", "body": "Hebrew masculine plural nouns and adjectives end in -ִים (-im): צַדִּיקִים ('righteous ones'), רְשָׁעִים ('wicked ones'), יָמִים ('days')."},
        ],
        "practiceTitle": "Practice — Lesson VIII",
        "practice": [
            ch(8, 1, "טוֹבָה תּוֹרַת יְהוָה", "The Torah (instruction) of the LORD is good.", ["The way of the wicked is good.", "The LORD does not know the way.", "Blessed is the night."]),
            ch(8, 2, "יוֹדֵעַ אֱלֹהִים אֶת־דֶּרֶךְ הָאִישׁ", "God knows the way of the man.", ["The man knows the heavens.", "God created the wicked.", "The righteous walk in darkness."]),
            ch(8, 3, "אַשְׁרֵי הַצַּדִּיקִים כִּי־יְהוָה עִמָּם", "Blessed are the righteous, for the LORD is with them.", ["Blessed are the wicked.", "The LORD is not with the righteous.", "The way of the righteous will perish."]),
            ti(8, 4, "For the LORD knows the way of the righteous.", ["כִּי־יוֹדֵעַ", "יְהוָה", "דֶּרֶךְ", "צַדִּיקִים"]),
        ],
    },
    "9": {
        "id": "9",
        "title": "יְהוָה שֹׁמְרֶךָ “The LORD is Your Keeper”",
        "verses": "Psalm 121:1–2, 7–8",
        "passages": [{"ref": "Psalm 121:2, 7", "tokens": [
            tok("עֶזְרִי", "my help"), tok("מֵעִם", "is from"),
            tok("יְהוָה", "the LORD"), tok("עֹשֵׂה", "maker of"),
            tok("שָׁמַיִם", "heaven"), tok("וָאָרֶץ", "and earth", "׃ "),
            tok("יְהוָה", "the LORD"), tok("יִשְׁמָרְךָ", "will keep you"),
            tok("מִכָּל־רָע", "from all evil", "׃"),
        ]}],
        "words": [
            ["עֶזְרִי", "my help (from עֵזֶר)", "noun"],
            ["עֹשֵׂה", "maker of (participle of עָשָׂה)", "verb"],
            ["שָׁמַר", "to keep, guard, watch over", "verb"],
            ["מִכָּל־רָע", "from all evil (מִן 'from' + כֹּל 'all')", "phrase"],
            ["עוֹלָם", "forever, eternity", "noun"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Preposition מִן ('from')", "body": "מִן ('from') shortens to מִ- on the front of a noun: מִכָּל־רָע = 'from all evil', מֵעִם = 'from with'."},
        ],
        "practiceTitle": "Practice — Lesson IX",
        "practice": [
            ch(9, 1, "יְהוָה שֹׁמֵר אֶת־נַפְשִׁי מִכָּל־רָע", "The LORD guards my soul from all evil.", ["My soul guards the heavens.", "Evil comes from the hills.", "The LORD sleeps at night."]),
            ch(9, 2, "אֱלֹהֵינוּ עֹשֵׂה אוֹר וְחֹשֶׁךְ", "Our God is the maker of light and darkness.", ["Our help is from the hills.", "Light and darkness are eternal.", "Our God does not keep Israel."]),
            ch(9, 3, "עֶזְרִי מֵעִם אֱלֹהֵי יִשְׂרָאֵל", "My help is from the God of Israel.", ["Israel is my help.", "I lift my eyes to the sea.", "The sun strikes Israel."]),
            ti(9, 4, "My help is from the LORD, maker of heaven and earth.", ["עֶזְרִי", "מֵעִם", "יְהוָה", "עֹשֵׂה", "שָׁמַיִם", "וָאָרֶץ"]),
        ],
    },
    "10": {
        "id": "10",
        "title": "Unit 1 Review — Bereshit to Psalms",
        "verses": "Genesis 1, Deuteronomy 6 & Psalms 1, 23, 121",
        "passages": [{"ref": "Review", "tokens": [
            tok("בְּרֵאשִׁית", "in the beginning"), tok("בָּרָא", "created"),
            tok("אֱלֹהִים", "God"), tok("אֵת", "(obj.)"),
            tok("הַשָּׁמַיִם", "the heavens"), tok("וְאֵת", "and"),
            tok("הָאָרֶץ", "the earth", "׃ "),
            tok("יְהוָה", "the LORD"), tok("אֱלֹהֵינוּ", "our God"),
            tok("יְהוָה", "the LORD"), tok("אֶחָד", "is one", "׃"),
        ]}],
        "words": [
            ["בְּ / לְ / מִן", "in / to / from (attached prefixes)", "prepositions"],
            ["הַ / וְ", "the / and (attached prefixes)", "prefixes"],
            ["-ִי / -ךָ / -נוּ", "my / your / our (possessive suffixes)", "suffixes"],
            ["-ִים", "masculine plural ending", "plural"],
        ],
        "chartExtra": [],
        "rules": [
            {"title": "Hebrew Unit 1 Milestone!", "body": "You can now read and parse real vocalized Biblical Hebrew — prefixes (בְּ, לְ, הַ, וְ), possessive suffixes (-ִי, -ךָ, -נוּ), construct chains, and narrative verbs!"},
        ],
        "practiceTitle": "Unit 1 Review — Lesson X",
        "practice": [
            ch(10, 1, "בְּרֵאשִׁית הָיָה אוֹר וְרוּחַ אֱלֹהִים עַל־הַמָּיִם", "In the beginning there was light, and the Spirit of God was over the waters.", ["In the beginning there was no water.", "The waters created light.", "The Spirit of God slept."]),
            ch(10, 2, "שְׁמַע יִשְׂרָאֵל יְהוָה שֹׁמְרֶךָ עַד־עוֹלָם", "Hear, O Israel: the LORD is your keeper forever.", ["Hear, O Israel: the earth is one.", "Israel keeps the heavens forever.", "The LORD is not your keeper."]),
            ch(10, 3, "אַשְׁרֵי הָאִישׁ אֲשֶׁר יְהוָה רֹעוֹ", "Blessed is the man whose shepherd is the LORD.", ["Blessed is the wicked man.", "The LORD does not know the man.", "My soul fears evil."]),
            ti(10, 4, "The LORD will keep your soul from all evil.", ["יְהוָה", "יִשְׁמֹר", "אֶת־נַפְשֶׁךָ", "מִכָּל־רָע"]),
        ],
    },
}

data = {
    "version": 1,
    "lang": "heb",
    "langLabel": "Biblical Hebrew",
    "storageKey": "gallicantus-hebrew-u1",
    "title": "Reading Biblical Hebrew (10 Lessons)",
    "summary": "An inductive introduction to Biblical Hebrew (Harper, 1881): Genesis 1, the Shema, and Psalms 1, 23, and 121.",
    "lessonSteps": ["Read", "Words", "Rules", "Practice"],
    "eimiSteps": ["Chart"],
    "lessonQuiz": "Practice",
    "eimiQuiz": "Chart",
    "johnLessons": [str(i) for i in range(1, 11)],
    "unitMap": [],
    "standingCharts": [],
    "standingChartTables": {},
    "glossParse": {},
    "lessons": LESSONS,
    "eimi": {"title": "Hebrew Prefixes & Suffixes", "rows": []},
    "sources": ["Westminster Leningrad Codex (public domain)", "William Rainey Harper, Elements of Hebrew by an Inductive Method (1881, public domain)"],
}

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

total_ex = sum(len(l["practice"]) for l in LESSONS.values())
print(f"Built Biblical Hebrew workbook: {len(LESSONS)} lessons, {total_ex} exercises.")
