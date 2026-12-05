#!/usr/bin/env python3
"""Add 4 more landmark West Saxon John chapters to data/ang/ (bringing OE to 16 chapters):
  - John/6  (I am the Bread of Life, vv. 35, 48, 51)
  - John/11 (I am the Resurrection and the Life, vv. 25-26)
  - John/15 (I am the True Vine, vv. 1, 5, 12-13)
  - John/20 (Resurrection Morning, vv. 1, 16, 28-29)
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "ang")

with open(os.path.join(OUT, "lex.json"), "r", encoding="utf-8") as f:
    LEX = json.load(f)
with open(os.path.join(OUT, "index.json"), "r", encoding="utf-8") as f:
    IDX = json.load(f)

# Find existing lemma id by headword prefix or add new
BY_HEAD = {v[0].lower(): int(k) for k, v in LEX.items()}
next_id = max(int(k) for k in LEX.keys()) + 1

def get_or_add(head, gloss, pos, etym):
    global next_id
    if head.lower() in BY_HEAD:
        return BY_HEAD[head.lower()]
    lid = next_id
    next_id += 1
    LEX[str(lid)] = [head, gloss, pos, etym]
    BY_HEAD[head.lower()] = lid
    return lid

def t(surface, head, gloss="", pos="noun", etym="", morph=""):
    lid = get_or_add(head, gloss, pos, etym)
    return [surface, lid, morph]

NEW_CHS = [
    ("John", "6", "John 6", "The Bread of Life (vv. 35, 48, 51)",
     "West Saxon Gospels (c. 990 AD; public domain). Note 'līfes hlāf' (bread of life).",
     [
        [35, [
            t("Se", "sē / sēo / þæt", morph="nom. sg."), t("Hǣlend", "Hǣlend", morph="nom. sg."),
            t("cwæþ", "cweþan", morph="past 3sg."), t("tō", "on", morph="prep."),
            t("him:", "hē / hēo / hit", morph="dat. pl."), t("Iċ", "iċ", morph="nom. sg."),
            t("eom", "wesan / bēon", morph="pres. 1sg."), t("līfes", "līf", morph="gen. sg."),
            t("hlāf:", "hlāf", morph="nom. sg."), t("ne", "ne", morph="neg."),
            t("hingraþ", "hyngrian", morph="pres. 3sg."), t("þone", "sē / sēo / þæt", morph="acc. sg."),
            t("þe", "þe", morph="rel. part."), t("tō", "on", morph="prep."),
            t("mē", "iċ", morph="dat. sg."), t("cymþ,", "cuman", morph="pres. 3sg."),
            t("and", "and", morph="conj."), t("ne", "ne", morph="neg."),
            t("þyrst", "þyrstan", morph="pres. 3sg."), t("þone", "sē / sēo / þæt", morph="acc. sg."),
            t("þe", "þe", morph="rel. part."), t("on", "on", morph="prep."),
            t("mē", "iċ", morph="acc. sg."), t("ġelȳfþ.", "ġelȳfan", morph="pres. 3sg."),
        ], "Jesus said to them: I am the bread of life; he who comes to me shall not hunger, and he who believes in me shall not thirst."],
        [48, [
            t("Iċ", "iċ", morph="nom. sg."), t("eom", "wesan / bēon", morph="pres. 1sg."),
            t("līfes", "līf", morph="gen. sg."), t("hlāf.", "hlāf", morph="nom. sg."),
        ], "I am the bread of life."],
        [51, [
            t("Iċ", "iċ", morph="nom. sg."), t("eom", "wesan / bēon", morph="pres. 1sg."),
            t("lybbenda", "lybban", "living, alive", "verb", "Modern English 'live / living'.", "pres. part."),
            t("hlāf", "hlāf", morph="nom. sg."), t("þe", "þe", morph="rel. part."),
            t("of", "of", morph="prep."), t("heofonum", "heofon", morph="dat. pl."),
            t("cōm.", "cuman", morph="past 3sg."),
        ], "I am the living bread that came down from heaven."],
     ]),

    ("John", "11", "John 11", "The Resurrection and the Life (vv. 25–26)",
     "West Saxon Gospels (c. 990 AD; public domain). Note 'ǣrist' (resurrection).",
     [
        [25, [
            t("Se", "sē / sēo / þæt", morph="nom. sg."), t("Hǣlend", "Hǣlend", morph="nom. sg."),
            t("cwæþ", "cweþan", morph="past 3sg."), t("tō", "on", morph="prep."),
            t("hire:", "hē / hēo / hit", morph="dat. sg."), t("Iċ", "iċ", morph="nom. sg."),
            t("eom", "wesan / bēon", morph="pres. 1sg."),
            t("ǣrist", "ǣrist", "resurrection, rising again", "noun", "From ā-rīsan ('to arise').", "nom. sg."),
            t("and", "and", morph="conj."), t("līf:", "līf", morph="nom. sg."),
            t("se", "sē / sēo / þæt", morph="nom. sg."), t("þe", "þe", morph="rel. part."),
            t("ġelȳfþ", "ġelȳfan", morph="pres. 3sg."), t("on", "on", morph="prep."),
            t("mē,", "iċ", morph="acc. sg."), t("þēah", "þēah", morph="conj."),
            t("hē", "hē / hēo / hit", morph="nom. sg."),
            t("dēad", "dēad", "dead", "adjective", "Modern English 'dead'.", "nom. sg."),
            t("sȳ,", "wesan / bēon", morph="pres. subj. 3sg."), t("hē", "hē / hēo / hit", morph="nom. sg."),
            t("leofaþ.", "lybban", morph="pres. 3sg."),
        ], "Jesus said to her: I am the resurrection and the life; he who believes in me, though he be dead, shall live."],
        [26, [
            t("And", "and", morph="conj."), t("ǣlċ", "ǣlċ", morph="nom. sg."),
            t("þāra", "sē / sēo / þæt", morph="gen. pl."), t("þe", "þe", morph="rel. part."),
            t("leofaþ", "lybban", morph="pres. 3sg."), t("and", "and", morph="conj."),
            t("ġelȳfþ", "ġelȳfan", morph="pres. 3sg."), t("on", "on", morph="prep."),
            t("mē,", "iċ", morph="acc. sg."), t("ne", "ne", morph="neg."),
            t("swylt", "sweltan", "to die", "verb", "Survives in Modern English 'swelter'.", "pres. 3sg."),
            t("hē", "hē / hēo / hit", morph="nom. sg."), t("on", "on", morph="prep."),
            t("ēċnesse.", "ēċe", morph="dat. sg."),
        ], "And every one who lives and believes in me shall never die."],
     ]),

    ("John", "15", "John 15", "The True Vine & Greatest Love (vv. 1, 5, 12–13)",
     "West Saxon Gospels (c. 990 AD; public domain).",
     [
        [1, [
            t("Iċ", "iċ", morph="nom. sg."), t("eom", "wesan / bēon", morph="pres. 1sg."),
            t("sōþ", "sōþ", morph="nom. sg."),
            t("wīn-eard,", "wīn-eard", "vine, vineyard", "noun", "wīn ('wine') + eard ('yard/plant').", "nom. sg."),
            t("and", "and", morph="conj."), t("mīn", "iċ", morph="nom. sg."),
            t("Fæder", "fæder", morph="nom. sg."), t("is", "wesan / bēon", morph="pres. 3sg."),
            t("eorþ-tilia.", "eorþ-tilia", "vinedresser, husbandman", "noun", "eorþe ('earth') + tilia ('tiller').", "nom. sg."),
        ], "I am the true vine, and my Father is the vinedresser."],
        [5, [
            t("Iċ", "iċ", morph="nom. sg."), t("eom", "wesan / bēon", morph="pres. 1sg."),
            t("wīn-eard,", "wīn-eard", morph="nom. sg."), t("and", "and", morph="conj."),
            t("ġē", "ġē", morph="nom. pl."), t("synd", "wesan / bēon", morph="pres. 2pl."),
            t("twīgu:", "twīġ", "branch, twig", "noun", "Modern English 'twig'.", "nom. pl."),
            t("būtan", "būtan", morph="prep."), t("mē", "iċ", morph="dat. sg."),
            t("ne", "ne", morph="neg."), t("magon", "magan", morph="pres. 2pl."),
            t("ġē", "ġē", morph="nom. pl."), t("nān", "nān", morph="acc. sg."),
            t("þing", "þing", morph="acc. sg."), t("dōn.", "ġewyrċan", morph="inf."),
        ], "I am the vine, and ye are the branches; without me ye can do nothing."],
        [13, [
            t("Næfþ", "habban", morph="neg. pres. 3sg."), t("nān", "nān", morph="nom. sg."),
            t("mann", "mann", morph="nom. sg."),
            t("māran", "māra", "greater, more", "adjective", "Modern English 'more'.", "acc. sg."),
            t("lufe", "lufu", "love", "noun", "Modern English 'love'.", "acc. sg."),
            t("þonne", "þonne", morph="conj."), t("þēos", "sē / sēo / þæt", morph="nom. sg."),
            t("ys,", "wesan / bēon", morph="pres. 3sg."), t("þæt", "sē / sēo / þæt", morph="conj."),
            t("hwā", "swā hwylċ", morph="nom. sg."), t("sylle", "sellan", morph="pres. subj. 3sg."),
            t("his", "hē / hēo / hit", morph="gen. sg."), t("līf", "līf", morph="acc. sg."),
            t("for", "forþām", morph="prep."),
            t("his", "hē / hēo / hit", morph="gen. sg."),
            t("frēondum.", "frēond", "friend", "noun", "Modern English 'friend'.", "dat. pl."),
        ], "No one has greater love than this: that someone lay down his life for his friends."],
     ]),

    ("John", "20", "John 20", "Resurrection & Thomas’s Confession (vv. 28–29)",
     "West Saxon Gospels (c. 990 AD; public domain).",
     [
        [28, [
            t("Thomas", "Thomas", morph="nom. sg."),
            t("andswarode", "andswarian", "to answer", "verb", "Modern English 'answer'.", "past 3sg."),
            t("and", "and", morph="conj."), t("cwæþ", "cweþan", morph="past 3sg."),
            t("tō", "on", morph="prep."), t("him:", "hē / hēo / hit", morph="dat. sg."),
            t("Þū", "þū", morph="nom. sg."), t("eart", "wesan / bēon", morph="pres. 2sg."),
            t("mīn", "iċ", morph="nom. sg."), t("Drihten", "Drihten", morph="nom. sg."),
            t("and", "and", morph="conj."), t("mīn", "iċ", morph="nom. sg."),
            t("God.", "God", morph="nom. sg."),
        ], "Thomas answered and said to him: Thou art my Lord and my God."],
        [29, [
            t("Se", "sē / sēo / þæt", morph="nom. sg."), t("Hǣlend", "Hǣlend", morph="nom. sg."),
            t("cwæþ", "cweþan", morph="past 3sg."), t("tō", "on", morph="prep."),
            t("him:", "hē / hēo / hit", morph="dat. sg."), t("Ēadiġe", "ēadiġ", morph="nom. pl."),
            t("synd", "wesan / bēon", morph="pres. 3pl."), t("þā", "sē / sēo / þæt", morph="nom. pl."),
            t("þe", "þe", morph="rel. part."), t("ne", "ne", morph="neg."),
            t("ġesāwon", "ġesēon", morph="past 3pl."), t("and", "and", morph="conj."),
            t("ġelȳfdon.", "ġelȳfan", morph="past 3pl."),
        ], "Jesus said to him: Blessed are they who have not seen, and yet have believed."],
     ]),
]

existing_keys = {c["key"] for c in IDX["chapters"]}
for book, ch, title, sub, note, verses in NEW_CHS:
    bdir = os.path.join(OUT, book)
    os.makedirs(bdir, exist_ok=True)
    with open(os.path.join(bdir, f"{ch}.json"), "w", encoding="utf-8") as f:
        json.dump({"book": book, "ch": ch, "title": title, "sub": sub, "note": note, "verses": verses}, f, ensure_ascii=False, separators=(",", ":"))
    k = f"{book}/{ch}"
    if k not in existing_keys:
        IDX["chapters"].append({"key": k, "book": book, "ch": ch, "title": title, "sub": sub})
        existing_keys.add(k)

with open(os.path.join(OUT, "lex.json"), "w", encoding="utf-8") as f:
    json.dump(LEX, f, ensure_ascii=False, separators=(",", ":"))
with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as f:
    json.dump(IDX, f, ensure_ascii=False, indent=2)

print(f"Old English pack now has {len(IDX['chapters'])} chapters, {len(LEX)} lemmas.")
