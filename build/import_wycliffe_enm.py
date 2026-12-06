#!/usr/bin/env python3
"""
Step 4: Import the COMPLETE 1395 Middle English Wycliffe Bible
(all 39 OT + Catholic Apocrypha + 1 & 4 Esdras + Prayer of Manasseh + Psalm 151
+ all 27 NT books) from scrollmapper/bible_databases Wycliffe.json into data/enm/.
"""
import json
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
ENM_DIR = os.path.join(DATA_DIR, "enm")
SCRATCH = "/Users/babble/.gemini/antigravity/brain/b9f8df96-535a-42c0-b9f0-51f869d32627/scratch"
WYCLIFFE_JSON = os.path.join(SCRATCH, "Wycliffe.json")

BOOK_MAP = {
    "Genesis": ("Gen", "Genesis"),
    "Exodus": ("Exod", "Exodus"),
    "Leviticus": ("Lev", "Leviticus"),
    "Numbers": ("Num", "Numbers"),
    "Deuteronomy": ("Deut", "Deuteronomy"),
    "Joshua": ("Josh", "Joshua"),
    "Judges": ("Judg", "Judges"),
    "Ruth": ("Ruth", "Ruth"),
    "I Samuel": ("1Sam", "1 Samuel"),
    "II Samuel": ("2Sam", "2 Samuel"),
    "I Kings": ("1Kgs", "1 Kings"),
    "II Kings": ("2Kgs", "2 Kings"),
    "I Chronicles": ("1Chr", "1 Chronicles"),
    "II Chronicles": ("2Chr", "2 Chronicles"),
    "Ezra": ("2Esdr", "Ezra–Nehemiah"),
    "Nehemiah": ("2Esdr", "Ezra–Nehemiah"),
    "I Esdras": ("1Esdr", "1 Esdras"),
    "II Esdras": ("4Esdr", "4 Esdras"),
    "Prayer of Manasses": ("PrMan", "Prayer of Manasseh"),
    "Tobit": ("Tob", "Tobit"),
    "Judith": ("Jdt", "Judith"),
    "Esther": ("Esth", "Esther"),
    "Job": ("Job", "Job"),
    "Psalms": ("Ps", "Psalms"),
    "Additional Psalm": ("Ps", "Psalms"),
    "Proverbs": ("Prov", "Proverbs"),
    "Ecclesiastes": ("Eccl", "Ecclesiastes"),
    "Song of Solomon": ("Song", "Song of Songs"),
    "Wisdom": ("Wis", "Wisdom of Solomon"),
    "Sirach": ("Sir", "Sirach"),
    "Isaiah": ("Isa", "Isaiah"),
    "Jeremiah": ("Jer", "Jeremiah"),
    "Lamentations": ("Lam", "Lamentations"),
    "Baruch": ("Bar", "Baruch"),
    "Ezekiel": ("Ezek", "Ezekiel"),
    "Daniel": ("Dan", "Daniel"),
    "Hosea": ("Hos", "Hosea"),
    "Joel": ("Joel", "Joel"),
    "Amos": ("Amos", "Amos"),
    "Obadiah": ("Obad", "Obadiah"),
    "Jonah": ("Jonah", "Jonah"),
    "Micah": ("Mic", "Micah"),
    "Nahum": ("Nah", "Nahum"),
    "Habakkuk": ("Hab", "Habakkuk"),
    "Zephaniah": ("Zeph", "Zephaniah"),
    "Haggai": ("Hag", "Haggai"),
    "Zechariah": ("Zech", "Zechariah"),
    "Malachi": ("Mal", "Malachi"),
    "I Maccabees": ("1Macc", "1 Maccabees"),
    "II Maccabees": ("2Macc", "2 Maccabees"),
    "Matthew": ("Matt", "Matthew"),
    "Mark": ("Mark", "Mark"),
    "Luke": ("Luke", "Luke"),
    "John": ("John", "John"),
    "Acts": ("Acts", "Acts"),
    "Romans": ("Rom", "Romans"),
    "I Corinthians": ("1Cor", "1 Corinthians"),
    "II Corinthians": ("2Cor", "2 Corinthians"),
    "Galatians": ("Gal", "Galatians"),
    "Ephesians": ("Eph", "Ephesians"),
    "Philippians": ("Phil", "Philippians"),
    "Colossians": ("Col", "Colossians"),
    "I Thessalonians": ("1Thess", "1 Thessalonians"),
    "II Thessalonians": ("2Thess", "2 Thessalonians"),
    "I Timothy": ("1Tim", "1 Timothy"),
    "II Timothy": ("2Tim", "2 Timothy"),
    "Titus": ("Titus", "Titus"),
    "Philemon": ("Phlm", "Philemon"),
    "Hebrews": ("Heb", "Hebrews"),
    "James": ("Jas", "James"),
    "I Peter": ("1Pet", "1 Peter"),
    "II Peter": ("2Pet", "2 Peter"),
    "I John": ("1John", "1 John"),
    "II John": ("2John", "2 John"),
    "III John": ("3John", "3 John"),
    "Jude": ("Jude", "Jude"),
    "Revelation of John": ("Rev", "Revelation"),
}

