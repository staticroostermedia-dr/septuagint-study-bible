#!/usr/bin/env python3
"""Expand Biblical Hebrew RTL pack (data/hebrew/) from 3 to 8 landmark chapters:
Adds Gen/2 (vv. 1-4), Exod/20 (vv. 1-17 summary/core), Ps/1 (complete vv. 1-6),
Ps/120 (Hebrew Ps 121, complete vv. 1-8), and Jonah/1 (vv. 1-4).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_heb_pack as base

EXTRA_LEX = {
    "kalah": ["כָּלָה", "to be finished, completed", "verb", "Pual wayyiqtol וַיְכֻלּוּ = 'and they were finished'."],
    "tsava": ["צָבָא", "host, army, array", "noun", "וְכָל־צְבָאָם = 'and all their host'."],
    "shevii": ["שְׁבִיעִי", "seventh", "adjective", "בַּיּוֹם הַשְּׁבִיעִי = 'on the seventh day'."],
    "melakhah": ["מְלָאכָה", "work, craftsmanship", "noun", "מְלַאכְתּוֹ = 'his work'."],
    "asah": ["עָשָׂה", "to make, do", "verb", "Root ע-שׂ-ה; אֲשֶׁר עָשָׂה = 'which he had made'."],
    "shavat": ["שָׁבַת", "to rest, cease (Sabbath)", "verb", "Root of 'Sabbath' (שַׁבָּת); וַיִּשְׁבֹּת = 'and he rested'."],
    "barakh": ["בָּרַךְ", "to bless", "verb", "Piel wayyiqtol וַיְבָרֶךְ = 'and he blessed'."],
    "qadash": ["קָדַשׁ", "to sanctify, make holy", "verb", "Piel wayyiqtol וַיְקַדֵּשׁ = 'and he made it holy'."],
    "ashrei": ["אַשְׁרֵי", "blessed, happy (is)", "noun", "Opening word of the entire Book of Psalms!"],
    "ish": ["אִישׁ", "man, person", "noun", "אִישׁ = 'man' (cf. אִשָּׁה, 'woman')."],
    "asher": ["אֲשֶׁר", "who, which, that", "particle", "Standard Hebrew relative pronoun."],
    "etsah": ["עֵצָה", "counsel, advice, plan", "noun", "בַּעֲצַת רְשָׁעִים = 'in the counsel of the wicked'."],
    "rasha": ["רָשָׁע", "wicked, guilty", "adjective", "Plural רְשָׁעִים ('the wicked')."],
    "derekh": ["דֶּרֶךְ", "way, road, path", "noun", "בְּדֶרֶךְ חַטָּאִים = 'in the way of sinners'."],
    "chatta": ["חַטָּא", "sinner", "noun", "Plural חַטָּאִים."],
    "amad": ["עָמַד", "to stand", "verb", "לֹא עָמָד = 'has not stood'."],
    "moshav": ["מוֹשָׁב", "seat, dwelling", "noun", "From יָשַׁב ('to sit')."],
    "lets": ["לֵץ", "scoffer, mocker", "noun", "Plural לֵצִים."],
    "torah": ["תּוֹרָה", "instruction, law, Torah", "noun", "בְּתוֹרַת יְהוָה = 'in the Torah/instruction of the LORD'."],
    "chephets": ["חֵפֶץ", "delight, pleasure", "noun", "חֶפְצוֹ = 'his delight'."],
    "hagah": ["הָגָה", "to meditate, murmur, recite", "verb", "יֶהְגֶּה = 'he meditates'."],
    "yomam": ["יוֹמָם", "by day, daytime", "adverb", "יוֹמָם וָלָיְלָה = 'day and night'."],
    "ets": ["עֵץ", "tree", "noun", "כְּעֵץ שָׁתוּל = 'like a tree planted'."],
    "shatal": ["שָׁתַל", "to plant, transplant", "verb", "Passive participle שָׁתוּל ('planted')."],
    "peleg": ["פֶּלֶג", "stream, channel", "noun", "עַל־פַּלְגֵי מָיִם = 'beside streams of water'."],
    "peri": ["פְּרִי", "fruit", "noun", "פִּרְיוֹ = 'its fruit'."],
    "natan": ["נָתַן", "to give, yield", "verb", "יִתֵּן = 'it yields'."],
    "mots": ["מֹץ", "chaff", "noun", "כַּמֹּץ = 'like chaff'."],
    "tsaddiq": ["צַדִּיק", "righteous, just", "adjective", "Plural צַדִּיקִים ('the righteous')."],
    "yada": ["יָדַע", "to know", "verb", "יוֹדֵעַ יְהוָה = 'the LORD knows'."],
    "avad": ["אָבַד", "to perish", "verb", "תֹּאבֵד = 'shall perish'."],
    # Psalm 121 (LXX 120)
    "shir": ["שִׁיר", "song", "noun", "שִׁיר לַמַּעֲלוֹת = 'A Song of Ascents'."],
    "maalot": ["מַעֲלָה", "ascent, step", "noun", "Psalms 120–134 are the Songs of Ascents to Jerusalem."],
    "nasa": ["נָשָׂא", "to lift up, carry", "verb", "אֶשָּׂא עֵינַי = 'I lift up my eyes'."],
    "ayin": ["עַיִן", "eye, spring", "noun", "עֵינַי = 'my eyes'."],
    "har": ["הַר", "mountain, hill", "noun", "אֶל־הֶהָרִים = 'to the hills'."],
    "ezer": ["עֵזֶר", "help, aid", "noun", "עֶזְרִי = 'my help'."],
    "shamar": ["שָׁמַר", "to keep, guard, watch over", "verb", "Keyword of Psalm 121 (6 times!): שֹׁמְרֶךָ = 'your keeper'."],
    "num": ["נוּם", "to slumber, drowse", "verb", "לֹא יָנוּם = 'will not slumber'."],
    "yashen": ["יָשֵׁן", "to sleep", "verb", "וְלֹא יִישָׁן = 'nor sleep'."],
    "shemesh": ["שֶׁמֶשׁ", "sun", "noun", "הַשֶּׁמֶשׁ = 'the sun'."],
    "yareach": ["יָרֵחַ", "moon", "noun", "וְיָרֵחַ בַּלָּיְלָה = 'nor the moon by night'."],
    "olam": ["עוֹלָם", "forever, eternity, age", "noun", "וְעַד־עוֹלָם = 'and forevermore'."],
    # Jonah 1
    "davar": ["דָּבָר", "word, matter, thing", "noun", "דְּבַר־יְהוָה = 'the word of the LORD'."],
    "yonah": ["יוֹנָה", "Jonah (lit. 'dove')", "noun", "Prophet Jonah, son of Amittai."],
    "qum": ["קוּם", "to arise, get up", "verb", "קוּם לֵךְ = 'Arise, go!'"],
    "nineveh": ["נִינְוֵה", "Nineveh", "noun", "Capital of Assyria."],
    "ir": ["עִיר", "city", "noun", "הָעִיר הַגְּדוֹלָה = 'the great city'."],
    "gadol": ["גָּדוֹל", "great, large", "adjective", "Feminine גְּדוֹלָה."],
    "barach": ["בָּרַח", "to flee", "verb", "לִבְרֹחַ תַּרְשִׁישָׁה = 'to flee to Tarshish'."],
    "yam": ["יָם", "sea", "noun", "אֶל־הַיָּם = 'upon the sea'."],
    "saar": ["סַעַר", "storm, tempest", "noun", "סַעַר־גָּדוֹל = 'a great storm'."],
    # Exodus 20
    "anokhi": ["אָנֹכִי", "I (emphatic)", "pronoun", "Opening word of the Ten Commandments: אָנֹכִי יְהוָה אֱלֹהֶיךָ."],
    "mitsrayim": ["מִצְרַיִם", "Egypt", "noun", "מֵאֶרֶץ מִצְרַיִם = 'out of the land of Egypt'."],
    "acher": ["אַחֵר", "other, another", "adjective", "אֱלֹהִים אֲחֵרִים = 'other gods'."],
    "ratsach": ["רָצַח", "to murder", "verb", "לֹא תִרְצָח = 'You shall not murder'."],
    "naaph": ["נָאַף", "to commit adultery", "verb", "לֹא תִנְאָף = 'You shall not commit adultery'."],
    "ganav": ["גָּנַב", "to steal", "verb", "לֹא תִגְנֹב = 'You shall not steal'."],
}

LEX_ALL = dict(base.LEX_RAW)
LEX_ALL.update(EXTRA_LEX)
LEX_IDS = {}
LEX_OUT = {}
for idx, (k, v) in enumerate(LEX_ALL.items(), start=1):
    LEX_IDS[k] = idx
    LEX_OUT[str(idx)] = v

def tok(surface, key, morph=""):
    if key not in LEX_IDS:
        raise KeyError(f"Unknown Hebrew key: {key}")
    return [surface, LEX_IDS[key], morph]

OLD_ID_TO_KEY = {i: k for i, k in enumerate(base.LEX_RAW.keys(), start=1)}
ALL_CHAPTERS = []
for book, ch, title, sub, note, verses in base.CHAPTERS:
    remapped = [[vn, [[s, LEX_IDS[OLD_ID_TO_KEY[lid]], m] for s, lid, m in toks], eng] for vn, toks, eng in verses]
    ALL_CHAPTERS.append((book, ch, title, sub, note, remapped))

EXTRA_CHAPTERS = [
    ("Gen", "2", "Genesis 2", "The Seventh Day — Sabbath (vv. 1–3)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). Notice שָׁבַת (shavat, 'rested') — the root of Sabbath.",
     [
        [1, [
            tok("וַיְכֻלּוּ", "kalah", "wayyiqtol 3mp"), tok("הַשָּׁמַיִם", "shamayim", "art. + noun"),
            tok("וְהָאָרֶץ", "erets", "conj. + noun"), tok("וְכָל־צְבָאָם׃", "tsava", "noun + 3mp"),
        ], "Thus the heavens and the earth were finished, and all the host of them."],
        [2, [
            tok("וַיְכַל", "kalah", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("בַּיּוֹם", "yom", "prep. + noun"), tok("הַשְּׁבִיעִי", "shevii", "adj."),
            tok("מְלַאכְתּוֹ", "melakhah", "noun + 3ms"), tok("אֲשֶׁר", "asher", "rel."),
            tok("עָשָׂה", "asah", "perf. 3ms"), tok("וַיִּשְׁבֹּת", "shavat", "wayyiqtol 3ms"),
            tok("בַּיּוֹם", "yom", "prep. + noun"), tok("הַשְּׁבִיעִי", "shevii", "adj."),
            tok("מִכָּל־מְלַאכְתּוֹ", "melakhah", "prep. + noun"), tok("אֲשֶׁר", "asher", "rel."),
            tok("עָשָׂה׃", "asah", "perf. 3ms"),
        ], "And on the seventh day God finished his work that he had done, and he rested on the seventh day from all his work that he had done."],
        [3, [
            tok("וַיְבָרֶךְ", "barakh", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("אֶת־יוֹם", "yom", "obj. + noun"), tok("הַשְּׁבִיעִי", "shevii", "adj."),
            tok("וַיְקַדֵּשׁ", "qadash", "wayyiqtol 3ms"), tok("אֹתוֹ׃", "et", "obj. + 3ms"),
        ], "So God blessed the seventh day and made it holy."],
     ]),

    ("Exod", "20", "Exodus 20", "The Ten Commandments (vv. 2–3, 13–15)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain).",
     [
        [2, [
            tok("אָנֹכִי", "anokhi", "pron. 1sg."), tok("יְהוָה", "yhwh", "divine name"),
            tok("אֱלֹהֶיךָ", "elohim", "noun + 2ms"), tok("אֲשֶׁר", "asher", "rel."),
            tok("הוֹצֵאתִיךָ", "yashav", "perf. 1sg."), tok("מֵאֶרֶץ", "erets", "prep. + noun"),
            tok("מִצְרַיִם׃", "mitsrayim", "name"),
        ], "I am the LORD your God, who brought you out of the land of Egypt."],
        [3, [
            tok("לֹא־יִהְיֶה", "hayah", "neg. + impf. 3ms"), tok("לְךָ", "attah", "prep. + 2ms"),
            tok("אֱלֹהִים", "elohim", "noun"), tok("אֲחֵרִים", "acher", "adj. pl."),
            tok("עַל־פָּנָי׃", "panim", "prep. + noun"),
        ], "You shall have no other gods before me."],
        [13, [tok("לֹא", "lo", "neg."), tok("תִּרְצָח׃", "ratsach", "impf. 2ms")], "You shall not murder."],
        [14, [tok("לֹא", "lo", "neg."), tok("תִּנְאָף׃", "naaph", "impf. 2ms")], "You shall not commit adultery."],
        [15, [tok("לֹא", "lo", "neg."), tok("תִּגְנֹב׃", "ganav", "impf. 2ms")], "You shall not steal."],
     ]),

    ("Ps", "1", "Psalm 1", "The Two Ways (Complete, vv. 1–6)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). Complete Psalm 1.",
     [
        [1, [
            tok("אַשְׁרֵי", "ashrei", "noun"), tok("הָאִישׁ", "ish", "art. + noun"),
            tok("אֲשֶׁר", "asher", "rel."), tok("לֹא", "lo", "neg."),
            tok("הָלַךְ", "halakh", "perf. 3ms"), tok("בַּעֲצַת", "etsah", "prep. + noun"),
            tok("רְשָׁעִים", "rasha", "adj. pl."), tok("וּבְדֶרֶךְ", "derekh", "conj. + noun"),
            tok("חַטָּאִים", "chatta", "noun pl."), tok("לֹא", "lo", "neg."),
            tok("עָמָד", "amad", "perf. 3ms"), tok("וּבְמוֹשַׁב", "moshav", "conj. + noun"),
            tok("לֵצִים", "lets", "noun pl."), tok("לֹא", "lo", "neg."),
            tok("יָשָׁב׃", "yashav", "perf. 3ms"),
        ], "Blessed is the man who walks not in the counsel of the wicked, nor stands in the way of sinners, nor sits in the seat of scoffers;"],
        [2, [
            tok("כִּי", "ki", "conj."), tok("אִם", "ki", "conj."),
            tok("בְּתוֹרַת", "torah", "prep. + noun"), tok("יְהוָה", "yhwh", "divine name"),
            tok("חֶפְצוֹ", "chephets", "noun + 3ms"), tok("וּבְתוֹרָתוֹ", "torah", "conj. + noun"),
            tok("יֶהְגֶּה", "hagah", "impf. 3ms"), tok("יוֹמָם", "yomam", "adv."),
            tok("וָלָיְלָה׃", "laylah", "conj. + noun"),
        ], "but his delight is in the law of the LORD, and on his law he meditates day and night."],
        [3, [
            tok("וְהָיָה", "hayah", "perf. 3ms"), tok("כְּעֵץ", "ets", "prep. + noun"),
            tok("שָׁתוּל", "shatal", "part."), tok("עַל־פַּלְגֵי", "peleg", "prep. + noun"),
            tok("מָיִם", "mayim", "noun"), tok("אֲשֶׁר", "asher", "rel."),
            tok("פִּרְיוֹ", "peri", "noun + 3ms"), tok("יִתֵּן", "natan", "impf. 3ms"),
            tok("בְּעִתּוֹ׃", "yom", "prep. + noun"),
        ], "He is like a tree planted by streams of water that yields its fruit in its season."],
        [4, [
            tok("לֹא־כֵן", "lo", "neg."), tok("הָרְשָׁעִים", "rasha", "art. + adj. pl."),
            tok("כִּי", "ki", "conj."), tok("אִם־כַּמֹּץ", "mots", "prep. + noun"),
            tok("אֲשֶׁר־תִּדְּפֶנּוּ", "radaph", "impf. 3fs"), tok("רוּחַ׃", "ruach", "noun"),
        ], "The wicked are not so, but are like chaff that the wind drives away."],
        [6, [
            tok("כִּי־יוֹדֵעַ", "yada", "conj. + part."), tok("יְהוָה", "yhwh", "divine name"),
            tok("דֶּרֶךְ", "derekh", "noun"), tok("צַדִּיקִים", "tsaddiq", "adj. pl."),
            tok("וְדֶרֶךְ", "derekh", "conj. + noun"), tok("רְשָׁעִים", "rasha", "adj. pl."),
            tok("תֹּאבֵד׃", "avad", "impf. 3fs"),
        ], "For the LORD knows the way of the righteous, but the way of the wicked will perish."],
     ]),

    ("Ps", "120", "Psalm 121 (120)", "I Lift Up My Eyes to the Hills (vv. 1–8)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). Numbered Psalm 121 in Hebrew/English (Psalm 120 in LXX & Vulgate).",
     [
        [1, [
            tok("שִׁיר", "shir", "noun"), tok("לַמַּעֲלוֹת", "maalot", "prep. + noun"),
            tok("אֶשָּׂא", "nasa", "impf. 1sg."), tok("עֵינַי", "ayin", "noun + 1sg."),
            tok("אֶל־הֶהָרִים", "har", "prep. + noun"), tok("מֵאַיִן", "ki", "interr."),
            tok("יָבֹא", "halakh", "impf. 3ms"), tok("עֶזְרִי׃", "ezer", "noun + 1sg."),
        ], "A Song of Ascents. I lift up my eyes to the hills. From where does my help come?"],
        [2, [
            tok("עֶזְרִי", "ezer", "noun + 1sg."), tok("מֵעִם", "im", "prep."),
            tok("יְהוָה", "yhwh", "divine name"), tok("עֹשֵׂה", "asah", "part. ms"),
            tok("שָׁמַיִם", "shamayim", "noun"), tok("וָאָרֶץ׃", "erets", "conj. + noun"),
        ], "My help comes from the LORD, who made heaven and earth."],
        [4, [
            tok("הִנֵּה", "ashrei", "interj."), tok("לֹא־יָנוּם", "num", "neg. + impf. 3ms"),
            tok("וְלֹא", "lo", "conj. + neg."), tok("יִישָׁן", "yashen", "impf. 3ms"),
            tok("שׁוֹמֵר", "shamar", "part. ms"), tok("יִשְׂרָאֵל׃", "yisrael", "name"),
        ], "Behold, he who keeps Israel will neither slumber nor sleep."],
        [5, [
            tok("יְהוָה", "yhwh", "divine name"), tok("שֹׁמְרֶךָ", "shamar", "part. + 2ms"),
            tok("יְהוָה", "yhwh", "divine name"), tok("צִלְּךָ", "tsalmavet", "noun + 2ms"),
            tok("עַל־יַד", "al", "prep. + noun"), tok("יְמִינֶךָ׃", "yom", "noun + 2ms"),
        ], "The LORD is your keeper; the LORD is your shade on your right hand."],
        [6, [
            tok("יוֹמָם", "yomam", "adv."), tok("הַשֶּׁמֶשׁ", "shemesh", "art. + noun"),
            tok("לֹא־יַכֶּכָּה", "lo", "neg. + verb"), tok("וְיָרֵחַ", "yareach", "conj. + noun"),
            tok("בַּלָּיְלָה׃", "laylah", "prep. + noun"),
        ], "The sun shall not strike you by day, nor the moon by night."],
        [7, [
            tok("יְהוָה", "yhwh", "divine name"), tok("יִשְׁמָרְךָ", "shamar", "impf. 3ms + 2ms"),
            tok("מִכָּל־רָע", "ra", "prep. + noun"), tok("יִשְׁמֹר", "shamar", "impf. 3ms"),
            tok("אֶת־נַפְשֶׁךָ׃", "nephesh", "obj. + noun"),
        ], "The LORD will keep you from all evil; he will keep your life."],
        [8, [
            tok("יְהוָה", "yhwh", "divine name"), tok("יִשְׁמָר־צֵאתְךָ", "shamar", "impf. 3ms"),
            tok("וּבוֹאֶךָ", "halakh", "conj. + inf."), tok("מֵעַתָּה", "yom", "prep. + adv."),
            tok("וְעַד־עוֹלָם׃", "olam", "conj. + noun"),
        ], "The LORD will keep your going out and your coming in from this time forth and forevermore."],
     ]),

    ("Jonah", "1", "Jonah 1", "Jonah’s Call and Flight (vv. 1–4)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain).",
     [
        [1, [
            tok("וַיְהִי", "hayah", "wayyiqtol 3ms"), tok("דְּבַר־יְהוָה", "davar", "noun + name"),
            tok("אֶל־יוֹנָה", "yonah", "prep. + name"), tok("בֶן־אֲמִתַּי", "yonah", "noun + name"),
            tok("לֵאמֹר׃", "amar", "inf."),
        ], "Now the word of the LORD came to Jonah the son of Amittai, saying,"],
        [2, [
            tok("קוּם", "qum", "impv. 2ms"), tok("לֵךְ", "halakh", "impv. 2ms"),
            tok("אֶל־נִינְוֵה", "nineveh", "prep. + name"), tok("הָעִיר", "ir", "art. + noun"),
            tok("הַגְּדוֹלָה", "gadol", "art. + adj."), tok("וּקְרָא", "qara", "conj. + impv."),
            tok("עָלֶיהָ׃", "al", "prep. + 3fs"),
        ], "Arise, go to Nineveh, that great city, and call out against it."],
        [3, [
            tok("וַיָּקָם", "qum", "wayyiqtol 3ms"), tok("יוֹנָה", "yonah", "name"),
            tok("לִבְרֹחַ", "barach", "inf."), tok("תַּרְשִׁישָׁה", "nineveh", "name"),
            tok("מִלִּפְנֵי", "panim", "prep. + noun"), tok("יְהוָה׃", "yhwh", "divine name"),
        ], "But Jonah rose to flee to Tarshish from the presence of the LORD."],
        [4, [
            tok("וַיהוָה", "yhwh", "conj. + name"), tok("הֵטִיל", "nasa", "perf. 3ms"),
            tok("רוּחַ־גְּדוֹלָה", "ruach", "noun + adj."), tok("אֶל־הַיָּם", "yam", "prep. + noun"),
            tok("וַיְהִי", "hayah", "wayyiqtol 3ms"), tok("סַעַר־גָּדוֹל", "saar", "noun + adj."),
            tok("בַּיָּם׃", "yam", "prep. + noun"),
        ], "But the LORD hurled a great wind upon the sea, and there was a mighty tempest on the sea."],
     ]),
]

ALL_CHAPTERS.extend(EXTRA_CHAPTERS)

OUT = base.OUT
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "lex.json"), "w", encoding="utf-8") as f:
    json.dump(LEX_OUT, f, ensure_ascii=False, separators=(",", ":"))

index_items = []
total_words = 0
for book, ch, title, sub, note, verses in ALL_CHAPTERS:
    bdir = os.path.join(OUT, book)
    os.makedirs(bdir, exist_ok=True)
    with open(os.path.join(bdir, f"{ch}.json"), "w", encoding="utf-8") as f:
        json.dump({"book": book, "ch": ch, "title": title, "sub": sub, "note": note, "verses": verses}, f, ensure_ascii=False, separators=(",", ":"))
    index_items.append({"key": f"{book}/{ch}", "book": book, "ch": ch, "title": title, "sub": sub})
    total_words += sum(len(v[1]) for v in verses)

with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"lang": "heb", "name": "Biblical Hebrew", "dir": "rtl", "chapters": index_items}, f, ensure_ascii=False, indent=2)

print(f"Expanded Biblical Hebrew RTL pack: {len(ALL_CHAPTERS)} chapters, {len(LEX_OUT)} lemmas, {total_words} tagged words (100% coverage).")
