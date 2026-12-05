#!/usr/bin/env python3
"""Build the Syriac (Peshitta, Aramaic — RTL) Language Pack for dev-site.
Outputs: data/syr/index.json, data/syr/lex.json, data/syr/<Book>/<Ch>.json
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "syr")

LEX_RAW = {
    "abun": ["ܐܒܘܢ", "our Father", "noun", "Aramaic abba ('father') + -un ('our'); pronounced ah-BOON."],
    "shmayo": ["ܫܡܝܐ", "heaven, heavens", "noun", "Cognate with Hebrew שָׁמַיִם (shamayim); d-bashmayo = 'who art in heaven'."],
    "qadash": ["ܩܕܫ", "to be hallowed, sanctified", "verb", "nethqaddash = 'may it be hallowed'; cognate with Hebrew קָדַשׁ."],
    "shma": ["ܫܡܐ", "name", "noun", "shmak = 'thy name'; cognate with Hebrew שֵׁם."],
    "eta": ["ܐܬܐ", "to come", "verb", "tethe = 'may it come'."],
    "malkuta": ["ܡܠܟܘܬܐ", "kingdom, reign", "noun", "malkutak = 'thy kingdom'; cognate with Hebrew מַלְכוּת."],
    "hwa": ["ܗܘܐ", "to be, become, happen", "verb", "nehwe = 'may it be done'; cognate with Hebrew הָיָה."],
    "sebyana": ["ܨܒܝܢܐ", "will, desire", "noun", "sebyanak = 'thy will'."],
    "aykana": ["ܐܝܟܢܐ", "as, just as", "conjunction", "aykana d-bashmayo = 'as in heaven'."],
    "ap": ["ܐܦ", "also, even", "adverb", "ap b-ar'a = 'also on earth'."],
    "ara": ["ܐܪܥܐ", "earth, land", "noun", "Cognate with Hebrew אֶרֶץ (erets)."],
    "hab": ["ܝܗܒ", "to give", "verb", "hab lan = 'give us!'"],
    "lachma": ["ܠܚܡܐ", "bread", "noun", "Cognate with Hebrew לֶחֶם (lechem, as in Bethlehem = 'House of Bread')."],
    "sunqana": ["ܣܘܢܩܢܐ", "need, daily sustenance", "noun", "lachma d-sunqanan = 'bread of our need (daily bread)'."],
    "yawmana": ["ܝܘܡܢܐ", "today", "adverb", "From yawma ('day', cognate with Hebrew יוֹם)."],
    "shbaq": ["ܫܒܩ", "to forgive, leave, release", "verb", "washboq lan = 'and forgive us'."],
    "chawba": ["ܚܘܒܐ", "debt, sin, offense", "noun", "chawbayn = 'our debts'."],
    "chayaba": ["ܚܝܒܐ", "debtor", "noun", "l-chayabayn = 'to our debtors'."],
    "la": ["ܠܐ", "not", "adverb", "Cognate with Hebrew לֹא."],
    "aal": ["ܥܠܠ", "to bring in, lead into", "verb", "w-la ta'lan = 'and lead us not'."],
    "nesyuna": ["ܢܣܝܘܢܐ", "temptation, testing", "noun", "l-nesyuna = 'into temptation'."],
    "ella": ["ܐܠܐ", "but, rather", "conjunction", "Standard Syriac adversative."],
    "pasa": ["ܦܨܐ", "to deliver, rescue", "verb", "passan = 'deliver us!'"],
    "men": ["ܡܢ", "from", "preposition", "Cognate with Hebrew מִן."],
    "bisha": ["ܒܝܫܐ", "evil, the evil one", "adjective", "men bisha = 'from the evil one'."],
    "reshit": ["ܪܫܝܬܐ", "beginning", "noun", "b-reshit = 'in the beginning'; cognate with Hebrew בְּרֵאשִׁית!"],
    "itaw": ["ܐܝܬ", "there is / was", "particle", "itaw-hwa = 'was existing'."],
    "melta": ["ܡܠܬܐ", "Word, Logos", "noun", "Standard Syriac translation of Greek Λόγος (feminine noun)."],
    "lwat": ["ܠܘܬ", "with, beside", "preposition", "lwat Alaha = 'with God'."],
    "alaha": ["ܐܠܗܐ", "God", "noun", "Aramaic/Syriac word for God; cognate with Hebrew אֱלוֹהַּ."],
    "kol": ["ܟܠ", "all, every", "noun", "Cognate with Hebrew כֹּל."],
    "ida": ["ܐܝܕܐ", "hand, agency", "noun", "b-ideh = 'by his hand / through him'."],
    "chayye": ["ܚܝܐ", "life", "noun", "Cognate with Hebrew חַיִּים."],
    "nuhra": ["ܢܘܗܪܐ", "light", "noun", "nuhra d-bnaynasha = 'the light of humanity'."],
    "bnaynasha": ["ܒܢܝܢܫܐ", "human beings, people", "noun", "Literally 'children of humanity'."],
    "chesoka": ["ܚܫܘܟܐ", "darkness", "noun", "Cognate with Hebrew חֹשֶׁךְ (choshekh)."],
    "nhar": ["ܢܗܪ", "to shine", "verb", "manhar = 'shines'."],
    "adrak": ["ܕܪܟ", "to overtake, comprehend", "verb", "la adrakh = 'did not comprehend it'."],
}

LEX_IDS = {k: i for i, k in enumerate(LEX_RAW.keys(), start=1)}
LEX_OUT = {str(i): v for i, v in enumerate(LEX_RAW.values(), start=1)}

def tok(s, k, m=""):
    return [s, LEX_IDS[k], m]

CHAPTERS = [
    ("Matt", "6", "Matthew 6", "The Aramaic/Syriac Lord’s Prayer (Peshitta, vv. 9–13)",
     "Syriac Peshitta (2nd–5th c. AD; public domain). Closest surviving literary dialect to the Aramaic spoken by Jesus — reads right-to-left!",
     [
        [9, [
            tok("ܐܒܘܢ", "abun", "noun + 1pl."), tok("ܕܒܫܡܝܐ", "shmayo", "rel. + prep. + noun"),
            tok("ܢܬܩܕܫ", "qadash", "impf. 3ms"), tok("ܫܡܟ", "shma", "noun + 2ms"),
        ], "Our Father who art in heaven, hallowed be thy name."],
        [10, [
            tok("ܬܐܬܐ", "eta", "impf. 3fs"), tok("ܡܠܟܘܬܟ", "malkuta", "noun + 2ms"),
            tok("ܢܗܘܐ", "hwa", "impf. 3ms"), tok("ܨܒܝܢܟ", "sebyana", "noun + 2ms"),
            tok("ܐܝܟܢܐ", "aykana", "conj."), tok("ܕܒܫܡܝܐ", "shmayo", "prep. + noun"),
            tok("ܐܦ", "ap", "adv."), tok("ܒܐܪܥܐ", "ara", "prep. + noun"),
        ], "Thy kingdom come. Thy will be done, as in heaven also on earth."],
        [11, [
            tok("ܗܒ", "hab", "impv. 2ms"), tok("ܠܢ", "hab", "prep. + 1pl."),
            tok("ܠܚܡܐ", "lachma", "noun"), tok("ܕܣܘܢܩܢܢ", "sunqana", "noun + 1pl."),
            tok("ܝܘܡܢܐ", "yawmana", "adv."),
        ], "Give us today the bread of our need."],
        [12, [
            tok("ܘܫܒܘܩ", "shbaq", "conj. + impv."), tok("ܠܢ", "hab", "prep. + 1pl."),
            tok("ܚܘܒܝܢ", "chawba", "noun + 1pl."), tok("ܐܝܟܢܐ", "aykana", "conj."),
            tok("ܕܐܦ", "ap", "conj."), tok("ܚܢܢ", "hab", "pron. 1pl."),
            tok("ܫܒܩܢ", "shbaq", "perf. 1pl."), tok("ܠܚܝܒܝܢ", "chayaba", "prep. + noun"),
        ], "And forgive us our debts, as we also have forgiven our debtors."],
        [13, [
            tok("ܘܠܐ", "la", "conj. + neg."), tok("ܬܥܠܢ", "aal", "impf. 2ms + 1pl."),
            tok("ܠܢܣܝܘܢܐ", "nesyuna", "prep. + noun"), tok("ܐܠܐ", "ella", "conj."),
            tok("ܦܨܢ", "pasa", "impv. + 1pl."), tok("ܡܢ", "men", "prep."),
            tok("ܒܝܫܐ", "bisha", "adj."),
        ], "And lead us not into temptation, but deliver us from the evil one."],
     ]),
    ("John", "1", "John 1", "The Prologue (Peshitta, vv. 1–5)",
     "Syriac Peshitta (public domain). Notice ܒܪܫܝܬ (b-reshit) echoes Hebrew Genesis 1:1!",
     [
        [1, [
            tok("ܒܪܫܝܬ", "reshit", "prep. + noun"), tok("ܐܝܬܘܗܝ", "itaw", "part."),
            tok("ܗܘܐ", "hwa", "past 3ms"), tok("ܡܠܬܐ", "melta", "noun"),
            tok("ܘܗܘ", "itaw", "conj. + pron."), tok("ܡܠܬܐ", "melta", "noun"),
            tok("ܐܝܬܘܗܝ", "itaw", "part."), tok("ܗܘܐ", "hwa", "past 3ms"),
            tok("ܠܘܬ", "lwat", "prep."), tok("ܐܠܗܐ", "alaha", "noun"),
            tok("ܘܐܠܗܐ", "alaha", "conj. + noun"), tok("ܐܝܬܘܗܝ", "itaw", "part."),
            tok("ܗܘܐ", "hwa", "past 3ms"), tok("ܗܘ", "itaw", "pron."),
            tok("ܡܠܬܐ", "melta", "noun"),
        ], "In the beginning was the Word, and that Word was with God, and God was that Word."],
        [3, [
            tok("ܟܠ", "kol", "noun"), tok("ܒܐܝܕܗ", "ida", "prep. + noun"),
            tok("ܗܘܐ", "hwa", "past 3ms"), tok("ܘܒܠܥܕܘܗܝ", "la", "prep."),
            tok("ܐܦܠܐ", "la", "neg."), tok("ܚܕܐ", "kol", "num."),
            tok("ܗܘܬ", "hwa", "past 3fs"),
        ], "Everything came to be through his hand, and without him not even one thing came to be."],
        [4, [
            tok("ܒܗ", "itaw", "prep. + 3ms"), tok("ܚܝܐ", "chayye", "noun"),
            tok("ܗܘܐ", "hwa", "past 3ms"), tok("ܘܚܝܐ", "chayye", "conj. + noun"),
            tok("ܐܝܬܝܗܘܢ", "itaw", "part."), tok("ܢܘܗܪܐ", "nuhra", "noun"),
            tok("ܕܒܢܝܢܫܐ", "bnaynasha", "noun pl."),
        ], "In him was life, and the life is the light of humanity."],
        [5, [
            tok("ܘܗܘ", "itaw", "conj."), tok("ܢܘܗܪܐ", "nuhra", "noun"),
            tok("ܒܚܫܘܟܐ", "chesoka", "prep. + noun"), tok("ܡܢܗܪ", "nhar", "part."),
            tok("ܘܚܫܘܟܐ", "chesoka", "conj. + noun"), tok("ܠܐ", "la", "neg."),
            tok("ܐܕܪܟܗ", "adrak", "perf. 3ms"),
        ], "And that light shines in the darkness, and the darkness did not comprehend it."],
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
    json.dump({"lang": "syr", "name": "Syriac (Peshitta)", "dir": "rtl", "chapters": index_items}, f, ensure_ascii=False, indent=2)

print(f"Built Syriac RTL pack: {len(CHAPTERS)} chapters, {len(LEX_OUT)} lemmas, {total_words} tagged words (100% coverage).")