# Curated high-frequency Wycliffe Middle English vocabulary
ME_GLOSSARY = [
    (["the"], "the", "the (definite article)", "article"),
    (["and", "ond"], "and", "and", "conjunction"),
    (["of"], "of", "of, from", "preposition"),
    (["in"], "in", "in, into, on", "preposition"),
    (["to"], "to", "to, toward, for", "preposition"),
    (["for"], "for", "for, because", "preposition"),
    (["that", "thet"], "that", "that, who, which", "conjunction"),
    (["with", "wyth"], "with", "with", "preposition"),
    (["fro", "from"], "fro / from", "from", "preposition"),
    (["bi", "by"], "bi", "by, through, along", "preposition"),
    (["on", "vpon", "upon"], "on / upon", "on, upon", "preposition"),
    (["into", "in-to"], "into", "into", "preposition"),
    (["at"], "at", "at, by", "preposition"),
    (["til", "tilto", "vnto", "unto"], "til / unto", "until, unto, to", "preposition"),
    (["but", "bot"], "but", "but, except", "conjunction"),
    (["or", "ethir", "ether"], "ether / or", "or, either", "conjunction"),
    (["if", "yif"], "yif / if", "if", "conjunction"),
    (["as"], "as", "as, like", "conjunction"),
    (["whanne", "whan"], "whanne", "when", "conjunction"),
    (["wher", "where"], "where", "where", "adverb"),
    (["whi", "why"], "whi", "why", "adverb"),
    (["not", "nat", "nouyt", "nought"], "not / nouyt", "not; nothing, naught", "adverb"),
    (["no", "noon", "non"], "no / noon", "no, none", "pronoun"),
    (["ne", "nether", "neither"], "ne / nether", "nor, neither, not", "conjunction"),
    (["sothli", "sotheli", "treuli"], "sothli", "truly, verily, indeed (OE sōþlīce)", "adverb"),
    (["forsothe"], "forsothe", "truly, indeed, moreover ('for sooth')", "adverb"),
    (["lo"], "lo", "behold!, lo!", "interjection"),
    (["therfor", "therfore"], "therfore", "therefore", "adverb"),
    (["also", "als"], "also", "also, likewise", "adverb"),
    (["eft", "eftsone", "eftsoone"], "eft / eftsone", "again, afterward, soon again", "adverb"),
    (["anoon", "anon"], "anoon", "immediately, straightway ('at once')", "adverb"),
    (["now"], "now", "now", "adverb"),
    (["thanne", "than"], "thanne", "then; than", "adverb"),
    (["there", "ther"], "there", "there", "adverb"),
    (["here", "heer"], "here", "here", "adverb"),
    (["so", "thus"], "so / thus", "so, thus", "adverb"),
    (["y", "i"], "I", "I (1st sg. pron.)", "pronoun"),
    (["me"], "me", "me", "pronoun"),
    (["my", "myn", "myne"], "myn / my", "my, mine", "possessive"),
    (["thou", "thow"], "thou", "thou, you (sg.)", "pronoun"),
    (["thee"], "thee", "thee, you (sg. obj.)", "pronoun"),
    (["thi", "thin", "thyn", "thy"], "thyn / thi", "thy, your (sg.)", "possessive"),
    (["he"], "he", "he", "pronoun"),
    (["hym", "him"], "hym", "him", "pronoun"),
    (["his", "hise"], "his", "his", "possessive"),
    (["sche", "she"], "sche", "she", "pronoun"),
    (["hir", "hire", "her"], "hir / her", "her; their (ME her = 'their')", "pronoun"),
    (["it", "hit"], "it", "it", "pronoun"),
    (["we"], "we", "we", "pronoun"),
    (["vs", "us"], "us", "us", "pronoun"),
    (["oure", "our"], "oure", "our", "possessive"),
    (["ye"], "ye", "ye, you (pl. subj.)", "pronoun"),
    (["you", "yow"], "you", "you (pl. obj.)", "pronoun"),
    (["youre", "your"], "youre", "your (pl.)", "possessive"),
    (["thei", "they"], "thei", "they", "pronoun"),
    (["hem"], "hem", "them (Old/Middle English dative/acc. pl.)", "pronoun"),
    (["this", "thise"], "this / thise", "this, these", "demonstrative"),
    (["tho", "thilke"], "tho / thilke", "those; that same", "demonstrative"),
    (["who", "whom", "whos"], "who", "who, whom, whose", "pronoun"),
    (["which", "whiche"], "whiche", "which, who", "relative"),
    (["what"], "what", "what", "pronoun"),
    (["al", "alle"], "al / alle", "all, every, whole", "pronoun"),
    (["ech", "eche", "euery"], "ech / euery", "each, every", "pronoun"),
    (["many", "manye"], "manye", "many", "adjective"),
    (["sum", "summe", "some"], "sum / summe", "some, certain", "pronoun"),
    (["othir", "other", "othere"], "othir", "other, another", "adjective"),
    (["oon", "on", "one"], "oon", "one, a certain", "numeral"),
    (["twei", "tweyn", "tweyne", "two"], "tweyne / two", "two", "numeral"),
    (["thre", "three"], "thre", "three", "numeral"),
    (["foure", "four"], "foure", "four", "numeral"),
    (["fyue", "five"], "fyue", "five", "numeral"),
    (["sixe", "six"], "sixe", "six", "numeral"),
    (["seuene", "seuen"], "seuene", "seven", "numeral"),
    (["twelue", "twelve"], "twelue", "twelve", "numeral"),
    (["be", "ben", "is", "art", "am", "was", "were", "weren", "bith"], "ben / be", "to be (is, art, was, were, been)", "verb"),
    (["haue", "han", "hath", "hast", "hadde", "hadden"], "han / haue", "to have (hath, had)", "verb"),
    (["schal", "schalt", "schulen", "schal", "schulde", "schulden"], "schulen / schal", "shall, must, should", "verb"),
    (["may", "maist", "moun", "mowe", "myyte", "myyten"], "moun / may", "to be able, may, can, might", "verb"),
    (["wole", "wolt", "wolen", "wolde", "wolden", "wille"], "wolen / wole", "to will, wish, want, would", "verb"),
    (["do", "doon", "doith", "dide", "diden", "don"], "doon", "to do, make, act", "verb"),
    (["make", "makith", "made", "maden", "maad"], "maken", "to make, create, do", "verb"),
    (["seie", "seith", "seide", "seiden", "seid", "seye"], "seien", "to say, speak, tell", "verb"),
    (["speke", "spak", "spaken", "spoken", "spekith"], "speken", "to speak", "verb"),
    (["clepe", "clepide", "clepiden", "clepid"], "clepen", "to call, name (OE clipian)", "verb"),
    (["answere", "answeride", "answeriden"], "answeren", "to answer", "verb"),
    (["come", "com", "cam", "camen", "comen", "comith"], "comen", "to come", "verb"),
    (["go", "goon", "goith", "wente", "wenten", "yede"], "goon", "to go, walk (pret. wente / yede)", "verb"),
    (["se", "seen", "seeth", "say", "sien", "seyn", "siyn"], "seen", "to see, behold", "verb"),
    (["here", "heren", "herith", "herde", "herden", "herd"], "heren", "to hear, listen", "verb"),
    (["wite", "wot", "woot", "wiste", "wisten", "knowe", "knew", "knewen"], "witen / knowen", "to know (wot, wist, knew)", "verb"),
    (["yeue", "yaf", "yauen", "youun", "yeueth", "gaf"], "yeuen", "to give (pret. yaf, pp. youun)", "verb"),
    (["take", "took", "token", "takun", "takith"], "taken", "to take, receive, seize", "verb"),
    (["loue", "louede", "loueden", "loued", "loueth"], "louen", "to love", "verb"),
    (["bileue", "bileuede", "bileueden", "bileueth"], "bileuen", "to believe, have faith", "verb"),
    (["sue", "suede", "sueden", "sueth", "folowe"], "suen / folowen", "to follow", "verb"),
    (["axe", "axide", "axiden", "aske", "askide"], "axen", "to ask, inquire", "verb"),
    (["preie", "preiede", "preieden", "preieth"], "preien", "to pray, entreat", "verb"),
    (["teche", "tauyte", "tauyten", "techith"], "techen", "to teach", "verb"),
    (["preche", "prechide", "prechiden"], "prechen", "to preach, proclaim", "verb"),
    (["wryte", "wroot", "wroten", "writun"], "wryten", "to write", "verb"),
    (["ryse", "roos", "risen", "rysith"], "rysen", "to rise, arise", "verb"),
    (["stonde", "stood", "stoden", "stondith"], "stonden", "to stand", "verb"),
    (["sitte", "sat", "saten", "sittith"], "sitten", "to sit", "verb"),
    (["ete", "eet", "eten", "etith"], "eten", "to eat", "verb"),
    (["drynke", "drank", "drunken", "drynkith"], "drynken", "to drink", "verb"),
    (["die", "diede", "dieden", "deiede"], "dien", "to die", "verb"),
    (["sle", "slow", "slowen", "slayn"], "sleen", "to slay, kill", "verb"),
    (["sende", "sente", "senten", "sent"], "senden", "to send", "verb"),
    (["brynge", "brouyte", "brouyten"], "bryngen", "to bring", "verb"),
    (["bere", "bar", "baren", "borun"], "beren", "to bear, carry", "verb"),
    (["fynde", "foond", "founden", "foundun"], "fynden", "to find", "verb"),
    (["seke", "souyte", "souyten", "sekith"], "seken", "to seek", "verb"),
    (["herie", "heriede", "herieden", "preise"], "herien", "to praise, glorify (OE herian)", "verb"),
    (["god", "goddis"], "God", "God", "noun"),
    (["lord", "lordis"], "Lord", "Lord, master", "noun"),
    (["ihesu", "iesu", "ihesus"], "Ihesu", "Jesus", "proper noun"),
    (["crist", "cristis"], "Crist", "Christ, the Anointed One", "proper noun"),
    (["spirit", "goost", "gost"], "spirit / goost", "spirit, Spirit, ghost", "noun"),
    (["bigynnyng", "bigynnynge"], "bigynnyng", "beginning", "noun"),
    (["word", "wordis"], "word", "word, saying, Word (Logos)", "noun"),
    (["name", "names"], "name", "name", "noun"),
    (["heuene", "heuenes"], "heuene", "heaven, sky", "noun"),
    (["erthe"], "erthe", "earth, ground, land", "noun"),
    (["lond", "londis"], "lond", "land, country", "noun"),
    (["watir", "watris"], "watir", "water", "noun"),
    (["see"], "see", "sea, lake", "noun"),
    (["lyyt", "liyt", "light"], "lyyt", "light", "noun"),
    (["derknessis", "derknesse"], "derknesse", "darkness", "noun"),
    (["day", "daies"], "day", "day", "noun"),
    (["nyyt", "niyt", "nyytis"], "nyyt", "night", "noun"),
    (["tyme", "tymes"], "tyme", "time, season, hour", "noun"),
    (["man", "men", "mannes"], "man", "man, person, human", "noun"),
    (["womman", "wymmen"], "womman", "woman, wife", "noun"),
    (["child", "children"], "child", "child", "noun"),
    (["fadir", "fadris"], "fadir", "father", "noun"),
    (["modir"], "modir", "mother", "noun"),
    (["sone", "sones"], "sone", "son", "noun"),
    (["douytir", "douytris"], "douytir", "daughter", "noun"),
    (["brother", "britheren"], "brother", "brother", "noun"),
    (["peple", "puple", "folk"], "puple / peple", "people, nation, crowd", "noun"),
    (["kyng", "kyngis"], "kyng", "king", "noun"),
    (["kyngdom", "rewme"], "kyngdom / rewme", "kingdom, realm", "noun"),
    (["lawe", "lawis"], "lawe", "law, Torah", "noun"),
    (["profete", "profetis"], "profete", "prophet", "noun"),
    (["prest", "prestis", "preest"], "prest", "priest", "noun"),
    (["aungel", "aungels"], "aungel", "angel, messenger", "noun"),
    (["deuel", "deuelis", "feend"], "deuel / feend", "devil, demon, fiend", "noun"),
    (["apostle", "apostlis"], "apostle", "apostle", "noun"),
    (["disciple", "disciplis"], "disciple", "disciple", "noun"),
    (["gospel"], "gospel", "gospel, good news", "noun"),
    (["chirche"], "chirche", "church, assembly", "noun"),
    (["hooli", "hooly", "holi"], "hooli", "holy", "adjective"),
    (["good", "goode"], "good", "good", "adjective"),
    (["yuel", "euel", "wickid"], "yuel / wickid", "evil, wicked, bad", "adjective"),
    (["greet", "grete"], "greet", "great, large, much", "adjective"),
    (["litil", "litle"], "litil", "little, small", "adjective"),
    (["newe"], "newe", "new", "adjective"),
    (["eld", "elde", "oold", "olde"], "oold / elde", "old", "adjective"),
    (["trewe", "soth"], "trewe / soth", "true, faithful, sooth", "adjective"),
    (["lyf", "liif"], "lyf", "life", "noun"),
    (["deth", "deeth"], "deth", "death", "noun"),
    (["synne", "synnes"], "synne", "sin", "noun"),
    (["feith"], "feith", "faith, belief", "noun"),
    (["pees"], "pees", "peace", "noun"),
    (["grace"], "grace", "grace, favor", "noun"),
    (["merci", "mercy"], "merci", "mercy, compassion", "noun"),
    (["glorie"], "glorie", "glory", "noun"),
    (["soule", "soulis"], "soule", "soul, life", "noun"),
    (["herte", "hertis"], "herte", "heart", "noun"),
    (["hond", "hondis"], "hond", "hand", "noun"),
    (["foot", "feet"], "foot", "foot", "noun"),
    (["iye", "iyen", "eye", "eyen"], "iye / iyen", "eye, eyes", "noun"),
    (["ere", "eris"], "ere", "ear", "noun"),
    (["heed", "hed"], "heed", "head", "noun"),
    (["bodi", "body"], "bodi", "body", "noun"),
    (["blood", "blod"], "blood", "blood", "noun"),
    (["breed", "loof", "looues"], "breed / loof", "bread, loaf", "noun"),
    (["wyn", "wiyn"], "wyn", "wine", "noun"),
    (["hous", "hows"], "hous", "house", "noun"),
    (["temple"], "temple", "temple", "noun"),
    (["citee", "citees"], "citee", "city", "noun"),
    (["wey", "weye", "weies"], "wey", "way, road, path", "noun"),
    (["hil", "hillis", "mount"], "hil / mount", "hill, mountain", "noun"),
    (["stoon", "ston", "stoones"], "stoon", "stone, rock", "noun"),
    (["tree", "trees"], "tree", "tree, wood", "noun"),
    (["fuyr", "fier", "fir"], "fuyr", "fire", "noun"),
    (["wynd", "wyndis"], "wynd", "wind", "noun"),
    (["salm", "psalm"], "salm", "psalm", "noun"),
    (["amen"], "amen", "amen, truly", "particle"),
    (["alleluya"], "alleluya", "Alleluia (praise the LORD)", "interjection"),
    # High-frequency Wycliffe words & biblical proper names
    (["a", "an"], "a / an", "a, an (indefinite article)", "article"),
    (["thing", "thingis", "thyng", "thyngis"], "thing", "thing, matter, deed", "noun"),
    (["out", "oute"], "out", "out, forth", "adverb"),
    (["these", "thise"], "these", "these", "demonstrative"),
    (["dai", "daies", "dayes"], "dai", "day, days", "noun"),
    (["ayens", "agens", "ayen"], "ayens / ayen", "against; again, back", "preposition"),
    (["therof", "therynne", "therto", "therwith", "therbi", "therfro"], "therof", "thereof, therein, thereto", "adverb"),
    (["doun", "down"], "doun", "down", "adverb"),
    (["awei", "away", "awey"], "awei", "away", "adverb"),
    (["forth"], "forth", "forth, forward, out", "adverb"),
    (["bifor", "bifore", "before"], "bifore", "before, in front of", "preposition"),
    (["aftir", "after"], "aftir", "after, according to", "preposition"),
    (["silf", "self", "himsilf", "hymsilf", "themsilf", "hemsilf", "mysilf", "thisilf"], "silf", "self (himself, myself, themselves)", "pronoun"),
    (["togidere", "togider", "togidre"], "togidere", "together", "adverb"),
    (["yyue", "yyueth", "yyuen", "yaf", "youun"], "yyuen", "to give (OE giefan)", "verb"),
    (["ful", "full", "fulli"], "ful", "full, very, fully", "adjective"),
    (["whether", "whethir"], "whether", "whether", "conjunction"),
    (["yeer", "yeeris", "yer", "yeris"], "yeer", "year, years", "noun"),
    (["ony", "eny", "any"], "ony", "any", "pronoun"),
    (["more", "moore", "mo"], "more", "more, greater", "adverb"),
    (["hundrid", "hundred", "hundridis"], "hundrid", "hundred", "numeral"),
    (["thousynde", "thousand", "thousyndis"], "thousynde", "thousand", "numeral"),
    (["o"], "O", "O! (vocative interjection)", "interjection"),
    (["lijf", "lyf", "liif"], "lijf", "life", "noun"),
    (["drede", "dredde", "dredden", "dredith", "dredeful"], "drede", "fear, dread, reverence; to fear", "noun / verb"),
    (["vois", "voys", "voices"], "vois", "voice, sound", "noun"),
    (["deed", "deede", "dede"], "deed", "dead; deed", "adjective"),
    (["siyt", "siyte", "sight"], "siyt", "sight, vision, presence", "noun"),
    (["yede", "yeden"], "yeden", "went (ME past tense of goon, OE ēode)", "verb"),
    (["seruaunt", "seruauntis", "seruant"], "seruaunt", "servant, bondservant", "noun"),
    (["weie", "weies", "wey"], "weie", "way, road, path", "noun"),
    (["israel", "israels"], "Israel", "Israel", "proper noun"),
    (["dauid", "dauith"], "Dauid", "David", "proper noun"),
    (["jerusalem", "ierusalem"], "Jerusalem", "Jerusalem", "proper noun"),
    (["juda", "iuda", "judas"], "Juda", "Judah, Judas", "proper noun"),
    (["moises", "moyses"], "Moises", "Moses", "proper noun"),
    (["egipt", "egypt"], "Egipt", "Egypt", "proper noun"),
    (["jhesu", "jhesus", "iesu", "iesus"], "Jhesu", "Jesus", "proper noun"),
    (["abraham", "abram"], "Abraham", "Abraham", "proper noun"),
    (["jacob", "iacob"], "Jacob", "Jacob, James", "proper noun"),
    (["isaac", "ysaac"], "Isaac", "Isaac", "proper noun"),
    (["saul"], "Saul", "Saul", "proper noun"),
    (["salomon", "solomon"], "Salomon", "Solomon", "proper noun"),
    (["aaron"], "Aaron", "Aaron", "proper noun"),
    (["joseph", "ioseph"], "Joseph", "Joseph", "proper noun"),
    (["babiloyne", "babilon"], "Babiloyne", "Babylon", "proper noun"),
    (["petir", "petre", "peter"], "Petir", "Peter", "proper noun"),
    (["poul", "paul"], "Poul", "Paul", "proper noun"),
    (["joon", "iohn", "john"], "Joon", "John", "proper noun"),
    (["marie", "mary"], "Marie", "Mary", "proper noun"),
    (["galilee", "galile"], "Galilee", "Galilee", "proper noun"),
    (["judee", "iudee"], "Judee", "Judea", "proper noun"),
    (["farisees", "fariseis"], "Farisees", "Pharisees", "proper noun"),
]


