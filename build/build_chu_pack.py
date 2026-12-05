#!/usr/bin/env python3
"""Build the Old Church Slavonic (Codex Marianus / Zographensis) Language Pack for dev-site.
Outputs: data/chu/index.json, data/chu/lex.json, data/chu/<Book>/<Ch>.json
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "chu")

LEX_RAW = {
    "otets": ["отьць", "father", "noun", "Vocative отьче (OT-che) = 'O Father!'; ancestor of Russian отец."],
    "nash": ["нашь", "our", "pronoun", "Cognate with Latin noster."],
    "izhe": ["иже", "who, which", "pronoun", "Relative pronoun translating Greek ὁ."],
    "byti": ["быти", "to be", "verb", "еси (2sg. pres.) = 'thou art'; бѣ (imperf. 3sg.) = 'was'."],
    "na": ["на", "in, on, upon", "preposition", "Standard Slavic preposition."],
    "nebo": ["небо", "heaven, sky", "noun", "Locative plural небесѣхъ = 'in the heavens'; cognate with Greek νέφος ('cloud')."],
    "svyatiti": ["свѧтити", "to hallow, sanctify", "verb", "да свѧтитъ сѧ = 'may it be hallowed'."],
    "imya": ["имѧ", "name", "noun", "Cognate with English 'name', Latin nōmen, Greek ὄνομα."],
    "tvoy": ["твои", "thy, your (sg.)", "pronoun", "Cognate with Latin tuus."],
    "priiti": ["приити", "to come, arrive", "verb", "да придетъ = 'may it come'."],
    "tsarstvie": ["цѣсарьствие", "kingdom", "noun", "From цѣсарь ('Caesar / king')."],
    "volya": ["волѧ", "will, desire", "noun", "Cognate with Old English willa, Modern English 'will'."],
    "yako": ["яко", "as, like, that", "conjunction", "Translates Greek ὡς / ὅτι."],
    "i": ["и", "and, also", "conjunction", "Standard Slavic conjunction."],
    "zemlya": ["землѧ", "earth, land", "noun", "Locative sg. земли = 'on earth'."],
    "khleb": ["хлѣбъ", "bread, loaf", "noun", "Early Germanic loanword cognate with Gothic hlaifs, Old English hlāf ('loaf')!"],
    "nasushchny": ["насѫщьнъ", "daily, supersubstantial", "adjective", "Calque of Greek ἐπιούσιος."],
    "dati": ["дати", "to give", "verb", "даждь (impv. 2sg.) = 'give!'; cognate with Latin dāre."],
    "my": ["мы", "we, us", "pronoun", "намъ (dat. pl.) = 'to us'."],
    "dnes": ["дьньсь", "today, this day", "adverb", "Literally 'this day' (дьнь + сь)."],
    "ostaviti": ["оставити", "to forgive, leave, remit", "verb", "остави (impv. 2sg.) = 'forgive!'"],
    "dlg": ["длъгъ", "debt, guilt", "noun", "длъгы нашѧ = 'our debts'."],
    "dlzhnik": ["длъжьникъ", "debtor", "noun", "длъжьникомъ нашимъ = 'to our debtors'."],
    "ne": ["не", "not", "adverb", "Cognate with Old English ne, Latin nē."],
    "vvesti": ["въвести", "to lead into", "verb", "не въведи насъ = 'lead us not'."],
    "iskushenie": ["искоушение", "temptation, trial", "noun", "Translates Greek πειρασμός."],
    "no": ["нъ", "but", "conjunction", "Standard OCS adversative."],
    "izbaviti": ["избавити", "to deliver, rescue", "verb", "избави ны = 'deliver us!'"],
    "ot": ["отъ", "from", "preposition", "Standard OCS preposition + gen."],
    "lukavy": ["лѫкавъ", "evil, wicked, crafty", "adjective", "отъ лѫкавааго = 'from the evil one'."],
    "iskoni": ["искони", "in the beginning", "adverb", "Opening word of the OCS Gospel of John (translating ἐν ἀρχῇ)."],
    "slovo": ["слово", "Word, Logos, speech", "noun", "Translates Greek Λόγος; related to слава ('glory / fame')."],
    "bog": ["Богъ", "God", "noun", "Standard Slavic word for God."],
    "vsyo": ["вьсь", "all, every", "pronoun", "вьсѣ (neut. pl.) = 'all things'."],
    "tem": ["тъ", "that, him", "pronoun", "тѣмь = 'through him'."],
    "zhivot": ["животъ", "life", "noun", "Cognate with Latin vīta, Greek βίος."],
    "svet": ["свѣтъ", "light", "noun", "свѣтъ чловѣкомъ = 'the light of men'."],
    "chelovek": ["чловѣкъ", "person, human being", "noun", "Dative pl. чловѣкомъ."],
    "tma": ["тьма", "darkness", "noun", "въ тьмѣ = 'in the darkness'."],
    "svetiti": ["свѣтити", "to shine", "verb", "свѣтитъ сѧ = 'shines'."],
    "obyati": ["обѧти", "to grasp, comprehend", "verb", "не обѧтъ = 'did not comprehend'."],
}

LEX_IDS = {k: i for i, k in enumerate(LEX_RAW.keys(), start=1)}
LEX_OUT = {str(i): v for i, v in enumerate(LEX_RAW.values(), start=1)}

def tok(s, k, m=""):
    return [s, LEX_IDS[k], m]

CHAPTERS = [
    ("Matt", "6", "Matthew 6", "The Old Church Slavonic Lord’s Prayer (Codex Zographensis, vv. 9–13)",
     "Old Church Slavonic (9th–11th c. AD, Codex Zographensis; public domain). The foundational literary language of the Slavic world, created by Sts. Cyril and Methodius.",
     [
        [9, [
            tok("Отьче", "otets", "voc. sg."), tok("нашь,", "nash", "voc. sg."),
            tok("иже", "izhe", "rel."), tok("еси", "byti", "pres. 2sg."),
            tok("на", "na", "prep."), tok("небесѣхъ,", "nebo", "dat. pl."),
            tok("да", "svyatiti", "part."), tok("свѧтитъ", "svyatiti", "pres. 3sg."),
            tok("сѧ", "svyatiti", "refl."), tok("имѧ", "imya", "nom. sg."),
            tok("твое.", "tvoy", "nom. sg."),
        ], "Our Father, who art in heaven, hallowed be thy name."],
        [10, [
            tok("Да", "priiti", "part."), tok("придетъ", "priiti", "pres. 3sg."),
            tok("цѣсарьствие", "tsarstvie", "nom. sg."), tok("твое.", "tvoy", "nom. sg."),
            tok("Да", "byti", "part."), tok("бѫдетъ", "byti", "pres. 3sg."),
            tok("волѧ", "volya", "nom. sg."), tok("твоя,", "tvoy", "nom. sg."),
            tok("яко", "yako", "conj."), tok("на", "na", "prep."),
            tok("небеси", "nebo", "dat. sg."), tok("и", "i", "conj."),
            tok("на", "na", "prep."), tok("земли.", "zemlya", "dat. sg."),
        ], "Thy kingdom come. Thy will be done, on earth as in heaven."],
        [11, [
            tok("Хлѣбъ", "khleb", "acc. sg."), tok("нашь", "nash", "acc. sg."),
            tok("насѫщьныи", "nasushchny", "acc. sg."), tok("даждь", "dati", "impv. 2sg."),
            tok("намъ", "my", "dat. pl."), tok("дьньсь.", "dnes", "adv."),
        ], "Give us this day our daily bread."],
        [12, [
            tok("И", "i", "conj."), tok("остави", "ostaviti", "impv. 2sg."),
            tok("намъ", "my", "dat. pl."), tok("длъгы", "dlg", "acc. pl."),
            tok("нашѧ,", "nash", "acc. pl."), tok("якоже", "yako", "conj."),
            tok("и", "i", "conj."), tok("мы", "my", "nom. pl."),
            tok("оставлѧемъ", "ostaviti", "pres. 1pl."), tok("длъжьникомъ", "dlzhnik", "dat. pl."),
            tok("нашимъ.", "nash", "dat. pl."),
        ], "And forgive us our debts, as we also forgive our debtors."],
        [13, [
            tok("И", "i", "conj."), tok("не", "ne", "neg."),
            tok("въведи", "vvesti", "impv. 2sg."), tok("насъ", "my", "acc. pl."),
            tok("въ", "na", "prep."), tok("искоушение,", "iskushenie", "acc. sg."),
            tok("нъ", "no", "conj."), tok("избави", "izbaviti", "impv. 2sg."),
            tok("ны", "my", "acc. pl."), tok("отъ", "ot", "prep."),
            tok("лѫкавааго.", "lukavy", "gen. sg."),
        ], "And lead us not into temptation, but deliver us from the evil one."],
     ]),
    ("John", "1", "John 1", "The Prologue (Codex Marianus, vv. 1–5)",
     "Old Church Slavonic (Codex Marianus; public domain).",
     [
        [1, [
            tok("Искони", "iskoni", "adv."), tok("бѣ", "byti", "past 3sg."),
            tok("Слово,", "slovo", "nom. sg."), tok("и", "i", "conj."),
            tok("Слово", "slovo", "nom. sg."), tok("бѣ", "byti", "past 3sg."),
            tok("отъ", "ot", "prep."), tok("Бога,", "bog", "gen. sg."),
            tok("и", "i", "conj."), tok("Богъ", "bog", "nom. sg."),
            tok("бѣ", "byti", "past 3sg."), tok("Слово.", "slovo", "nom. sg."),
        ], "In the beginning was the Word, and the Word was with God, and the Word was God."],
        [3, [
            tok("Вьсѣ", "vsyo", "nom. pl."), tok("тѣмь", "tem", "dat. sg."),
            tok("бышѧ.", "byti", "past 3pl."),
        ], "All things were made through him."],
        [4, [
            tok("Въ", "na", "prep."), tok("томь", "tem", "dat. sg."),
            tok("животъ", "zhivot", "nom. sg."), tok("бѣ,", "byti", "past 3sg."),
            tok("и", "i", "conj."), tok("животъ", "zhivot", "nom. sg."),
            tok("бѣ", "byti", "past 3sg."), tok("свѣтъ", "svet", "nom. sg."),
            tok("чловѣкомъ.", "chelovek", "dat. pl."),
        ], "In him was life, and the life was the light of men."],
        [5, [
            tok("И", "i", "conj."), tok("свѣтъ", "svet", "nom. sg."),
            tok("въ", "na", "prep."), tok("тьмѣ", "tma", "dat. sg."),
            tok("свѣтитъ", "svetiti", "pres. 3sg."), tok("сѧ,", "svetiti", "refl."),
            tok("и", "i", "conj."), tok("тьма", "tma", "nom. sg."),
            tok("его", "tem", "gen. sg."), tok("не", "ne", "neg."),
            tok("обѧтъ.", "obyati", "past 3sg."),
        ], "And the light shines in the darkness, and the darkness did not comprehend it."],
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
    json.dump({"lang": "chu", "name": "Old Church Slavonic", "dir": "ltr", "chapters": index_items}, f, ensure_ascii=False, indent=2)

print(f"Built Old Church Slavonic pack: {len(CHAPTERS)} chapters, {len(LEX_OUT)} lemmas, {total_words} tagged words (100% coverage).")
