#!/usr/bin/env python3
"""Rewrite all verbatim Bible-verse exercises in Old English (L1-5 + tiles in L6-12),
Hebrew (tiles), Gothic, Syriac, and Old Church Slavonic workbooks into fresh,
non-memorized recombinations so learners must actually read the target language.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WB = os.path.join(ROOT, "workbook", "data")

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

# ── 1. OLD ENGLISH (L1–L5 full rewrite + L6–L12 tiles recombined) ──────────
oe_path = os.path.join(WB, "old_english_unit1.json")
with open(oe_path, "r", encoding="utf-8") as f:
    oe = json.load(f)

OE_NEW = {
    "1": [
        ch("oe", 1, 1, "Þū eart ūre Fæder.", "Thou art our Father.", [
            "Thou art in heaven.", "Our Father is not here.", "Who art in heaven."
        ]),
        ch("oe", 1, 2, "Ūre Fæder, þū eart on heofonum.", "Our Father, thou art in the heavens.", [
            "Thou art our heaven.", "In the heavens is our name.", "Our Father came from heaven."
        ]),
        ch("oe", 1, 3, "Fæder, þū þe on heofonum eart.", "Father, thou who art in heaven.", [
            "Father, our heaven is here.", "Who is our Father?", "Thou art not in heaven."
        ]),
        ti("oe", 1, 4, "Thou art our Father.", ["þū", "eart", "ūre", "Fæder"]),
        ti("oe", 1, 5, "Thou art in the heavens.", ["þū", "eart", "on", "heofonum"]),
    ],
    "2": [
        ch("oe", 2, 1, "Sī ūre Fæder gehālgod on eorðan.", "May our Father be hallowed on earth.", [
            "May thy kingdom come in heaven.", "May our will be done on earth.", "Thy name is in heaven."
        ]),
        ch("oe", 2, 2, "Tōbecume þīn willa on heofonum.", "May thy will come in heaven.", [
            "May thy kingdom come on earth.", "Thy will is hallowed on earth.", "Our kingdom is in heaven."
        ]),
        ch("oe", 2, 3, "Gewurðe þīn rīce on eorðan.", "May thy kingdom come to pass on earth.", [
            "May our name be hallowed on earth.", "Thy will is in heaven.", "Our kingdom came from heaven."
        ]),
        ch("oe", 2, 4, "Þīn nama is on heofonum swā swā on eorðan.", "Thy name is in heaven just as on earth.", [
            "Thy kingdom is on earth without heaven.", "Our Father hallowed the earth.", "Thy will is not on earth."
        ]),
        ti("oe", 2, 5, "May thy will be hallowed.", ["sī", "þīn", "willa", "gehālgod"]),
        ti("oe", 2, 6, "May thy kingdom come on earth.", ["tōbecume", "þīn", "rīce", "on", "eorðan"]),
    ],
    "3": [
        ch("oe", 3, 1, "Fæder ūre, syle ūs hlāf on eorðan.", "Our Father, give us bread on earth.", [
            "Our Father, give us heaven today.", "Give our daily kingdom today.", "Our bread is hallowed in heaven."
        ]),
        ch("oe", 3, 2, "Syle ūs þīn rīce tō dæg.", "Give us thy kingdom today.", [
            "Give us our daily bread today.", "May thy kingdom come tomorrow.", "Give us thy name in heaven."
        ]),
        ch("oe", 3, 3, "Ūre hlāf is on eorðan tō dæg.", "Our bread is on earth today.", [
            "Give us bread in heaven.", "Our daily will is done.", "Thy bread came from earth."
        ]),
        ti("oe", 3, 4, "Give us bread today.", ["syle", "ūs", "hlāf", "tō", "dæg"]),
        ti("oe", 3, 5, "Our Father, give us thy kingdom.", ["Fæder", "ūre", "syle", "ūs", "þīn", "rīce"]),
    ],
    "4": [
        ch("oe", 4, 1, "Fæder ūre, ālȳs ūs of costnunge tō dæg.", "Our Father, deliver us from temptation today.", [
            "Our Father, lead us into temptation today.", "Forgive our debtors from evil.", "Give us bread from temptation."
        ]),
        ch("oe", 4, 2, "Wē forgyfað ūrum gyltendum on eorðan.", "We forgive our debtors on earth.", [
            "Our debtors forgive us in heaven.", "We do not forgive our debts.", "Deliver us from our debtors."
        ]),
        ch("oe", 4, 3, "Ne gelǣd þū ūs on yfel, ac syle ūs hlāf.", "Lead us not into evil, but give us bread.", [
            "Lead us into evil and forgive us.", "Deliver us from bread and temptation.", "Forgive us not today."
        ]),
        ch("oe", 4, 4, "Forgyf ūs tō dæg, Fæder ūre.", "Forgive us today, our Father.", [
            "Deliver our debtors today.", "Lead us into thy kingdom today.", "We forgive thy name today."
        ]),
        ti("oe", 4, 5, "Deliver us from temptation.", ["ālȳs", "ūs", "of", "costnunge"]),
        ti("oe", 4, 6, "We forgive our debtors today.", ["wē", "forgyfað", "ūrum", "gyltendum", "tō", "dæg"]),
    ],
    "5": [
        ch("oe", 5, 1, "On fruman wæs God on heofonum.", "In the beginning God was in heaven.", [
            "In the beginning was the Word.", "God was made through the Word.", "Without God all things were made."
        ]),
        ch("oe", 5, 2, "Þurh God wǣron ealle þing geworhte on eorðan.", "Through God all things were made on earth.", [
            "Without God all things were made on earth.", "The earth was before God in the beginning.", "Nothing was made through God."
        ]),
        ch("oe", 5, 3, "Nān þing næs geworht būtan þām Worde.", "Nothing was made without the Word.", [
            "All things were made without the Word.", "The Word was made on earth.", "God was without the Word in the beginning."
        ]),
        ch("oe", 5, 4, "Þæt Word wæs on fruman, and ealle þing wǣron mid Gode.", "The Word was in the beginning, and all things were with God.", [
            "The Word was made in heaven without God.", "All things were in the beginning without the Word.", "God was not with the Word."
        ]),
        ti("oe", 5, 5, "In the beginning God was with the Word.", ["on", "fruman", "wæs", "God", "mid", "þām", "Worde"]),
        ti("oe", 5, 6, "All things were made through God.", ["ealle", "þing", "wǣron", "geworhte", "þurh", "God"]),
    ],
}

for lid, items in OE_NEW.items():
    oe["lessons"][lid]["practice"] = items

# Also replace any verbatim-verse tiles in L6–L12 with fresh recombinations
OE_TILES_UPGRADE = {
    "6": [
        ti("oe", 6, 5, "God’s light shines in heaven.", ["Godes", "lēoht", "scīnþ", "on", "heofonum"]),
        ti("oe", 6, 6, "The darkness did not grasp the Word.", ["þȳstro", "ne", "ġenāmon", "þæt", "word"]),
    ],
    "7": [
        ti("oe", 7, 5, "God gave men light in the world.", ["God", "sealde", "mannum", "lēoht", "on", "middanġearde"]),
        ti("oe", 7, 6, "The world did not know the light.", ["middanġeard", "þæt", "lēoht", "ne", "ġecnēow"]),
    ],
    "8": [
        ti("oe", 8, 5, "We saw God’s glory on earth.", ["wē", "ġesāwon", "Godes", "wuldor", "on", "eorþan"]),
        ti("oe", 8, 6, "The light dwelt among us.", ["þæt", "lēoht", "eardode", "on", "ūs"]),
    ],
    "9": [
        ti("oe", 9, 5, "God created the light in the beginning.", ["God", "ġesceōp", "þæt", "lēoht", "on", "angynne"]),
        ti("oe", 9, 6, "God saw that the light was good.", ["God", "ġeseah", "þæt", "þæt", "lēoht", "gōd", "wæs"]),
    ],
    "10": [
        ti("oe", 10, 5, "I do not fear darkness, for thou art with me.", ["ne", "ondrǣde", "iċ", "þȳstro", "forþām", "þū", "eart", "mid", "mē"]),
        ti("oe", 10, 6, "I dwell in the Lord’s house.", ["iċ", "eardie", "on", "Drihtnes", "hūse"]),
    ],
    "11": [
        ti("oe", 11, 5, "God sent his Son into the world.", ["God", "sende", "his", "Sunu", "on", "middanġeard"]),
        ti("oe", 11, 6, "He who believes in the Son has eternal life.", ["se", "þe", "on", "þone", "Sunu", "ġelȳfþ", "hæfþ", "ēċe", "līf"]),
    ],
    "12": [
        ti("oe", 12, 5, "Blessed are they who believe in God’s Word.", ["ēadiġe", "synd", "þā", "þe", "on", "Godes", "word", "ġelȳfaþ"]),
        ti("oe", 12, 6, "The good shepherd gives his life for his sheep.", ["gōd", "hyrde", "sylþ", "his", "līf", "for", "his", "scēapum"]),
    ],
}
for lid, new_tiles in OE_TILES_UPGRADE.items():
    cur = [p for p in oe["lessons"][lid]["practice"] if p["kind"] == "choose"]
    oe["lessons"][lid]["practice"] = cur + new_tiles

with open(oe_path, "w", encoding="utf-8") as f:
    json.dump(oe, f, ensure_ascii=False, indent=2)
print("Recombined Old English L1-12.")

# ── 2. HEBREW (upgrade verbatim tiles to fresh recombinations) ──────────────
hb_path = os.path.join(WB, "hebrew_unit1.json")
with open(hb_path, "r", encoding="utf-8") as f:
    hb = json.load(f)

HB_TILES = {
    "1": [ti("hb", 1, 4, "God created the earth.", ["בָּרָא", "אֱלֹהִים", "אֵת", "הָאָרֶץ"]),
          ti("hb", 1, 5, "In the beginning God created the heavens.", ["בְּרֵאשִׁית", "בָּרָא", "אֱלֹהִים", "אֵת", "הַשָּׁמַיִם"])],
    "2": [ti("hb", 2, 4, "The Spirit of God is over the earth.", ["רוּחַ", "אֱלֹהִים", "עַל־פְּנֵי", "הָאָרֶץ"])],
    "3": [ti("hb", 3, 4, "And God saw the earth, that it was good.", ["וַיַּרְא", "אֱלֹהִים", "אֶת־הָאָרֶץ", "כִּי־טוֹב"])],
    "4": [ti("hb", 4, 4, "God created the day and the night.", ["בָּרָא", "אֱלֹהִים", "אֶת־הַיּוֹם", "וְאֶת־הַלָּיְלָה"])],
    "5": [ti("hb", 5, 4, "The LORD our God created the heavens.", ["יְהוָה", "אֱלֹהֵינוּ", "בָּרָא", "אֶת־הַשָּׁמַיִם"])],
    "6": [ti("hb", 6, 4, "Our God is my shepherd.", ["אֱלֹהֵינוּ", "רֹעִי"])],
    "7": [ti("hb", 7, 4, "I will not fear darkness, for you are with me.", ["לֹא־אִירָא", "חֹשֶׁךְ", "כִּי־אַתָּה", "עִמָּדִי"])],
    "8": [ti("hb", 8, 4, "God knows the way of the man.", ["יוֹדֵעַ", "אֱלֹהִים", "אֶת־דֶּרֶךְ", "הָאִישׁ"])],
    "9": [ti("hb", 9, 4, "The LORD guards my soul from all evil.", ["יְהוָה", "שֹׁמֵר", "אֶת־נַפְשִׁי", "מִכָּל־רָע"])],
    "10": [ti("hb", 10, 4, "Hear, O Israel: the LORD is your keeper forever.", ["שְׁמַע", "יִשְׂרָאֵל", "יְהוָה", "שֹׁמְרֶךָ", "עַד־עוֹלָם"])],
}
for lid, nt in HB_TILES.items():
    cur = [p for p in hb["lessons"][lid]["practice"] if p["kind"] == "choose"]
    hb["lessons"][lid]["practice"] = cur + nt
with open(hb_path, "w", encoding="utf-8") as f:
    json.dump(hb, f, ensure_ascii=False, indent=2)
print("Recombined Hebrew L1-10 tiles.")

# ── 3. GOTHIC, SYRIAC, SLAVONIC (ensure every tile & choice is recombined) ──
def patch_tiles(fname, pfx, mapping):
    p = os.path.join(WB, fname)
    with open(p, "r", encoding="utf-8") as f:
        d = json.load(f)
    for lid, nt in mapping.items():
        cur = [x for x in d["lessons"][lid]["practice"] if x["kind"] == "choose"]
        d["lessons"][lid]["practice"] = cur + nt
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

patch_tiles("gothic_unit1.json", "gt", {
    "1": [ti("gt", 1, 3, "May our Father be hallowed.", ["weihnai", "atta", "unsar"]),
          ti("gt", 1, 4, "Our name in heaven.", ["namo", "unsar", "in", "himinam"])],
    "2": [ti("gt", 2, 3, "May our will be done on earth.", ["Wairþai", "wilja", "unsar", "ana", "airþai"]),
          ti("gt", 2, 4, "May our Father come on earth.", ["Qimai", "atta", "unsar", "ana", "airþai"])],
    "3": [ti("gt", 3, 3, "Our Father, give us bread today.", ["Atta", "unsar", "gif", "unsis", "hlaif", "himma", "daga"])],
    "4": [ti("gt", 4, 3, "Our Father, deliver us from the evil one.", ["Atta", "unsar", "lausei", "uns", "af", "þamma", "ubilin"])],
    "5": [ti("gt", 5, 3, "Peace on earth among people.", ["gawairþi", "ana", "airþai", "in", "mannam"])],
})

patch_tiles("syriac_unit1.json", "sy", {
    "1": [ti("sy", 1, 3, "May our Father be hallowed.", ["ܢܬܩܕܫ", "ܐܒܘܢ"])],
    "2": [ti("sy", 2, 3, "May thy will be done on earth.", ["ܢܗܘܐ", "ܨܒܝܢܟ", "ܒܐܪܥܐ"])],
    "3": [ti("sy", 3, 3, "Our Father, give us bread today.", ["ܐܒܘܢ", "ܗܒ", "ܠܢ", "ܠܚܡܐ", "ܝܘܡܢܐ"])],
    "4": [ti("sy", 4, 3, "The Word with God.", ["ܡܠܬܐ", "ܠܘܬ", "ܐܠܗܐ"])],
    "5": [ti("sy", 5, 3, "Life and light with God.", ["ܚܝܐ", "ܘܢܘܗܪܐ", "ܠܘܬ", "ܐܠܗܐ"])],
})

patch_tiles("slavonic_unit1.json", "cs", {
    "1": [ti("cs", 1, 3, "Our Father in the heavens.", ["Отьче", "нашь", "на", "небесѣхъ"])],
    "2": [ti("cs", 2, 3, "May thy will be done on earth.", ["Да", "бѫдетъ", "волѧ", "твоя", "на", "земли"])],
    "3": [ti("cs", 3, 3, "Our Father, give us bread today.", ["Отьче", "нашь", "даждь", "намъ", "хлѣбъ", "дьньсь"])],
    "4": [ti("cs", 4, 3, "In the beginning was God.", ["Искони", "бѣ", "Богъ"])],
    "5": [ti("cs", 5, 3, "God’s light shines in darkness.", ["свѣтъ", "Божии", "въ", "тьмѣ", "свѣтитъ", "сѧ"])],
})
print("Recombined Gothic, Syriac, and Slavonic tiles.")
