#!/usr/bin/env python3
"""Build the Biblical Hebrew (Masoretic / WLC) RTL Language Pack for dev-site.
Outputs:
  data/heb/index.json
  data/heb/lex.json
  data/heb/<Book>/<Ch>.json
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "hebrew")

LEX_RAW = {
    "reshit": ["רֵאשִׁית", "beginning, first", "noun", "Prefix בְּ (be-, 'in') + רֵאשִׁית (reshit, 'beginning')."],
    "bara": ["בָּרָא", "to create (exclusively of God)", "verb", "Qal perfect 3ms; root ב-ר-א."],
    "elohim": ["אֱלֹהִים", "God", "noun", "Majestic plural form taking singular verbs when referring to the God of Israel."],
    "et": ["אֵת", "(direct object marker)", "particle", "Marks a definite direct object in Biblical Hebrew (untranslated in English)."],
    "shamayim": ["שָׁמַיִם", "heavens, sky", "noun", "Dual/plural form; הַשָּׁמַיִם = 'the heavens'."],
    "erets": ["אֶרֶץ", "earth, land, ground", "noun", "וְאֵת הָאָרֶץ = 'and the earth'."],
    "hayah": ["הָיָה", "to be, become, come to pass", "verb", "Root ה-י-ה; הָיְתָה (3fs past) = 'she/it was'."],
    "tohu": ["תֹּהוּ", "formlessness, wasteland", "noun", "Paired with בֹהוּ in the famous rhyme תֹהוּ וָבֹהוּ."],
    "bohu": ["בֹּהוּ", "void, emptiness", "noun", "Occurs only alongside תֹהוּ ('formless and void')."],
    "choshekh": ["חֹשֶׁךְ", "darkness", "noun", "Root ח-שׁ-ךְ."],
    "al": ["עַל", "upon, over, above", "preposition", "Standard Hebrew preposition."],
    "panim": ["פָּנִים", "face, surface, presence", "noun", "Always plural in form; עַל־פְּנֵי = 'upon the face of'."],
    "tehom": ["תְּהוֹם", "deep, abyss, primeval ocean", "noun", "Translated ἄβυσσος (abyss) in the Septuagint."],
    "ruach": ["רוּחַ", "Spirit, wind, breath", "noun", "Feminine noun; רוּחַ אֱלֹהִים = 'Spirit of God'."],
    "rachaph": ["רָחַף", "to hover, brood, flutter", "verb", "Piel participle fem. sg. מְרַחֶפֶת ('hovering')."],
    "mayim": ["מַיִם", "waters, water", "noun", "Always plural/dual in form."],
    "amar": ["אָמַר", "to say, speak", "verb", "וַיֹּאמֶר (wayyiqtol 3ms) = 'and he said'."],
    "or": ["אוֹר", "light", "noun", "יְהִי אוֹר = 'let there be light!'"],
    "raah": ["רָאָה", "to see, behold", "verb", "וַיַּרְא (wayyiqtol 3ms) = 'and he saw'."],
    "ki": ["כִּי", "that, because, for", "conjunction", "Most common Hebrew subordinating conjunction."],
    "tov": ["טוֹב", "good, pleasant, fitting", "adjective", "כִּי־טוֹב = 'that it was good'."],
    "badal": ["בָּדַל", "to separate, divide", "verb", "Hiphil wayyiqtol וַיַּבְדֵּל = 'and he separated'."],
    "beyn": ["בֵּין", "between", "preposition", "Repeated before both items: בֵּין הָאוֹר וּבֵין הַחֹשֶׁךְ."],
    "qara": ["קָרָא", "to call, name, proclaim", "verb", "וַיִּקְרָא = 'and he called'."],
    "yom": ["יוֹם", "day", "noun", "יוֹם אֶחָד = 'day one'."],
    "laylah": ["לַיְלָה", "night", "noun", "וְלַחֹשֶׁךְ קָרָא לָיְלָה = 'and the darkness he called Night'."],
    "erev": ["עֶרֶב", "evening", "noun", "וַיְהִי־עֶרֶב = 'and there was evening'."],
    "boqer": ["בֹּקֶר", "morning", "noun", "וַיְהִי־בֹקֶר = 'and there was morning'."],
    "echad": ["אֶחָד", "one", "numeral", "Also the climactic word of the Shema (Deut 6:4)."],
    # Psalm 23 (LXX Ps 22)
    "mizmor": ["מִזְמוֹר", "psalm, melody", "noun", "מִזְמוֹר לְדָוִד = 'A Psalm of David'."],
    "david": ["דָּוִד", "David", "noun", "King David."],
    "yhwh": ["יְהוָה", "the LORD (YHWH)", "noun", "The divine name (Tetragrammaton), traditionally read Adonai ('Lord')."],
    "raah_shep": ["רָעָה", "to shepherd, tend, pasture", "verb", "Qal participle + 1cs suffix רֹעִי = 'my shepherd'."],
    "lo": ["לֹא", "not, no", "adverb", "Standard Hebrew negation."],
    "chaser": ["חָסֵר", "to lack, want", "verb", "Qal impf. 1cs אֶחְסָר = 'I shall lack'."],
    "deshe": ["דֶּשֶׁא", "green grass, tender pasture", "noun", "בִּנְאוֹת דֶּשֶׁא = 'in pastures of green grass'."],
    "ravats": ["רָבַץ", "to lie down, rest", "verb", "Hiphil impf. יַרְבִּיצֵנִי = 'he makes me lie down'."],
    "menuchah": ["מְנוּחָה", "rest, stillness, quiet", "noun", "מֵי מְנֻחוֹת = 'waters of stillness / quiet waters'."],
    "nahal": ["נָהַל", "to lead gently, guide", "verb", "Piel impf. יְנַהֲלֵנִי = 'he leads me'."],
    "nephesh": ["נֶפֶשׁ", "soul, life, self", "noun", "נַפְשִׁי = 'my soul'."],
    "shuv": ["שׁוּב", "to return, restore", "verb", "Polel impf. יְשׁוֹבֵב = 'he restores'."],
    "nachah": ["נָחָה", "to guide, lead", "verb", "Hiphil impf. יַנְחֵנִי = 'he guides me'."],
    "magal": ["מַעְגָּל", "path, track", "noun", "בְּמַעְגְּלֵי־צֶדֶק = 'in paths of righteousness'."],
    "tsedeq": ["צֶדֶק", "righteousness, justice", "noun", "Root צ-ד-ק."],
    "lemaan": ["לְמַעַן", "for the sake of", "preposition", "לְמַעַן שְׁמוֹ = 'for his name's sake'."],
    "shem": ["שֵׁם", "name", "noun", "שְׁמוֹ = 'his name'."],
    "gam": ["גַּם", "even, also", "adverb", "גַּם כִּי = 'even though'."],
    "halakh": ["הָלַךְ", "to walk, go", "verb", "Qal impf. 1cs אֵלֵךְ = 'I walk'."],
    "gay": ["גַּיְא", "valley, ravine", "noun", "בְּגֵיא צַלְמָוֶת = 'in the valley of deep shadow'."],
    "tsalmavet": ["צַלְמָוֶת", "deep darkness, shadow of death", "noun", "Poetic compound of צֵל ('shadow') + מָוֶת ('death')."],
    "yare": ["יָרֵא", "to fear, stand in awe", "verb", "לֹא־אִירָא = 'I will not fear'."],
    "ra": ["רָע", "evil, harm", "noun", "רָע = 'evil'."],
    "attah": ["אַתָּה", "you (masc. sg.)", "pronoun", "כִּי־אַתָּה עִמָּדִי = 'for you are with me'."],
    "im": ["עִם", "with", "preposition", "עִמָּדִי = 'with me'."],
    "shevet": ["שֵׁבֶט", "rod, staff, tribe", "noun", "שִׁבְטְךָ = 'your rod'."],
    "mishenet": ["מִשְׁעֶנֶת", "staff, support", "noun", "וּמִשְׁעַנְתֶּךָ = 'and your staff'."],
    "nacham": ["נָחַם", "to comfort, console", "verb", "Piel impf. יְנַחֲמֻנִי = 'they comfort me'."],
    "arakh": ["עָרַךְ", "to arrange, set in order, prepare", "verb", "תַּעֲרֹךְ = 'you prepare'."],
    "shulchan": ["שֻׁלְחָן", "table", "noun", "שֻׁלְחָן = 'a table'."],
    "tsarar": ["צָרַר", "enemy, adversary", "noun", "נֶגֶד צֹרְרָי = 'in the presence of my enemies'."],
    "dashan": ["דָּשֵׁן", "to anoint, make fat/rich", "verb", "דִּשַּׁנְתָּ בַשֶּׁמֶן רֹאשִׁי = 'you anoint my head with oil'."],
    "shemen": ["שֶׁמֶן", "oil", "noun", "בַשֶּׁמֶן = 'with oil'."],
    "rosh": ["רֹאשׁ", "head", "noun", "רֹאשִׁי = 'my head'."],
    "kos": ["כּוֹס", "cup", "noun", "כּוֹסִי רְוָיָה = 'my cup overflows'."],
    "revayah": ["רְוָיָה", "overflowing, abundance", "noun", "Root ר-ו-ה ('to be saturated')."],
    "akh": ["אַךְ", "surely, only", "adverb", "Emphatic opening particle."],
    "chesed": ["חֶסֶד", "steadfast love, mercy, covenant faithfulness", "noun", "Core Hebrew word for God's covenant mercy (translated ἔλεος / misericordia)."],
    "radaph": ["רָדַף", "to pursue, follow closely", "verb", "יִרְדְּפוּנִי = 'they shall pursue me'."],
    "kol": ["כֹּל", "all, every", "noun", "כָּל־יְמֵי חַיָּי = 'all the days of my life'."],
    "chayyim": ["חַיִּים", "life", "noun", "Always plural in form; חַיָּי = 'my life'."],
    "yashav": ["יָשַׁב", "to dwell, sit, remain", "verb", "וְשַׁבְתִּי = 'and I shall dwell'."],
    "bayit": ["בַּיִת", "house", "noun", "בְּבֵית־יְהוָה = 'in the house of the LORD'."],
    "orekh": ["אֹרֶךְ", "length", "noun", "לְאֹרֶךְ יָמִים = 'for length of days (forever)'."],
    # Deuteronomy 6:4-5 (The Shema)
    "shama": ["שָׁמַע", "to hear, listen, obey", "verb", "Qal imperative ms שְׁמַע = 'Hear!'"],
    "yisrael": ["יִשְׂרָאֵל", "Israel", "noun", "Name of Jacob and the people of Israel."],
    "ahav": ["אָהַב", "to love", "verb", "וְאָהַבְתָּ = 'and you shall love'."],
    "levav": ["לֵבָב", "heart, mind, inner self", "noun", "בְּכָל־לְבָבְךָ = 'with all your heart'."],
    "meod": ["מְאֹד", "might, strength, very", "noun", "וּבְכָל־מְאֹדֶךָ = 'and with all your might'."],
}

LEX_IDS = {}
LEX_OUT = {}
for idx, (k, v) in enumerate(LEX_RAW.items(), start=1):
    LEX_IDS[k] = idx
    LEX_OUT[str(idx)] = v

def tok(surface, key, morph=""):
    if key not in LEX_IDS:
        raise KeyError(f"Unknown Hebrew lex key: {key}")
    return [surface, LEX_IDS[key], morph]

CHAPTERS = [
    ("Gen", "1", "Genesis 1", "Creation (Bereshit, vv. 1–5)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). Read right-to-left; compare side-by-side with the Greek Septuagint, Latin Vulgate, or Old English!",
     [
        [1, [
            tok("בְּרֵאשִׁית", "reshit", "prep. + noun"), tok("בָּרָא", "bara", "perf. 3ms"),
            tok("אֱלֹהִים", "elohim", "noun"), tok("אֵת", "et", "obj. marker"),
            tok("הַשָּׁמַיִם", "shamayim", "art. + noun"), tok("וְאֵת", "et", "conj. + obj."),
            tok("הָאָרֶץ׃", "erets", "art. + noun"),
        ], "In the beginning God created the heavens and the earth."],
        [2, [
            tok("וְהָאָרֶץ", "erets", "conj. + art. + noun"), tok("הָיְתָה", "hayah", "perf. 3fs"),
            tok("תֹהוּ", "tohu", "noun"), tok("וָבֹהוּ", "bohu", "conj. + noun"),
            tok("וְחֹשֶׁךְ", "choshekh", "conj. + noun"), tok("עַל־פְּנֵי", "panim", "prep. + noun"),
            tok("תְהוֹם", "tehom", "noun"), tok("וְרוּחַ", "ruach", "conj. + noun"),
            tok("אֱלֹהִים", "elohim", "noun"), tok("מְרַחֶפֶת", "rachaph", "part. fs"),
            tok("עַל־פְּנֵי", "panim", "prep. + noun"), tok("הַמָּיִם׃", "mayim", "art. + noun"),
        ], "And the earth was formless and void, and darkness was over the face of the deep, and the Spirit of God was hovering over the face of the waters."],
        [3, [
            tok("וַיֹּאמֶר", "amar", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("יְהִי", "hayah", "jussive 3ms"), tok("אוֹר", "or", "noun"),
            tok("וַיְהִי־אוֹר׃", "or", "wayyiqtol + noun"),
        ], "And God said, “Let there be light,” and there was light."],
        [4, [
            tok("וַיַּרְא", "raah", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("אֶת־הָאוֹר", "or", "obj. + noun"), tok("כִּי־טוֹב", "tov", "conj. + adj."),
            tok("וַיַּבְדֵּל", "badal", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("בֵּין", "beyn", "prep."), tok("הָאוֹר", "or", "art. + noun"),
            tok("וּבֵין", "beyn", "conj. + prep."), tok("הַחֹשֶׁךְ׃", "choshekh", "art. + noun"),
        ], "And God saw the light, that it was good; and God separated between the light and the darkness."],
        [5, [
            tok("וַיִּקְרָא", "qara", "wayyiqtol 3ms"), tok("אֱלֹהִים", "elohim", "noun"),
            tok("לָאוֹר", "or", "prep. + noun"), tok("יוֹם", "yom", "noun"),
            tok("וְלַחֹשֶׁךְ", "choshekh", "conj. + prep. + noun"), tok("קָרָא", "qara", "perf. 3ms"),
            tok("לָיְלָה", "laylah", "noun"), tok("וַיְהִי־עֶרֶב", "erev", "wayyiqtol + noun"),
            tok("וַיְהִי־בֹקֶר", "boqer", "wayyiqtol + noun"), tok("יוֹם", "yom", "noun"),
            tok("אֶחָד׃", "echad", "num."),
        ], "And God called the light Day, and the darkness he called Night. And there was evening and there was morning, one day."],
     ]),

    ("Ps", "22", "Psalm 23 (22)", "The LORD is my Shepherd (Hebrew Ps 23, vv. 1–6)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). Numbered Psalm 23 in Hebrew/English (Psalm 22 in LXX & Vulgate).",
     [
        [1, [
            tok("מִזְמוֹר", "mizmor", "noun"), tok("לְדָוִד", "david", "prep. + name"),
            tok("יְהוָה", "yhwh", "divine name"), tok("רֹעִי", "raah_shep", "part. + 1sg."),
            tok("לֹא", "lo", "neg."), tok("אֶחְסָר׃", "chaser", "impf. 1sg."),
        ], "A Psalm of David. The LORD is my shepherd; I shall not want."],
        [2, [
            tok("בִּנְאוֹת", "deshe", "prep. + noun"), tok("דֶּשֶׁא", "deshe", "noun"),
            tok("יַרְבִּיצֵנִי", "ravats", "impf. 3ms + 1sg."), tok("עַל־מֵי", "mayim", "prep. + noun"),
            tok("מְנֻחוֹת", "menuchah", "noun pl."), tok("יְנַהֲלֵנִי׃", "nahal", "impf. 3ms + 1sg."),
        ], "In green pastures he makes me lie down; beside still waters he leads me."],
        [3, [
            tok("נַפְשִׁי", "nephesh", "noun + 1sg."), tok("יְשׁוֹבֵב", "shuv", "impf. 3ms"),
            tok("יַנְחֵנִי", "nachah", "impf. 3ms + 1sg."), tok("בְמַעְגְּלֵי־צֶדֶק", "tsedeq", "prep. + noun"),
            tok("לְמַעַן", "lemaan", "prep."), tok("שְׁמוֹ׃", "shem", "noun + 3ms"),
        ], "He restores my soul; he leads me in paths of righteousness for his name’s sake."],
        [4, [
            tok("גַּם", "gam", "adv."), tok("כִּי־אֵלֵךְ", "halakh", "conj. + impf. 1sg."),
            tok("בְּגֵיא", "gay", "prep. + noun"), tok("צַלְמָוֶת", "tsalmavet", "noun"),
            tok("לֹא־אִירָא", "yare", "neg. + impf. 1sg."), tok("רָע", "ra", "noun"),
            tok("כִּי־אַתָּה", "attah", "conj. + pron."), tok("עִמָּדִי", "im", "prep. + 1sg."),
            tok("שִׁבְטְךָ", "shevet", "noun + 2ms"), tok("וּמִשְׁעַנְתֶּךָ", "mishenet", "conj. + noun"),
            tok("הֵמָּה", "attah", "pron. 3mp"), tok("יְנַחֲמֻנִי׃", "nacham", "impf. 3mp + 1sg."),
        ], "Even though I walk through the valley of the shadow of death, I will fear no evil, for you are with me; your rod and your staff, they comfort me."],
        [5, [
            tok("תַּעֲרֹךְ", "arakh", "impf. 2ms"), tok("לְפָנַי", "panim", "prep. + noun"),
            tok("שֻׁלְחָן", "shulchan", "noun"), tok("נֶגֶד", "tsarar", "prep."),
            tok("צֹרְרָי", "tsarar", "part. pl. + 1sg."), tok("דִּשַּׁנְתָּ", "dashan", "perf. 2ms"),
            tok("בַשֶּׁמֶן", "shemen", "prep. + noun"), tok("רֹאשִׁי", "rosh", "noun + 1sg."),
            tok("כּוֹסִי", "kos", "noun + 1sg."), tok("רְוָיָה׃", "revayah", "noun"),
        ], "You prepare a table before me in the presence of my enemies; you anoint my head with oil; my cup overflows."],
        [6, [
            tok("אַךְ", "akh", "adv."), tok("טוֹב", "tov", "adj."),
            tok("וָחֶסֶד", "chesed", "conj. + noun"), tok("יִרְדְּפוּנִי", "radaph", "impf. 3mp + 1sg."),
            tok("כָּל־יְמֵי", "yom", "noun pl."), tok("חַיָּי", "chayyim", "noun + 1sg."),
            tok("וְשַׁבְתִּי", "yashav", "perf. 1sg."), tok("בְּבֵית־יְהוָה", "bayit", "prep. + noun"),
            tok("לְאֹרֶךְ", "orekh", "prep. + noun"), tok("יָמִים׃", "yom", "noun pl."),
        ], "Surely goodness and steadfast love shall follow me all the days of my life, and I shall dwell in the house of the LORD forever."],
     ]),

    ("Deut", "6", "Deuteronomy 6", "The Shema (vv. 4–5)",
     "Biblical Hebrew: Westminster Leningrad Codex (public domain). The Shema — Israel’s central confession of faith.",
     [
        [4, [
            tok("שְׁמַע", "shama", "impv. 2ms"), tok("יִשְׂרָאֵל", "yisrael", "name"),
            tok("יְהוָה", "yhwh", "divine name"), tok("אֱלֹהֵינוּ", "elohim", "noun + 1pl."),
            tok("יְהוָה", "yhwh", "divine name"), tok("אֶחָד׃", "echad", "num."),
        ], "Hear, O Israel: the LORD our God, the LORD is one."],
        [5, [
            tok("וְאָהַבְתָּ", "ahav", "weqatal 2ms"), tok("אֵת", "et", "obj. marker"),
            tok("יְהוָה", "yhwh", "divine name"), tok("אֱלֹהֶיךָ", "elohim", "noun + 2ms"),
            tok("בְּכָל־לְבָבְךָ", "levav", "prep. + noun"), tok("וּבְכָל־נַפְשְׁךָ", "nephesh", "conj. + prep. + noun"),
            tok("וּבְכָל־מְאֹדֶךָ׃", "meod", "conj. + prep. + noun"),
        ], "And you shall love the LORD your God with all your heart, and with all your soul, and with all your might."],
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
    json.dump({"lang": "heb", "name": "Biblical Hebrew", "dir": "rtl", "chapters": index_items}, f, ensure_ascii=False, indent=2)

print(f"Built Biblical Hebrew RTL pack: {len(CHAPTERS)} chapters, {len(LEX_OUT)} lemmas, {total_words} tagged words (100% coverage).")