def norm_me(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def load_english_verses(book, ch):
    p = os.path.join(DATA_DIR, book, f"{ch}.json")
    if not os.path.exists(p):
        return {}
    data = json.load(open(p, "r", encoding="utf-8"))
    return {str(row[0]): row[2] for row in data if len(row) >= 3}


def load_modern_english_dict():
    words = set()
    p = "/usr/share/dict/words"
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                w = line.strip().lower()
                if len(w) >= 2 and w.isalpha():
                    words.add(w)
    return words


def normalize_me_to_modern(w, eng_dict):
    """Map a Middle English spelling to a verified Modern English word if unambiguous."""
    if w in eng_dict:
        return w
    cands = []
    # Common systematic Middle English -> Modern English spelling shifts
    base = w.replace("ij", "i").replace("sch", "sh")
    cands.append(base)
    cands.append(base.replace("y", "i"))
    # Verb & plural endings
    if base.endswith("is") and len(base) > 3:
        cands.extend([base[:-2] + "s", base[:-2] + "es", base[:-2]])
    if base.endswith("ith") and len(base) > 4:
        cands.extend([base[:-3] + "s", base[:-3] + "es", base[:-3] + "e", base[:-3]])
    if base.endswith("eth") and len(base) > 4:
        cands.extend([base[:-3] + "s", base[:-3] + "es", base[:-3] + "e", base[:-3]])
    if base.endswith("ide") and len(base) > 4:
        cands.extend([base[:-3] + "ed", base[:-3] + "d", base[:-3] + "e", base[:-3]])
    if base.endswith("ede") and len(base) > 4:
        cands.extend([base[:-3] + "ed", base[:-3] + "e", base[:-3]])
    if base.endswith("ynge") and len(base) > 5:
        cands.extend([base[:-4] + "ing", base[:-4] + "e", base[:-4]])
    if base.endswith("inge") and len(base) > 5:
        cands.extend([base[:-4] + "ing", base[:-4]])
    if base.endswith("cioun") and len(base) > 6:
        cands.append(base[:-5] + "tion")
    if base.endswith("tioun") and len(base) > 6:
        cands.append(base[:-5] + "tion")
    if base.endswith("oun") and len(base) > 4:
        cands.append(base[:-3] + "on")
    if base.endswith("e") and len(base) > 3:
        cands.append(base[:-1])
    if "u" in base:
        cands.append(base.replace("u", "v"))
    if "ou" in base:
        cands.append(base.replace("ou", "ow"))
    if "oo" in base:
        cands.append(base.replace("oo", "o"))
    if "ee" in base:
        cands.append(base.replace("ee", "e"))
    if "ei" in base:
        cands.append(base.replace("ei", "ay"))
    if "iyt" in base:
        cands.append(base.replace("iyt", "ight"))
    if "yyt" in base:
        cands.append(base.replace("yyt", "ight"))
    if "uy" in base:
        cands.append(base.replace("uy", "igh"))
    for c in cands:
        if c in eng_dict and len(c) >= 2:
            return c
        c2 = c.replace("y", "i")
        if c2 in eng_dict and len(c2) >= 2:
            return c2
    return None


def main():
    os.makedirs(ENM_DIR, exist_ok=True)
    eng_dict = load_modern_english_dict()
    print(f"Loaded {len(eng_dict)} Modern English dictionary words.")
    lex = {}
    surf_map = {}
    next_id = 1

    for forms, hw, gl, pos in ME_GLOSSARY:
        lid = next_id
        next_id += 1
        lex[str(lid)] = [hw, gl, pos, "Wycliffe Middle English Bible (c. 1395)."]
        for f in forms:
            surf_map[norm_me(f)] = (lid, pos)

    HONEST_FB = 99999
    lex[str(HONEST_FB)] = [
        "Middle English",
        "Wycliffe Middle English word (tap Middle English Dictionary below)",
        "word",
        "John Wycliffe & John Purvey (c. 1395, translated from the Latin Vulgate).",
    ]

    mod_to_lid = {}
    auto_matched = 0

    def resolve_me(tok):
        nonlocal next_id, auto_matched
        nm = norm_me(tok)
        if not nm:
            return HONEST_FB, ""
        if nm in surf_map:
            return surf_map[nm]
        mod = normalize_me_to_modern(nm, eng_dict)
        if mod:
            if mod not in mod_to_lid:
                lid = next_id
                next_id += 1
                lex[str(lid)] = [
                    nm,
                    f"Modern English: “{mod}”",
                    "word",
                    f"Middle English spelling of “{mod}” (Wycliffe 1395).",
                ]
                mod_to_lid[mod] = lid
            surf_map[nm] = (mod_to_lid[mod], "ME")
            auto_matched += 1
            return mod_to_lid[mod], "ME"
        return HONEST_FB, "ME"

    wyc = json.load(open(WYCLIFFE_JSON, "r", encoding="utf-8"))
    books_json = json.load(open(os.path.join(DATA_DIR, "books.json"), "r", encoding="utf-8"))
    book_rank = {b["id"]: i for i, b in enumerate(books_json)}
    books_max_ch = {b["id"]: len(b["chapters"]) for b in books_json}

    chapters = defaultdict(lambda: defaultdict(list))
    ch_meta = {}
    matched = fallback = 0

    for b_obj in wyc["books"]:
        b_raw = b_obj["name"]
        if b_raw not in BOOK_MAP:
            continue
        t_book, book_name = BOOK_MAP[b_raw]

        for ch_obj in b_obj["chapters"]:
            raw_ch = int(ch_obj["chapter"])
            if b_raw == "Nehemiah":
                t_ch = 10 + raw_ch
                sub_label = f"Nehemiah {raw_ch} (2 Esdras {t_ch} · Wycliffe 1395)"
            elif b_raw == "Ezra":
                t_ch = raw_ch
                sub_label = f"Ezra {raw_ch} (2 Esdras {t_ch} · Wycliffe 1395)"
            elif b_raw == "Additional Psalm":
                t_ch = 151
                sub_label = "Psalm 151 (Wycliffe 1395)"
            else:
                t_ch = raw_ch
                sub_label = f"{book_name} {t_ch} (Wycliffe Middle English, c. 1395)"

            if t_ch > books_max_ch.get(t_book, 999):
                continue

            for v_obj in ch_obj["verses"]:
                v_num = int(v_obj["verse"])
                text = (v_obj.get("text") or "").replace("`", "").strip()
                if not text:
                    continue
                wlist = []
                for tok in text.split():
                    lid, m = resolve_me(tok)
                    if lid == HONEST_FB:
                        fallback += 1
                    else:
                        matched += 1
                    wlist.append([tok, lid, m])
                if wlist:
                    chapters[(t_book, t_ch)][v_num].extend(wlist)
                    ch_meta.setdefault((t_book, t_ch), (f"{book_name} {t_ch}", sub_label))

    index_chapters = []
    total_verses = 0
    for (t_book, t_ch) in sorted(chapters.keys(), key=lambda x: (book_rank.get(x[0], 999), x[1])):
        out_dir = os.path.join(ENM_DIR, t_book)
        os.makedirs(out_dir, exist_ok=True)
        eng_map = load_english_verses(t_book, t_ch)
        verses = []
        for v_num in sorted(chapters[(t_book, t_ch)].keys()):
            verses.append([v_num, chapters[(t_book, t_ch)][v_num], eng_map.get(str(v_num), "")])
            total_verses += 1
        title, sub = ch_meta[(t_book, t_ch)]
        ch_data = {
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
            "note": "John Wycliffe & John Purvey’s Middle English Bible (c. 1395, translated from the Latin Vulgate — complete OT, Apocrypha, and NT).",
            "verses": verses,
        }
        with open(os.path.join(out_dir, f"{t_ch}.json"), "w", encoding="utf-8") as f:
            json.dump(ch_data, f, ensure_ascii=False, separators=(",", ":"))
        index_chapters.append({
            "key": f"{t_book}/{t_ch}",
            "book": t_book,
            "ch": str(t_ch),
            "title": title,
            "sub": sub,
        })

    idx_obj = {
        "lang": "enm",
        "name": "Middle English (Wycliffe, c. 1395)",
        "dir": "ltr",
        "chapters": index_chapters,
    }
    with open(os.path.join(ENM_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx_obj, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(ENM_DIR, "lex.json"), "w", encoding="utf-8") as f:
        json.dump(lex, f, ensure_ascii=False, separators=(",", ":"))

    tot = matched + fallback
    pct = 100.0 * matched / tot if tot else 0.0
    print("DONE Step 4 (Middle English Wycliffe 1395 Full Bible + Apocrypha):")
    print(f"  Chapters written: {len(index_chapters)} ({total_verses} verses)")
    print(f"  Total words:      {tot} (glossary matched: {matched} = {pct:.1f}%, honest fallback: {fallback})")
    print(f"  Total lemmas:     {len(lex)}")


if __name__ == "__main__":
    main()
