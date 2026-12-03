#!/usr/bin/env python3
"""
Harper & Weidner (1889) Audit & Alignment for Workbook Lessons 21–30 (John 2:1–4:54).
Strictly follows ~/.gemini/config/skills/harper-audit/SKILL.md:
  1. chartExtra: ONLY Harper's printed '3. Forms for Special Study' tables with English meanings.
  2. words: Exact Harper '6. Vocabulary A' lists (no extra words, nothing omitted).
  3. rules: 3–4 crisp rules from Harper's Observations & Principles of Syntax (14–31).
  4. practice (+ choices/writes): Verbatim Harper Greek->English & English->Greek exercises.
  5. clauses: Flexible Greek word-order chunks on every English->Greek sentence tile exercise,
     validated with exact token-multiset assertions.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UNIT_JSON = os.path.join(ROOT, "workbook", "data", "unit1.json")
DATA_JS = os.path.join(ROOT, "workbook", "js", "data.js")


def gk_en(pid, ref, greek, answer, distractors, yes=None, no=None):
    return {
        "id": pid,
        "kind": "choose",
        "ref": ref,
        "greek": greek,
        "prompt": "Translate into English:",
        "options": [answer] + distractors,
        "answer": answer,
        "yes": yes or f"Yes. {greek} = {answer}",
        "no": no or f"Check the Greek: {greek} = {answer}",
    }


def en_gk(pid, ref, english, target_words, clauses=None, extra_tiles=None):
    tiles = list(target_words) + (extra_tiles or [])
    ans = " ".join(target_words)
    item = {
        "id": pid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": "Translate into Greek:",
        "tiles": tiles,
        "target": target_words,
        "yes": f"Yes. {ans}.",
        "no": f"Order: {ans}.",
    }
    if clauses is not None:
        flat = [tok for clause in clauses for chunk in clause for tok in chunk]
        if sorted(flat) != sorted(target_words):
            raise ValueError(f"Token mismatch for {pid}: {flat} vs {target_words}")
        item["clauses"] = clauses
    return item


CHARTS = {
    "21": [
        {
            "value": "forms_21",
            "label": "Forms for Special Study",
            "columns": ["1st Decl. Fem. (-α)", "1st Decl. Masc. (-ης/-ας)", "Contracted & Indecl."],
            "rows": [
                ["ἡμέρα (day)", "μαθηταί (disciples)", "(συκέαν) συκῆν (fig-tree, acc.)"],
                ["ὥρα (hour)", "μετρητάς (firkins, acc. pl.)", "(συκέας) συκῆς (fig-tree, gen.)"],
                ["ὑδρίαι (water-jars)", "προφήτης (prophet)", "ἐν Κανᾷ (in Cana, indecl.)"],
                ["", "Μεσσίας (Messiah)", ""],
            ],
        }
    ],
    "22": [
        {
            "value": "forms_22",
            "label": "Forms for Special Study",
            "columns": ["1st Decl. Short -α", "Irregular 3rd Decl.", "Pres. / 2 Aor. Imperative", "1st Aorist Imperative"],
            "rows": [
                ["ἀλήθεια (truth, nom.)", "γυνή (woman, nom.)", "φέρετε (bear ye)", "εὐθύνατε (make straight)"],
                ["ἀληθείας (of truth, gen.)", "γυναικός (of woman, gen.)", "ἴδε (behold!)", "ποιήσατε (do ye)"],
                ["δόξα (glory, nom.)", "ὕδωρ (water, nom.)", "ἔρχου (come!)", "γεμίσατε (fill ye)"],
                ["δόξαν (glory, acc.)", "ὕδατος (of water, gen.)", "ἔρχεσθε (come ye)", "ἀντλήσατε (draw ye)"],
            ],
        }
    ],
    "23": [
        {
            "value": "forms_23",
            "label": "Forms for Special Study",
            "columns": ["ἐκ → ἐξ before Augment", "2nd Aorist (-βα-)", "Compound Augment"],
            "rows": [
                ["ἐξέβαλεν (he cast out, 2 aor.)", "κατέβη (he went down)", "ἀνέτρεψεν (he overthrew, 1 aor.)"],
                ["ἐξέχεεν (he poured out, 1 aor.)", "ἀνέβη (he went up)", "κατέλαβεν (he apprehended, 2 aor.)"],
            ],
        }
    ],
    "24": [
        {
            "value": "forms_24",
            "label": "Forms for Special Study",
            "columns": ["Ἱεροσόλυμα (Neut. Pl.)", "Imperfect Indicative (Continued Past)"],
            "rows": [
                ["ἐξ Ἱεροσολύμων (from Jerusalem, gen.)", "ἔλεγεν (he was speaking)"],
                ["εἰς Ἱεροσόλυμα (to Jerusalem, acc.)", "ἐποίει (he was doing)"],
                ["ἐν τοῖς Ἱεροσολύμοις (in Jerusalem, dat.)", "ἐπίστευεν (he was trusting)"],
                ["", "ἐγίνωσκεν (he was knowing)"],
            ],
        }
    ],
    "25": [
        {
            "value": "forms_25",
            "label": "Forms for Special Study",
            "columns": ["Contracted Present", "2nd Aorist Infinitives"],
            "rows": [
                ["ποιεῖς for ποιέεις (thou doest)", "ἰδεῖν for ἰδέεν (to see)"],
                ["ποιεῖν for ποιέεεν (to do)", "εἰσελθεῖν for εἰσελθέεν (to enter in)"],
                ["πνεῖ for πνέει (it blows)", "γενέσθαι (to become, mid.)"],
            ],
        }
    ],
    "26": [
        {
            "value": "forms_26",
            "label": "Forms for Special Study",
            "columns": ["Present vs. Future", "Perfect Active", "Perfect Passive / Active"],
            "rows": [
                ["πιστεύετε (ye believe)", "ἑωράκαμεν (we have seen)", "κέκριται (he has been judged)"],
                ["πιστεύσετε (ye will believe)", "ἀναβέβηκεν (he has ascended)", "πεπίστευκεν (he has believed)"],
            ],
        }
    ],
    "27": [
        {
            "value": "forms_27",
            "label": "Forms for Special Study",
            "columns": ["Periphrastic Construction", "Meaning"],
            "rows": [
                ["ἐστὶν εἰργασμένα (3:21)", "they have been wrought"],
                ["ἦν βαπτίζων (1:28; 3:23)", "he was baptizing"],
                ["ἦν βεβλημένος (3:24)", "he had been cast"],
                ["ἀπεσταλμένος εἰμί (3:28)", "I have been sent"],
                ["γεγραμμένον ἐστίν (2:17)", "it is written"],
            ],
        }
    ],
    "28": [
        {
            "value": "forms_28",
            "label": "Forms for Special Study",
            "columns": ["δίδωμι (give)", "δίδωμι (cont.)", "φημί / ἵστημι", "τίθημι / γινώσκω"],
            "rows": [
                ["δίδωμι (I give)", "δῶμεν (we may give)", "φημί (I say)", "τίθημι (I place)"],
                ["δίδωσι(ν) (he gives)", "δός (give!)", "ἔφη (he said)", "τίθησι(ν) (he places)"],
                ["δώσω (I shall give)", "δέδωκε(ν) (he has given)", "ἵστημι (I stand)", "ἔγνω (he knew)"],
                ["ἔδωκε(ν) (he gave)", "ἐδόθη (was given)", "ἱστήκει (was standing)", ""],
                ["", "ᾖ δεδομένον (may have been given)", "ἑστηκώς (standing)", ""],
            ],
        }
    ],
    "29": [
        {
            "value": "forms_29",
            "label": "Forms for Special Study",
            "columns": ["Contracted Imperfect", "Vowel & Liquid Future", "Adverbs (-ως / -δε)"],
            "rows": [
                ["ἐποίεε → ἐποίει (he was doing)", "διψήσει (he shall thirst)", "καλῶς (well)"],
                ["ἐλάλεε → ἐλάλει (he was speaking)", "προσκυνήσουσιν (they shall worship)", "ἀληθῶς (truly)"],
                ["ἠρώταον → ἠρώτων (they were asking)", "ἀναγγελέει → ἀναγγελεῖ (he will declare)", "ἐνθάδε (hither)"],
            ],
        }
    ],
    "30": [
        {
            "value": "forms_30",
            "label": "Forms for Special Study",
            "columns": ["Irregular / Compound Forms", "Irregular / Compound Forms", "Irregular / Compound Forms"],
            "rows": [
                ["ἦλθεν (he came)", "καταβῇ (he may go down)", "ἐπύθετο (he inquired)"],
                ["ἑωρακότες (having seen)", "ἀποθανεῖν (to die)", "ἔσχεν (he had)"],
                ["ἀφῆκεν (he left)", "ἔγνω (he knew)", "ζήσεται / ζῇ (he lives)"],
            ],
        }
    ],
}

VOCAB = {
    "21": [
        ["ἀνά", "up to, apiece"],
        ["γάμος, -ου, ὁ", "marriage-feast"],
        ["γυνή, γυναικός, ἡ", "woman"],
        ["διάκονος, -ου, ὁ", "servant"],
        ["ἐκεῖ", "there (adv.)"],
        ["ἕξ", "six"],
        ["ἔχω", "I have"],
        ["ἤ", "or (conj.)"],
        ["ἥκω", "I have come, am come"],
        ["καθαρισμός, -οῦ, ὁ", "purification"],
        ["Κανᾶ (indecl.)", "Cana"],
        ["κεῖμαι", "I lie (down)"],
        ["λίθινος, -η, -ον", "of stone"],
        ["μετρητής, -οῦ, ὁ", "measurer, firkin"],
        ["μήτηρ, μητρός, ἡ", "mother"],
        ["οἶνος, -ου, ὁ", "wine"],
        ["ὅστις, ἥτις, ὅ τι", "whoever, whatever"],
        ["οὔπω", "not yet"],
        ["ποιέω, -ῶ", "I do, make"],
        ["τρεῖς, τρία", "three"],
        ["τρίτος, -η, -ον", "third"],
        ["ὑδρία, -ας, ἡ", "water-jar"],
        ["ὑστερέω, -ῶ", "I fail, lack"],
        ["χωρέω, -ῶ", "I hold, contain"],
    ],
    "22": [
        ["ἀντλέω, -ῶ", "draw up"],
        ["ἄνω", "up, above"],
        ["ἄρτι", "now"],
        ["ἀρχιτρίκλινος, -ου, ὁ", "ruler-of-feast"],
        ["γεμίζω", "fill"],
        ["γεύομαι", "taste"],
        ["ἐλάσσων, -ον", "less, worse"],
        ["ἕως", "up to, until"],
        ["ἕως ἄνω", "up to the brim"],
        ["ἤνεγκα", "1 aor. of φέρω"],
        ["καλός, -ή, -όν", "good"],
        ["μεθύσκω", "drink freely, am drunk"],
        ["νυμφίος, -ου, ὁ", "bridegroom"],
        ["νῦν", "now"],
        ["ὅταν", "whenever"],
        ["τηρέω, -ῶ", "keep"],
        ["τίθημι", "place, set"],
        ["φέρω", "bear, carry"],
    ],
    "23": [
        ["ἀνατρέπω", "overthrow"],
        ["ἀναστρέφω", "overturn"],
        ["βοῦς, βοός, ὁ, ἡ", "ox, cow"],
        ["ἐγγύς", "near"],
        ["ἐκβάλλω", "cast out"],
        ["ἐκχέω", "pour out"],
        ["ἐμπόριον, -ου, τό", "mart"],
        ["ἐντεῦθεν", "hence"],
        ["ἱερόν, -οῦ, τό", "temple"],
        ["κάθημαι", "sit down"],
        ["Καφαρναούμ (indecl.)", "Capernaum"],
        ["κέρμα, -τος, τό", "money"],
        ["κερματιστής, -οῦ, ὁ", "money-changer"],
        ["κολλυβιστής, -οῦ, ὁ", "money-changer"],
        ["μετά (with acc.)", "after"],
        ["μή", "not"],
        ["πάσχα, τό (indecl.)", "passover"],
        ["πολύς, πολλή, πολύ", "much; plur., many"],
        ["πρόβατον, -ου, τό", "sheep"],
        ["πωλέω, -ῶ", "sell, trade"],
        ["σχοινίον, -ου, τό", "cord, rope"],
        ["τέ", "and; τέ … καί, both … and"],
        ["τράπεζα, -ης, ἡ", "table"],
        ["φραγέλλιον, -ου, τό", "scourge"],
    ],
    "24": [
        ["αὑτοῦ", "of himself"],
        ["γραφή, -ῆς, ἡ", "writing"],
        ["δεικνύω", "show"],
        ["ἐγείρω", "raise up"],
        ["ἑορτή, -ῆς, ἡ", "feast"],
        ["ἔτος, ἔτους, τό", "year"],
        ["ζῆλος, -ου, ὁ", "zeal"],
        ["θεωρέω, -ῶ", "behold"],
        ["κατεσθίω", "eat, consume"],
        ["καταφάγομαι", "I will eat"],
        ["λύω", "loose, destroy"],
        ["μιμνήσκω", "remind"],
        ["ναός, -οῦ, ὁ", "temple"],
        ["νεκρός, -ά, -όν", "dead"],
        ["οἰκοδομέω, -ῶ", "build"],
        ["σῶμα, -τος, τό", "body"],
        ["τεσσεράκοντα", "forty"],
        ["χρεία, -ας, ἡ", "need"],
    ],
    "25": [
        ["ἄνωθεν", "anew, from above"],
        ["ἄρχων, -οντος, ὁ", "ruler"],
        ["βασιλεία, -ας, ἡ", "kingdom"],
        ["γέρων, -οντος, ὁ", "old man"],
        ["δεῖ", "it is necessary"],
        ["δεύτερος, -έρα, -ερον", "second"],
        ["δεύτερον (adv.)", "a second time"],
        ["ἐάν", "if (perchance)"],
        ["ἐὰν μή", "except, unless"],
        ["εἰσέρχομαι", "enter in"],
        ["ἐλήλυθα", "perf. of ἔρχομαι"],
        ["θαυμάζω", "wonder, marvel"],
        ["κοιλία, -ας, ἡ", "womb"],
        ["μετά", "with gen., with; with acc., after"],
        ["Νικόδημος, -ου, ὁ", "Nicodemus"],
        ["νύξ, νυκτός, ἡ", "night"],
        ["οὕτως", "thus"],
        ["πνέω", "breathe, blow"],
        ["ὑπάγω", "go away"],
    ],
    "26": [
        ["ἀγαπάω, -ῶ", "love"],
        ["αἰώνιος, -ος, -ον", "eternal"],
        ["ἀπόλλυμι", "destroy; mid., perish"],
        ["ἐπίγειος, -ος, -ον", "earthly"],
        ["ἐπουράνιος, -ος, -ον", "heavenly"],
        ["ἤδη (adv.)", "already"],
        ["κρίνω", "judge"],
        ["ὄφις, -εως, ὁ", "serpent"],
        ["σῴζω", "save"],
        ["ὑψόω, -ῶ", "lift up"],
        ["ὥστε", "so that"],
    ],
    "27": [
        ["Αἰνών, ἡ (indecl.)", "Aenon"],
        ["ἀληθής, -ής, -ές", "true"],
        ["ἀπειθέω, -ῶ", "disobey, refuse belief"],
        ["αὐξάνω", "increase"],
        ["γῆ, γῆς, ἡ", "land, earth"],
        ["διατρίβω", "tarry, sojourn"],
        ["ἐλαττόω, -ῶ", "make less"],
        ["ἐλέγχω", "reprove, convict"],
        ["ἐμός, -ή, -όν", "my"],
        ["ἐπάνω", "above"],
        ["ἐργάζομαι", "work"],
        ["ἤ (conj.)", "than"],
        ["ζήτησις, -εως, ἡ", "questioning"],
        ["κρίσις, -εως, ἡ", "judgment"],
        ["μᾶλλον (adv.)", "more"],
        ["μέτρον, -ου, τό", "measure"],
        ["μισέω, -ῶ", "hate"],
        ["νύμφη, -ης, ἡ", "bride"],
        ["ὀργή, -ῆς, ἡ", "wrath"],
        ["παραγίνομαι", "come near"],
        ["πληρόω, -ῶ", "fill, fulfil"],
        ["πονηρός, -ά, -όν", "evil, bad"],
        ["πράσσω", "practise"],
        ["ῥῆμα, -τος, τό", "word"],
        ["Σαλείμ, τό (indecl.)", "Salim"],
        ["σκότος, -ους, τό", "darkness"],
        ["σφραγίζω", "seal"],
        ["φαῦλος, -η, -ον", "evil, bad"],
        ["φίλος, -ου, ὁ", "friend"],
        ["φυλακή, -ῆς, ἡ", "prison"],
        ["χαίρω", "rejoice"],
        ["χαρά, -ᾶς, ἡ", "joy"],
        ["χείρ, χειρός, ἡ", "hand"],
    ],
    "28": [
        ["ἀγοράζω", "buy"],
        ["αἰών, -ῶνος, ὁ", "age, eternity"],
        ["αἰώνιος, -α, -ον", "eternal"],
        ["αἰτέω, -ῶ", "ask"],
        ["ἅλλομαι", "spring up"],
        ["ἄντλημα, -τος, τό", "bucket"],
        ["ἀπέρχομαι", "go away"],
        ["ἀφίημι", "leave, go away"],
        ["βαθύς, -εῖα, -ύ", "deep"],
        ["διέρχομαι", "go through"],
        ["διψάω, -ῶ", "thirst"],
        ["δωρεά, -ᾶς, ἡ", "gift"],
        ["ἕκτος, -η, -ον", "sixth"],
        ["ζάω, -ῶ", "am alive"],
        ["θρέμμα, -τος, τό", "flock, cattle"],
        ["Ἰακώβ, ὁ (indecl.)", "Jacob"],
        ["Ἰωσήφ, ὁ (indecl.)", "Joseph"],
        ["καθέζομαι", "sit down"],
        ["καίτοιγε", "although"],
        ["κοπιάω, -ῶ", "grow weary, labor"],
        ["ὁδοιπορία, -ας, ἡ", "journey"],
        ["οὔτε … καί", "neither … and"],
        ["πηγή, -ῆς, ἡ", "fountain, well"],
        ["πίνω", "drink"],
        ["πλείων, -ονος, πλεῖον", "more"],
        ["πλησίον (adv.)", "near"],
        ["Σαμαρείτης, -ου, ὁ", "a Samaritan"],
        ["Σαμαρεῖτις, -ιδος, ἡ", "a Samaritan woman"],
        ["Σαμάρεια, -ας, ἡ", "Samaria"],
        ["συγχράομαι, -ῶμαι", "have dealings with"],
        ["Συχάρ, ἡ (indecl.)", "Sychar"],
        ["τροφή, -ῆς, ἡ", "food"],
        ["φρέαρ, -ατος, τό", "a well"],
        ["χωρίον, -ου, τό", "field"],
    ],
    "29": [
        ["ἀλλήλων", "one another"],
        ["ἄλλος, -η, -ο", "another"],
        ["ἀναγγέλλω", "declare"],
        ["ἅπας, -ασα, -αν", "all"],
        ["βρῶμα, -τος, τό", "food, meat"],
        ["βρῶσις, -εως, ἡ", "food, meat"],
        ["δεῦτε (adv.)", "come here"],
        ["εἴρηκα", "I have said"],
        ["ἐνθάδε", "hither"],
        ["ἐπαίρω", "lift up, raise"],
        ["ἔτι", "yet, still"],
        ["θερίζω", "reap"],
        ["θερισμός, -οῦ, ὁ", "harvest"],
        ["καλῶς", "well"],
        ["καρπός, -οῦ, ὁ", "fruit"],
        ["κόπος, -ου, ὁ", "labor"],
        ["λαλιά, -ᾶς, ἡ", "speech"],
        ["λευκός, -ή, -όν", "white"],
        ["μέντοι", "but yet"],
        ["μεταξύ", "meanwhile"],
        ["μηδέ", "and not, neither"],
        ["μήτι", "interrogative expecting 'no'"],
        ["μισθός, -οῦ, ὁ", "reward"],
        ["ὁμοῦ", "together"],
        ["ὄρος, -ους, τό", "mountain"],
        ["οὐκέτι", "no longer"],
        ["οὔτε … οὔτε", "neither … nor"],
        ["ὀφθαλμός, -οῦ, ὁ", "eye"],
        ["πέντε", "five"],
        ["προσκυνέω, -ῶ", "worship"],
        ["προσκυνητής, -οῦ, ὁ", "worshiper"],
        ["σός, σή, σόν", "thy"],
        ["σπείρω", "sow"],
        ["συνάγω", "gather"],
        ["σωτήρ, -ῆρος, ὁ", "saviour"],
        ["σωτηρία, -ας, ἡ", "salvation"],
        ["τελειόω, -ῶ", "complete, accomplish"],
        ["τετράμηνος, -ος, -ον", "of four months"],
        ["τοιοῦτος", "such"],
        ["τόπος, -ου, ὁ", "place"],
        ["χώρα, -ας, ἡ", "field"],
    ],
    "30": [
        ["ἀποθνῄσκω", "die"],
        ["ἀσθενέω, -ῶ", "am sick, weak"],
        ["βασιλικός, -ή, -όν", "royal"],
        ["βασιλικός, -οῦ, ὁ", "king's officer"],
        ["δέχομαι", "receive"],
        ["δοῦλος, -ου, ὁ", "servant"],
        ["ἕβδομος, -η, -ον", "seventh"],
        ["ἐκεῖθεν", "thence"],
        ["ἐχθές (adv.)", "yesterday"],
        ["ἤδη", "now, already"],
        ["ἰάομαι, -ῶμαι", "heal, cure"],
        ["κομψότερον (adv.)", "better"],
        ["κομψότερον ἔχω", "am better"],
        ["μέλλω", "am about to do anything"],
        ["οἰκία, -ας, ἡ", "house"],
        ["ὅλος, -η, -ον", "whole"],
        ["παιδίον, -ου, τό", "child"],
        ["παῖς, παιδός, ὁ", "child"],
        ["πατρίς, -ίδος, ἡ", "one's native country"],
        ["πορεύομαι", "go, depart"],
        ["πρίν", "before that"],
        ["πυνθάνομαι", "inquire"],
        ["πυρετός, -οῦ, ὁ", "fever"],
        ["τέρας, -ατος, τό", "wonder"],
        ["τιμή, -ῆς, ἡ", "honor"],
        ["ὑπαντάω, -ῶ", "meet"],
    ],
}

RULES = {
    "21": [
        {
            "title": "Verb Agreement with Compound Subjects (Principle 14)",
            "rule": "When a verb has two or more subjects, it often agrees with the nearest one (ἐκλήθη δὲ καὶ ὁ Ἰησοῦς καὶ οἱ μαθηταὶ αὐτοῦ, 2:2).",
        },
        {
            "title": "Genitive Absolute (ὑστερήσαντος οἴνου)",
            "rule": "A noun and participle in the genitive, grammatically independent of the main clause, form a genitive absolute: ὑστερήσαντος οἴνου, when wine failed.",
        },
        {
            "title": "1st Declension Patterns (-α after ε/ι/ρ, -ης/-ας, Contracted)",
            "rule": "In the 1st declension, α remains after ε, ι, ρ (ἡμέρα, ὥρα, ὑδρία); masculines end in -ης or -ας (μετρητής, προφήτης); nouns in -έα contract (συκῆ, συκῆς).",
        },
        {
            "title": "Indefinite Relative ὅ τι ἄν + Subjunctive",
            "rule": "ὅ τι (neut. of ὅστις, whatever) with ἄν and the subjunctive expresses a general condition: ὅ τι ἂν λέγῃ ὑμῖν, ποιήσατε (whatever he may say to you, do it).",
        },
    ],
    "22": [
        {
            "title": "Article Standing Alone for a Person (Principle 15)",
            "rule": "The article often stands without a noun, referring back to someone just mentioned: οἱ δὲ ἤνεγκαν (and they brought it).",
        },
        {
            "title": "πᾶς Without the Article = 'Every' (Principle 16)",
            "rule": "In the singular without the article, πᾶς means 'every' (πᾶς ἄνθρωπος πρῶτον τὸν καλὸν οἶνον τίθησιν, every man sets out the good wine first).",
        },
        {
            "title": "Present vs. Aorist Imperative Aspect",
            "rule": "In the imperative, tense marks aspect rather than time: the present (φέρετε) views action as ongoing, while the aorist (γεμίσατε, ἀντλήσατε, ποιήσατε) views it as a single completed act.",
        },
        {
            "title": "Short -α in 1st Declension & Verbs in -μι",
            "rule": "A few 1st-declension nouns keep short α in nom./acc. sing. (ἀλήθεια, δόξα). Verbs in -μι take -σι(ν) in 3rd pers. sing. present (τίθησιν, he places).",
        },
    ],
    "23": [
        {
            "title": "Substantive πάντες & Article as Possessive (Principles 17–18)",
            "rule": "Plural πάντες usually omits the article when 'all' stands alone (πάντας ἐξέβαλεν). Greek also uses the article where English uses an unemphatic possessive (τὰς τραπέζας ἀνέτρεψεν, their tables).",
        },
        {
            "title": "Augment in Compound Verbs (ἐξέβαλεν, ἀνέτρεψεν)",
            "rule": "In compound verbs, the augment follows the preposition. ἐκ becomes ἐξ before a vowel (ἐξ-έ-βαλεν), and prepositions ending in a vowel drop it before the augment (ἀν-έ-τρεψεν, κατ-έ-βη).",
        },
        {
            "title": "Second Aorist Built on the Simple Stem",
            "rule": "Primitive verbs often form a 2nd aorist directly from the simple stem (βαλ- → ἐξέβαλεν; βα- → κατέβη, ἀνέβη; εὑρ- → εὗρεν).",
        },
        {
            "title": "μή with the Imperative",
            "rule": "Prohibitions and commands always take μή rather than οὐ: μὴ ποιεῖτε τὸν οἶκον τοῦ πατρός μου οἶκον ἐμπορίου.",
        },
    ],
    "24": [
        {
            "title": "Intensive αὐτός vs. 3rd-Person Oblique Cases (Principles 19–20)",
            "rule": "In the nominative, αὐτός is always emphatic ('he himself': αὐτὸς γὰρ ἐγίνωσκεν). In the oblique cases (αὐτοῦ, αὐτῷ, αὐτόν), it serves as the ordinary 3rd-person pronoun ('his, him').",
        },
        {
            "title": "The Imperfect Tense (Continued Past Action)",
            "rule": "The imperfect exists only in the indicative, combines the augment with the present stem, and describes ongoing past action (ἔλεγεν, ἐποίει, ἐπίστευεν, ἐγίνωσκεν).",
        },
        {
            "title": "Liquid Future (ἐγερῶ, ἐγερεῖς)",
            "rule": "Liquid stems (λ, μ, ν, ρ) form the future by adding -έ- instead of -σ- and contracting: ἐγείρω → ἐγερῶ (I will raise up), ἐγερεῖς (thou wilt raise).",
        },
        {
            "title": "Ἱεροσόλυμα as Neuter Plural",
            "rule": "John consistently treats Ἱεροσόλυμα (Jerusalem) as a 2nd-declension neuter plural (ἐξ Ἱεροσολύμων, εἰς Ἱεροσόλυμα, ἐν τοῖς Ἱεροσολύμοις).",
        },
    ],
    "25": [
        {
            "title": "Case of the Relative Pronoun (Principle 21)",
            "rule": "A relative pronoun agrees with its antecedent in gender and number, but takes its case from its role in its own clause (ταῦτα τὰ σημεῖα ἃ σὺ ποιεῖς).",
        },
        {
            "title": "μή with Imperative and Subjunctive (Principle 22)",
            "rule": "While οὐ negates statements in the indicative, μή is always used with imperatives and subjunctives (μὴ θαυμάσῃς; ἐὰν μή τις γεννηθῇ ἄνωθεν).",
        },
        {
            "title": "Contract Verbs & 2nd Aorist Infinitives",
            "rule": "Vowel verbs contract in the present and imperfect (ποιέειν → ποιεῖν, πνέει → πνεῖ). 2nd aorist infinitives accent the stem ending (ἰδεῖν, εἰσελθεῖν, γενέσθαι).",
        },
        {
            "title": "Impersonal δεῖ + Accusative & Infinitive",
            "rule": "δεῖ ('it is necessary', 3rd sing. only) takes an infinitive with its subject in the accusative (δεῖ ὑμᾶς γεννηθῆναι ἄνωθεν).",
        },
    ],
    "26": [
        {
            "title": "Subject of the Infinitive in the Accusative (Principle 23)",
            "rule": "Whenever the subject of an infinitive is expressed, it stands in the accusative case (οὕτως ὑψωθῆναι δεῖ τὸν υἱὸν τοῦ ἀνθρώπου, 3:14).",
        },
        {
            "title": "Future Stem (-σ-) vs. Present Stem",
            "rule": "The future active and middle add -σ- to the simple verb stem (πιστεύετε, ye believe → πιστεύσετε, ye will believe) and use the same personal endings as the present.",
        },
        {
            "title": "Perfect Active (-κα) vs. Perfect Middle/Passive (-μαι)",
            "rule": "The perfect active adds -κα to the reduplicated stem (ἀναβέβηκεν, πεπίστευκεν); the perfect middle/passive adds -μαι/-σαι/-ται directly (κέκριται, he has been judged).",
        },
        {
            "title": "Purpose (ἵνα + Subjunctive) vs. Result (ὥστε)",
            "rule": "ἵνα introduces purpose with the subjunctive (ἵνα ἔχῃ ζωὴν αἰώνιον; ἵνα σωθῇ ὁ κόσμος), while ὥστε expresses result ('so that he gave his only-begotten Son').",
        },
    ],
    "27": [
        {
            "title": "Demonstratives with the Article (Principles 24–25)",
            "rule": "Nouns modified by οὗτος (this) or ἐκεῖνος (that) nearly always take the article, with the demonstrative outside the article-noun pair (τὸν ναὸν τοῦτον; ταῦτα τὰ σημεῖα). A predicate noun separated from the demonstrative omits the article.",
        },
        {
            "title": "Periphrastic Tenses (εἰμί + Participle)",
            "rule": "New Testament Greek frequently pairs εἰμί with an anarthrous present or perfect participle to express a verbal tense: ἦν βαπτίζων (was baptizing), ἦν βεβλημένος (had been cast), ἐστὶν εἰργασμένα (have been wrought).",
        },
        {
            "title": "Compound Negatives Strengthen Negation",
            "rule": "When οὐ is followed by a compound negative (οὐ … οὐδέν, 3:27), Greek strengthens the denial rather than canceling it — translate with a single English negative.",
        },
        {
            "title": "Imperfect Middle/Passive (-όμην, -ετο, -οντο)",
            "rule": "Past-tense middle/passive endings on the present stem mark the imperfect: παρεγίνοντο (they were coming), ἐβαπτίζοντο (they were being baptized).",
        },
    ],
    "28": [
        {
            "title": "Questions with μή Expect 'No' (Principle 26)",
            "rule": "A question introduced by μή expects a negative answer (μὴ σὺ μείζων εἶ τοῦ πατρὸς ἡμῶν Ἰακώβ; 'You aren't greater than our father Jacob, are you?').",
        },
        {
            "title": "ἵνα + Subjunctive (Principle 27)",
            "rule": "The final conjunction ἵνα ('in order that') is regularly followed by the subjunctive (ἵνα τροφὰς ἀγοράσωσιν; ἵνα ἡ χαρὰ ἡμῶν ᾖ πεπληρωμένη).",
        },
        {
            "title": "Verbs in -μι (δίδωμι, τίθημι, ἵστημι)",
            "rule": "The -μι conjugation affects only the present and root 2nd aorist systems; the stem δο- appears across all 9 forms of δίδωμι in John 1–4 (δίδωσιν, δώσω, ἔδωκεν, δῶμεν, δός, δέδωκεν, ἐδόθη).",
        },
        {
            "title": "Contrary-to-Fact ἄν & Emphatic οὐ μή",
            "rule": "ἄν with a past indicative expresses a contrary-to-fact result (σὺ ἂν ᾔτησας … καὶ ἔδωκεν ἄν σοι, you would have asked and he would have given). Double negative οὐ μή gives emphatic denial ('shall never thirst').",
        },
    ],
    "29": [
        {
            "title": "Article with Abstract Nouns (Principle 28)",
            "rule": "Greek regularly places the article before abstract nouns (ἡ χάρις, ἡ ἀλήθεια, ἡ σωτηρία), where English usually omits 'the.'",
        },
        {
            "title": "μετά with Genitive vs. Accusative (Principle 29)",
            "rule": "μετά + genitive means 'with, among' (μετὰ γυναικὸς ἐλάλει), whereas μετά + accusative means 'after' in time or sequence (μετὰ ταῦτα).",
        },
        {
            "title": "Contract Imperfects & Liquid Futures",
            "rule": "Vowel verbs contract in the imperfect as well as the present (ἐλάλεε → ἐλάλει; ἠρώταον → ἠρώτων). Liquid verbs form the future with -έ- + contraction (ἀναγγελέει → ἀναγγελεῖ).",
        },
        {
            "title": "Adverbs in -ως and -δε",
            "rule": "Most Greek adverbs are formed from adjectives with -ως (καλῶς, well; ἀληθῶς, truly), while -δε marks motion toward a place (ἐνθάδε, hither).",
        },
    ],
    "30": [
        {
            "title": "Adjectives Used Alone as Nouns (Principle 30)",
            "rule": "An adjective with the article often stands alone as a substantive with the noun understood: ἐκ νεκρῶν (from the dead), ὁ βασιλικός (the royal official), οἱ Γαλιλαῖοι (the Galileans).",
        },
        {
            "title": "Uses of εἰς + Accusative (Principle 31)",
            "rule": "εἰς always governs the accusative and denotes motion into (εἰς τὴν Γαλιλαίαν), purpose/goal (εἰς μαρτυρίαν, εἰς ζωὴν αἰώνιον), or ethical trust (πιστεύω εἰς τὸν υἱόν).",
        },
        {
            "title": "Directional Prepositions & Adverb Suffixes",
            "rule": "Pair ἐκ + genitive ('out of') against εἰς + accusative ('into') and ἐν + dative ('in'). The suffix -θεν marks 'from a place' (ἐκεῖθεν, thence).",
        },
        {
            "title": "Irregular Principal Parts",
            "rule": "High-frequency verbs often build tenses from distinct stems: ἀποθνῄσκω → 2 aor. inf. ἀποθανεῖν; πυνθάνομαι → 2 aor. ἐπύθετο; ἔχω → 2 aor. ἔσχεν; ζάω contracts αε → η (ζῇ).",
        },
    ],
}

PRACTICE = {
    "21": [
        gk_en("h21_1", "Exercise 3.1", "Ἵνα μαρτυρήσῃ, ἵνα πάντες πιστεύσωσιν, ἵνα ἐρωτήσωσιν, ἵνα ἀπόκρισιν δῶμεν, ἵνα λύσω, ἵνα φανερωθῇ, ἂν ἴδῃς, ἂν λέγῃ.", "that he may witness, that all may believe, that they may ask, that we may give an answer, that I may loose, that he may be manifested, thou mayst see, he may say.", ["he witnessed, all believed, they asked, we gave an answer, I loosed, he was manifested.", "witnessing, believing, asking, giving an answer, loosing, being manifested.", "I witness, all believe, they ask, we give an answer, I loose, he manifests."]),
        gk_en("h21_2", "Exercise 3.2", "Οὐ ποιοῦμεν τὴν ἀλήθειαν.", "We do not do the truth.", ["We know the truth.", "They do not speak the truth.", "He does the truth."]),
        gk_en("h21_3", "Exercise 3.3", "Ἡ ἀλήθεια οὐκ ἔστιν ἐν ἡμῖν.", "The truth is not in us.", ["The truth is in him.", "The light is not in us.", "Grace and truth came to us."]),
        gk_en("h21_4", "Exercise 3.4", "Ἐν τούτῳ γινώσκομεν ὅτι ἐν αὐτῷ ἐσμέν.", "In this we know that we are in him.", ["In this we know that he is in us.", "We know that this is the truth.", "By this we believe that we know him."]),
        gk_en("h21_5", "Exercise 3.5", "Ἐφανέρωσεν τὴν δόξαν αὐτοῦ.", "He manifested his glory.", ["We beheld his glory.", "He manifested the signs.", "His glory was manifested to Israel."]),
        gk_en("h21_6", "Exercise 3.6", "Ἐπίστευσαν εἰς αὐτὸν οἱ μαθηταὶ αὐτοῦ.", "His disciples believed on him.", ["His disciples followed him.", "The servants believed his word.", "His mother and his disciples came to him."]),
        gk_en("h21_7", "Exercise 3.7", "Οὗτος ἦλθεν πρὸς αὐτὸν καὶ εἶπεν αὐτῷ· Ῥαββεί, οἴδαμεν ὅτι σὺ ὁ διδάσκαλος καὶ ὁ προφήτης εἶ.", "This one came to him and said to him, Rabbi, we know that thou art the teacher and the prophet.", ["He came to Jesus and said, Rabbi, where dost thou abide?", "The disciples came to him and said, Thou art the Son of God.", "This man answered him, We know that thou art a prophet from God."]),
        en_gk("h21_8", "Exercise 4(b).1", "On the third day the disciples came to the feast.", ["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ", "οἱ", "μαθηταὶ", "ἦλθον", "εἰς", "τὸν", "γάμον"], clauses=[[["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ"], ["οἱ", "μαθηταὶ"], ["ἦλθον"], ["εἰς", "τὸν", "γάμον"]]]),
        en_gk("h21_9", "Exercise 4(b).2", "The mother of this man does not believe on his name.", ["ἡ", "μήτηρ", "τούτου", "τοῦ", "ἀνθρώπου", "οὐ", "πιστεύει", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ"], clauses=[[["ἡ", "μήτηρ", "τούτου", "τοῦ", "ἀνθρώπου"], ["οὐ", "πιστεύει"], ["εἰς", "τὸ", "ὄνομα", "αὐτοῦ"]]]),
        en_gk("h21_10", "Exercise 4(b).3", "He has seen six water-jars, holding two firkins apiece.", ["ἑώρακεν", "ὑδρίας", "ἕξ,", "χωρούσας", "ἀνὰ", "μετρητὰς", "δύο"], clauses=[[["ἑώρακεν"], ["ὑδρίας", "ἕξ,"], ["χωρούσας", "ἀνὰ", "μετρητὰς", "δύο"]]]),
        en_gk("h21_11", "Exercise 4(b).4", "I saw him under the fig-tree, and I said to him, What have I to do with thee, O man?", ["εἶδον", "αὐτὸν", "ὑποκάτω", "τῆς", "συκῆς,", "καὶ", "εἶπον", "αὐτῷ,", "τί", "ἐμοὶ", "καὶ", "σοί,", "ἄνθρωπε;"], clauses=[[["εἶδον"], ["αὐτὸν"], ["ὑποκάτω", "τῆς", "συκῆς,"]], [["καὶ"]], [["εἶπον"], ["αὐτῷ,"]], [["τί", "ἐμοὶ", "καὶ", "σοί,"], ["ἄνθρωπε;"]]]),
        en_gk("h21_12", "Exercise 4(b).5", "He sees the heaven opened and the Son of man coming into the world.", ["βλέπει", "τὸν", "οὐρανὸν", "ἀνεῳγότα", "καὶ", "τὸν", "υἱὸν", "τοῦ", "ἀνθρώπου", "ἐρχόμενον", "εἰς", "τὸν", "κόσμον"], clauses=[[["βλέπει"], ["τὸν", "οὐρανὸν", "ἀνεῳγότα", "καὶ", "τὸν", "υἱὸν", "τοῦ", "ἀνθρώπου", "ἐρχόμενον", "εἰς", "τὸν", "κόσμον"]]]),
        en_gk("h21_13", "Exercise 4(b).6", "I saw three water-jars of stone set there.", ["εἶδον", "λίθινας", "ὑδρίας", "τρεῖς", "ἐκεῖ", "κειμένας"], clauses=[[["εἶδον"], ["λίθινας", "ὑδρίας", "τρεῖς"], ["ἐκεῖ"], ["κειμένας"]]]),
        en_gk("h21_14", "Exercise 4(b).7", "The servants came to his mother and said to her, Who is this man?", ["οἱ", "διάκονοι", "ἦλθον", "πρὸς", "τὴν", "μητέρα", "αὐτοῦ", "καὶ", "εἶπον", "αὐτῇ,", "τίς", "ἐστιν", "οὗτος", "ὁ", "ἄνθρωπος;"], clauses=[[["οἱ", "διάκονοι"], ["ἦλθον"], ["πρὸς", "τὴν", "μητέρα", "αὐτοῦ"]], [["καὶ"]], [["εἶπον"], ["αὐτῇ,"]], [["τίς"], ["ἐστιν"], ["οὗτος", "ὁ", "ἄνθρωπος;"]]]),
        en_gk("h21_15", "Exercise 4(b).8", "Jesus was called, and his mother, and his disciples.", ["ἐκλήθη", "ὁ", "Ἰησοῦς", "καὶ", "ἡ", "μήτηρ", "αὐτοῦ", "καὶ", "οἱ", "μαθηταὶ", "αὐτοῦ"], clauses=[[["ἐκλήθη"], ["ὁ", "Ἰησοῦς", "καὶ", "ἡ", "μήτηρ", "αὐτοῦ", "καὶ", "οἱ", "μαθηταὶ", "αὐτοῦ"]]]),
    ],
    "22": [
        gk_en("h22_1", "Exercise 4(b).1", "Γέμισον τὴν ὑδρίαν ταύτην ὕδατος.", "Fill this water-jar with water.", ["Fill the water-jars with water.", "Draw water from this water-jar.", "He filled the water-jar up to the brim."]),
        gk_en("h22_2", "Exercise 4(b).2", "Γεμίζει αὐτὴν ἕως ἄνω καὶ τῷ ἀνθρώπῳ φέρει.", "He fills it up to the brim and bears it to the man.", ["They filled them up to the brim and brought them.", "Fill it up to the brim and bear it to the ruler of the feast.", "He draws water and brings it to the bridegroom."]),
        gk_en("h22_3", "Exercise 4(b).3", "Ὁ ἀνὴρ οὗτος τὸ καλὸν ὕδωρ ἐγεύσατο.", "This man tasted the good water.", ["The ruler of the feast tasted the water that had become wine.", "This man kept the good wine until now.", "Every man sets out the good wine first."]),
        gk_en("h22_4", "Exercise 4(b).4", "Οἶδα πόθεν ἐστίν, ὁ δὲ διάκονος οὐκ οἶδεν.", "I know whence it is, but the servant does not know.", ["He did not know whence it was, but the servants knew.", "We know whence he is, and the disciples know.", "The servant knows whence the water is."]),
        gk_en("h22_5", "Exercise 4(b).5", "Ὁ μαθητὴς εἰς τὸ ὄνομα αὐτοῦ ἐπίστευσεν.", "The disciple believed on his name.", ["His disciples believed on him.", "The disciple bore witness to his name.", "Many believed on his name in Cana."]),
        gk_en("h22_6", "Exercise 4(b).6", "Ἐν Κανᾷ τὴν δόξαν αὐτοῦ ὁ Ἰησοῦς οὐκ ἐφανέρωσεν οὐδὲ τὰ σημεῖα ἐποίησεν.", "In Cana Jesus did not manifest his glory nor did he do the signs.", ["In Cana of Galilee Jesus manifested his glory and did this sign.", "Jesus manifested his glory to his disciples in Cana.", "In Cana the disciples saw his signs and believed."]),
        gk_en("h22_7", "Exercise 4(b).7", "Ἀπεκρίθη ἡ γυνὴ καὶ εἶπεν αὐτοῖς· Οὐκ ἔχω οἶνον.", "The woman answered and said to them, I have no wine.", ["His mother said to him, They have no wine.", "The bridegroom answered, I have kept the good wine.", "The woman said to him, Thou hast no bucket."]),
        gk_en("h22_8", "Exercise 4(b).8", "Ὁ λέγων ἐν τῷ φωτὶ εἶναι, ἐν τῇ σκοτίᾳ ἐστὶν ἕως ἄρτι.", "He who says he is in the light is in the darkness until now.", ["He who walks in the light is not in the darkness.", "The light shines in the darkness until now.", "He who says he knows the truth is in the light."]),
        en_gk("h22_9", "Exercise 5(b).1", "His disciples came unto him and remained with him that day.", ["οἱ", "μαθηταὶ", "αὐτοῦ", "ἦλθον", "πρὸς", "αὐτὸν", "καὶ", "ἔμειναν", "παρʼ", "αὐτῷ", "τὴν", "ἡμέραν", "ἐκείνην"], clauses=[[["οἱ", "μαθηταὶ", "αὐτοῦ"], ["ἦλθον"], ["πρὸς", "αὐτὸν"]], [["καὶ"]], [["ἔμειναν"], ["παρʼ", "αὐτῷ"], ["τὴν", "ἡμέραν", "ἐκείνην"]]]),
        en_gk("h22_10", "Exercise 5(b).2", "They heard the man speaking and they followed him.", ["ἤκουσαν", "τοῦ", "ἀνθρώπου", "λαλοῦντος", "καὶ", "ἠκολούθησαν", "αὐτῷ"], clauses=[[["ἤκουσαν"], ["τοῦ", "ἀνθρώπου", "λαλοῦντος"]], [["καὶ"]], [["ἠκολούθησαν"], ["αὐτῷ"]]]),
        en_gk("h22_11", "Exercise 5(b).3", "The bridegroom did not know the ruler-of-the-feast.", ["ὁ", "νυμφίος", "οὐκ", "ᾔδει", "τὸν", "ἀρχιτρίκλινον"], clauses=[[["ὁ", "νυμφίος"], ["οὐκ", "ᾔδει"], ["τὸν", "ἀρχιτρίκλινον"]]]),
        en_gk("h22_12", "Exercise 5(b).4", "The servant, he who drew the water, knew the woman.", ["ὁ", "διάκονος,", "ὁ", "ἠντληκὼς", "τὸ", "ὕδωρ,", "ᾔδει", "τὴν", "γυναῖκα"], clauses=[[["ὁ", "διάκονος,"], ["ὁ", "ἠντληκὼς", "τὸ", "ὕδωρ,"], ["ᾔδει"], ["τὴν", "γυναῖκα"]]]),
        en_gk("h22_13", "Exercise 5(b).5", "He has kept the good water until now.", ["τετήρηκεν", "τὸ", "καλὸν", "ὕδωρ", "ἕως", "ἄρτι"], clauses=[[["τετήρηκεν"], ["τὸ", "καλὸν", "ὕδωρ"], ["ἕως", "ἄρτι"]]]),
        en_gk("h22_14", "Exercise 5(b).6", "He manifested his glory, glory as of the only-begotten from the Father, full of grace, light, and truth.", ["ἐφανέρωσεν", "τὴν", "δόξαν", "αὐτοῦ,", "δόξαν", "ὡς", "μονογενοῦς", "παρὰ", "πατρός,", "πλήρης", "χάριτος,", "φωτός,", "καὶ", "ἀληθείας"], clauses=[[["ἐφανέρωσεν"], ["τὴν", "δόξαν", "αὐτοῦ,"]], [["δόξαν", "ὡς", "μονογενοῦς", "παρὰ", "πατρός,"]], [["πλήρης", "χάριτος,", "φωτός,", "καὶ", "ἀληθείας"]]]),
        en_gk("h22_15", "Exercise 5(b).7", "The King of men speaks to me.", ["ὁ", "βασιλεὺς", "τῶν", "ἀνθρώπων", "λαλεῖ", "μοι"], clauses=[[["ὁ", "βασιλεὺς", "τῶν", "ἀνθρώπων"], ["λαλεῖ"], ["μοι"]]]),
    ],
    "23": [
        gk_en("h23_1", "Exercise 4(b).1", "Μετὰ ταῦτα ἦλθεν ὁ Ἰησοῦς καὶ οἱ ἀδελφοὶ αὐτοῦ εἰς τὸν γάμον.", "After these things Jesus and his brothers came to the marriage-feast.", ["After this Jesus went down to Capernaum with his mother.", "Jesus and his disciples went up to Jerusalem for the feast.", "After these things his brothers came into the temple."]),
        gk_en("h23_2", "Exercise 4(b).2", "Καὶ ἔμεινεν ἐκεῖ δύο ἡμέρας.", "And he abode there two days.", ["And they abode there not many days.", "And he went down there for two days.", "And he abode with them that day."]),
        gk_en("h23_3", "Exercise 4(b).3", "Οἴδαμεν ὅτι οὗτός ἐστιν ἀληθῶς τὸ φῶς τοῦ κόσμου.", "We know that this one is truly the light of the world.", ["We know that this one is truly the Saviour of the world.", "They knew that he was a prophet from God.", "I know that he is the true light."]),
        gk_en("h23_4", "Exercise 4(b).4", "Πάντα ἐκ τοῦ ἱεροῦ ἐκβάλλει καὶ λέγει αὐτοῖς· Οὗτός ἐστιν ὁ οἶκος τοῦ θεοῦ.", "He casts all things out of the temple and says to them, This is the house of God.", ["He cast them all out of the temple, both the sheep and the oxen.", "Do not make my Father's house a house of merchandise.", "He overturned the tables in the temple of God."]),
        gk_en("h23_5", "Exercise 4(b).5", "Ὁ δὲ ποιῶν τὴν ἀλήθειαν ἔρχεται πρὸς τὸ φῶς.", "But he who does the truth comes to the light.", ["He who speaks the truth abides in the light.", "Every one who loves the light does the truth.", "He who does evil hates the light."]),
        gk_en("h23_6", "Exercise 4(b).6", "Ὁ θεὸς τὸν υἱὸν εἰς τὸν κόσμον ἀπέστειλεν.", "God sent the Son into the world.", ["The Son came from God into the world.", "God loved the world and gave his Son.", "God did not send the Son to judge the world."]),
        en_gk("h23_7", "Exercise 5(b).1", "After this he went up into Jerusalem.", ["μετὰ", "τοῦτο", "ἀνέβη", "εἰς", "Ἱεροσόλυμα"], clauses=[[["μετὰ", "τοῦτο"], ["ἀνέβη"], ["εἰς", "Ἱεροσόλυμα"]]]),
        en_gk("h23_8", "Exercise 5(b).2", "He drove out the oxen and the sheep, and those who sold doves.", ["ἐξέβαλεν", "τοὺς", "βόας", "καὶ", "τὰ", "πρόβατα,", "καὶ", "τοὺς", "τὰς", "περιστερὰς", "πωλοῦντας"], clauses=[[["ἐξέβαλεν"], ["τοὺς", "βόας", "καὶ", "τὰ", "πρόβατα,", "καὶ", "τοὺς", "τὰς", "περιστερὰς", "πωλοῦντας"]]]),
        en_gk("h23_9", "Exercise 5(b).3", "He overthrows their tables, and says to the money-changers, Why do you make my father's house a house of merchandise?", ["ἀνατρέπει", "τὰς", "τραπέζας", "αὐτῶν,", "καὶ", "λέγει", "τοῖς", "κολλυβισταῖς,", "τί", "ποιεῖτε", "τὸν", "οἶκον", "τοῦ", "πατρός", "μου", "οἶκον", "ἐμπορίου;"], clauses=[[["ἀνατρέπει"], ["τὰς", "τραπέζας", "αὐτῶν,"]], [["καὶ"]], [["λέγει"], ["τοῖς", "κολλυβισταῖς,"]], [["τί"], ["ποιεῖτε"], ["τὸν", "οἶκον", "τοῦ", "πατρός", "μου"], ["οἶκον", "ἐμπορίου;"]]]),
        en_gk("h23_10", "Exercise 5(b).4", "He made whips of cords.", ["ἐποίησεν", "φραγέλλια", "ἐκ", "σχοινίων"], clauses=[[["ἐποίησεν"], ["φραγέλλια", "ἐκ", "σχοινίων"]]]),
        en_gk("h23_11", "Exercise 5(b).5", "His disciples were called to the marriage-feast.", ["οἱ", "μαθηταὶ", "αὐτοῦ", "ἐκλήθησαν", "εἰς", "τὸν", "γάμον"], clauses=[[["οἱ", "μαθηταὶ", "αὐτοῦ"], ["ἐκλήθησαν"], ["εἰς", "τὸν", "γάμον"]]]),
        en_gk("h23_12", "Exercise 5(b).6", "Whatsoever he may say, do thou.", ["ὅ", "τι", "ἂν", "λέγῃ,", "ποίησον"], clauses=[[["ὅ", "τι", "ἂν", "λέγῃ,"]], [["ποίησον"]]]),
        en_gk("h23_13", "Exercise 5(b).7", "Fill thou the water-jar with water and bear it to the teacher.", ["γέμισον", "τὴν", "ὑδρίαν", "ὕδατος", "καὶ", "φέρε", "τῷ", "διδασκάλῳ"], clauses=[[["γέμισον"], ["τὴν", "ὑδρίαν"], ["ὕδατος"]], [["καὶ"]], [["φέρε"], ["τῷ", "διδασκάλῳ"]]]),
        en_gk("h23_14", "Exercise 5(b).8", "This water-jar contains three firkins.", ["αὕτη", "ἡ", "ὑδρία", "χωρεῖ", "μετρητὰς", "τρεῖς"], clauses=[[["αὕτη", "ἡ", "ὑδρία"], ["χωρεῖ"], ["μετρητὰς", "τρεῖς"]]]),
    ],
    "24": [
        gk_en("h24_1", "Exercise 4(b).1", "Ἐν τούτῳ γινώσκομεν ὅτι ἐν αὐτῷ ἐσμέν.", "In this we know that we are in him.", ["In this we know that he is in us.", "We know him because he abides in us.", "By this all know that we are his disciples."]),
        gk_en("h24_2", "Exercise 4(b).2", "Γράφω ὑμῖν, πατέρες, ὅτι ὑμᾶς γινώσκω.", "I write to you, fathers, because I know you.", ["I write to you, children, because ye know the Father.", "The fathers wrote to us because they knew him.", "I speak to you, fathers, that ye may know me."]),
        gk_en("h24_3", "Exercise 4(b).3", "Οὐκ ἦσαν ἐξ ἡμῶν.", "They were not of us.", ["They went out from us.", "We are not of the world.", "They were not of the Pharisees."]),
        gk_en("h24_4", "Exercise 4(b).4", "Ὁ ὁμολογῶν τὸν υἱὸν καὶ τὸν πατέρα ἔχει.", "He who confesses the Son has the Father also.", ["He who denies the Son does not have the Father.", "He who sees the Son has seen the Father.", "He who believes on the Son has eternal life."]),
        gk_en("h24_5", "Exercise 4(b).5", "Διὰ τοῦτο ὁ κόσμος οὐ γινώσκει ἡμᾶς ὅτι οὐκ ἔγνω τὸν θεόν.", "On account of this the world does not know us, because it did not know God.", ["The world was made through him, and the world did not know him.", "We know God, because he manifested himself to us.", "On account of this we know the world, because we know God."]),
        gk_en("h24_6", "Exercise 4(b).6", "Καὶ οἴδατε ὅτι ἐκεῖνος ἐφανερώθη ἵνα τὰς ἁμαρτίας ἄρῃ, καὶ ἁμαρτία ἐν αὐτῷ οὐκ ἔστιν.", "And ye know that that one was manifested that he might take away sins, and in him there is no sin.", ["Behold the Lamb of God who takes away the sin of the world.", "We know that he came to manifest the truth of God.", "Ye know that sin is in the world, and he came to judge it."]),
        en_gk("h24_7", "Exercise 5(b).1", "They asked him, What sign does he show to them?", ["ἠρώτησαν", "αὐτόν,", "τί", "σημεῖον", "δεικνύει", "αὐτοῖς;"], clauses=[[["ἠρώτησαν"], ["αὐτόν,"]], [["τί", "σημεῖον"], ["δεικνύει"], ["αὐτοῖς;"]]]),
        en_gk("h24_8", "Exercise 5(b).2", "He answered and said to them, He does many signs.", ["ἀπεκρίθη", "καὶ", "εἶπεν", "αὐτοῖς,", "πολλὰ", "σημεῖα", "ποιεῖ"], clauses=[[["ἀπεκρίθη"], ["καὶ"], ["εἶπεν"], ["αὐτοῖς,"]], [["πολλὰ", "σημεῖα"], ["ποιεῖ"]]]),
        en_gk("h24_9", "Exercise 5(b).3", "He built these temples.", ["ᾠκοδόμησεν", "τούτους", "τοὺς", "ναούς"], clauses=[[["ᾠκοδόμησεν"], ["τούτους", "τοὺς", "ναούς"]]]),
        en_gk("h24_10", "Exercise 5(b).4", "He will raise that man from the dead.", ["ἐγερεῖ", "ἐκεῖνον", "τὸν", "ἄνθρωπον", "ἐκ", "νεκρῶν"], clauses=[[["ἐγερεῖ"], ["ἐκεῖνον", "τὸν", "ἄνθρωπον"], ["ἐκ", "νεκρῶν"]]]),
        en_gk("h24_11", "Exercise 5(b).5", "He believed this disciple, but many did not believe his testimony.", ["ἐπίστευσεν", "τούτῳ", "τῷ", "μαθητῇ,", "ἀλλὰ", "πολλοὶ", "οὐκ", "ἐπίστευσαν", "τῇ", "μαρτυρίᾳ", "αὐτοῦ"], clauses=[[["ἐπίστευσεν"], ["τούτῳ", "τῷ", "μαθητῇ,"]], [["ἀλλὰ"]], [["πολλοὶ"], ["οὐκ", "ἐπίστευσαν"], ["τῇ", "μαρτυρίᾳ", "αὐτοῦ"]]]),
        en_gk("h24_12", "Exercise 5(b).6", "When he was at the feast he saw the signs which Jesus did.", ["ὡς", "ἦν", "ἐν", "τῇ", "ἑορτῇ", "εἶδεν", "τὰ", "σημεῖα", "ἃ", "ἐποίει", "ὁ", "Ἰησοῦς"], clauses=[[["ὡς"]], [["ἦν"], ["ἐν", "τῇ", "ἑορτῇ"]], [["εἶδεν"], ["τὰ", "σημεῖα"]], [["ἃ"], ["ἐποίει"], ["ὁ", "Ἰησοῦς"]]]),
        en_gk("h24_13", "Exercise 5(b).7", "Jesus himself was knowing all things and what was in men.", ["αὐτὸς", "ὁ", "Ἰησοῦς", "ἐγίνωσκεν", "πάντα", "καὶ", "τί", "ἦν", "ἐν", "τοῖς", "ἀνθρώποις"], clauses=[[["αὐτὸς", "ὁ", "Ἰησοῦς"], ["ἐγίνωσκεν"], ["πάντα"]], [["καὶ"]], [["τί"], ["ἦν"], ["ἐν", "τοῖς", "ἀνθρώποις"]]]),
        en_gk("h24_14", "Exercise 5(b).8", "In forty and three years this house was built, and will he raise that temple in six days?", ["τεσσεράκοντα", "καὶ", "τρισὶν", "ἔτεσιν", "οἰκοδομήθη", "ὁ", "οἶκος", "οὗτος,", "καὶ", "ἐν", "ἓξ", "ἡμέραις", "ἐγερεῖ", "ἐκεῖνον", "τὸν", "ναόν;"], clauses=[[["τεσσεράκοντα", "καὶ", "τρισὶν", "ἔτεσιν"], ["οἰκοδομήθη"], ["ὁ", "οἶκος", "οὗτος,"]], [["καὶ"]], [["ἐν", "ἓξ", "ἡμέραις"], ["ἐγερεῖ"], ["ἐκεῖνον", "τὸν", "ναόν;"]]]),
    ],
    "25": [
        gk_en("h25_1", "Exercise 4(b).1", "Πᾶς ὁ γεγεννημένος ἐκ τοῦ θεοῦ ἁμαρτίαν οὐ ποιεῖ.", "Every one who has been born of God does not commit sin.", ["Every one who believes on God is born of God.", "That which is born of the Spirit is spirit.", "No one who commits sin knows God."]),
        gk_en("h25_2", "Exercise 4(b).2", "Ἀπέστειλεν ὁ θεὸς τὸν υἱὸν εἰς τὸν κόσμον.", "God sent the Son into the world.", ["God gave his only-begotten Son to the world.", "The Son came from heaven into the world.", "God sent John to bear witness."]),
        gk_en("h25_3", "Exercise 4(b).3", "Ὁ δὲ ποιῶν τὴν ἀλήθειαν ἔρχεται πρὸς τὸ φῶς.", "But he who does the truth comes to the light.", ["He who hates the light does not do the truth.", "He who is born from above sees the light.", "Every one who comes to the light knows the truth."]),
        gk_en("h25_4", "Exercise 4(b).4", "Ἐξ ὕδατος καὶ πνεύματος ἐγεννήθησαν.", "They were born of water and Spirit.", ["Unless one is born of water and Spirit, he cannot enter.", "They were born not of flesh, but of God.", "He baptizes with water and the Holy Spirit."]),
        gk_en("h25_5", "Exercise 4(b).5", "Ὁ γέρων δύναται εἰς τὴν πόλιν δεύτερον εἰσελθεῖν.", "The old man is able to enter into the city a second time.", ["How can a man be born when he is old?", "The old man cannot enter the kingdom of God.", "Nicodemus came into the city by night."]),
        gk_en("h25_6", "Exercise 4(b).6", "Εἶδον ταῦτα τὰ σημεῖα ἃ ἐποίει.", "I saw these signs which he was doing.", ["No one can do these signs which thou doest.", "They beheld the signs which Jesus did.", "He cannot see the kingdom unless he is born anew."]),
        en_gk("h25_7", "Exercise 5(b).1", "He does not know whence they come and whither they go.", ["οὐκ", "οἶδεν", "πόθεν", "ἔρχονται", "καὶ", "ποῦ", "ὑπάγουσιν"], clauses=[[["οὐκ", "οἶδεν"]], [["πόθεν"], ["ἔρχονται"]], [["καὶ"]], [["ποῦ"], ["ὑπάγουσιν"]]]),
        en_gk("h25_8", "Exercise 5(b).2", "The ruler of those men came to the teacher.", ["ὁ", "ἄρχων", "ἐκείνων", "τῶν", "ἀνθρώπων", "ἦλθεν", "πρὸς", "τὸν", "διδάσκαλον"], clauses=[[["ὁ", "ἄρχων", "ἐκείνων", "τῶν", "ἀνθρώπων"], ["ἦλθεν"], ["πρὸς", "τὸν", "διδάσκαλον"]]]),
        en_gk("h25_9", "Exercise 5(b).3", "The signs which that prophet does, I am not able to do.", ["τὰ", "σημεῖα", "ἃ", "ἐκεῖνος", "ὁ", "προφήτης", "ποιεῖ,", "οὐ", "δύναμαι", "ποιεῖν"], clauses=[[["τὰ", "σημεῖα"]], [["ἃ"], ["ἐκεῖνος", "ὁ", "προφήτης"], ["ποιεῖ,"]], [["οὐ", "δύναμαι"], ["ποιεῖν"]]]),
        en_gk("h25_10", "Exercise 5(b).4", "I say to them, except they be born again, they cannot see the kingdom of heaven.", ["λέγω", "αὐτοῖς,", "ἐὰν", "μὴ", "γεννηθῶσιν", "ἄνωθεν,", "οὐ", "δύνανται", "ἰδεῖν", "τὴν", "βασιλείαν", "τοῦ", "οὐρανοῦ"], clauses=[[["λέγω"], ["αὐτοῖς,"]], [["ἐὰν", "μὴ"], ["γεννηθῶσιν"], ["ἄνωθεν,"]], [["οὐ", "δύνανται"], ["ἰδεῖν"], ["τὴν", "βασιλείαν", "τοῦ", "οὐρανοῦ"]]]),
        en_gk("h25_11", "Exercise 5(b).5", "They were born of the will of man, because they do not know God.", ["ἐκ", "θελήματος", "ἀνδρὸς", "ἐγεννήθησαν,", "ὅτι", "οὐκ", "οἴδασιν", "τὸν", "θεόν"], clauses=[[["ἐκ", "θελήματος", "ἀνδρὸς"], ["ἐγεννήθησαν,"]], [["ὅτι"]], [["οὐκ", "οἴδασιν"], ["τὸν", "θεόν"]]]),
        en_gk("h25_12", "Exercise 5(b).6", "He himself knows all things, and he had no need that these men should bear witness concerning the word.", ["αὐτὸς", "οἶδεν", "πάντα,", "καὶ", "οὐ", "χρείαν", "εἶχεν", "ἵνα", "οὗτοι", "οἱ", "ἄνθρωποι", "μαρτυρήσωσιν", "περὶ", "τοῦ", "λόγου"], clauses=[[["αὐτὸς"], ["οἶδεν"], ["πάντα,"]], [["καὶ"]], [["οὐ", "χρείαν"], ["εἶχεν"]], [["ἵνα"]], [["οὗτοι", "οἱ", "ἄνθρωποι"], ["μαρτυρήσωσιν"], ["περὶ", "τοῦ", "λόγου"]]]),
        en_gk("h25_13", "Exercise 5(b).7", "He hears the voice of the wind, but he does not know whither it blows.", ["τὴν", "φωνὴν", "τοῦ", "πνεύματος", "ἀκούει,", "ἀλλʼ", "οὐκ", "οἶδεν", "ποῦ", "πνεῖ"], clauses=[[["τὴν", "φωνὴν", "τοῦ", "πνεύματος"], ["ἀκούει,"]], [["ἀλλʼ"]], [["οὐκ", "οἶδεν"]], [["ποῦ"], ["πνεῖ"]]]),
    ],
    "26": [
        gk_en("h26_1", "Exercise 4(b).1", "Ὃ ἦν ἀπʼ ἀρχῆς, ὃ ἑωράκαμεν, ὃ ἐθεασάμεθα, περὶ τοῦ λόγου τῆς ζωῆς, λέγομεν ὑμῖν.", "That which was from the beginning, which we have seen, which we beheld, concerning the Word of life, we say to you.", ["We speak what we know and bear witness to what we have seen.", "In the beginning was the Word, and we beheld his glory.", "That which we heard from the beginning we write to you."]),
        gk_en("h26_2", "Exercise 4(b).2", "Ἡ ζωὴ ἡ αἰώνιος ἥτις ἦν πρὸς τὸν πατέρα ἡμῖν ἐφανερώθη.", "The eternal life which was with the Father was manifested to us.", ["He who believes on the Son has eternal life from the Father.", "The true light was with God and came to us.", "God manifested eternal life to the world."]),
        gk_en("h26_3", "Exercise 4(b).3", "Ἐὰν ἐν τῇ σκοτίᾳ περιπατῶμεν, οὐ ποιοῦμεν τὴν ἀλήθειαν.", "If we walk in the darkness, we do not do the truth.", ["If we walk in the light, we know the truth.", "He who walks in darkness does not see the light.", "If I told you earthly things and you do not believe."]),
        gk_en("h26_4", "Exercise 4(b).4", "Ὁ λέγων ἐν αὐτῷ μένειν ὀφείλει καθὼς ἐκεῖνος περιεπάτησεν καὶ αὐτὸς περιπατεῖν.", "He who says he abides in him ought himself also to walk just as that one walked.", ["He who abides in him walks in the light.", "It is necessary for him who believes to abide in his word.", "He who follows him must walk in the truth."]),
        gk_en("h26_5", "Exercise 4(b).5", "Μὴ ἀγαπᾶτε τὸν κόσμον μηδὲ τὰ ἐν τῷ κόσμῳ.", "Do not love the world, nor the things in the world.", ["God so loved the world that he gave his Son.", "Do not judge the world, nor the men in the world.", "Love not the darkness, but come to the light."]),
        en_gk("h26_6", "Exercise 5(b).1", "They received our witness because they believe that we speak the truth.", ["ἔλαβον", "τὴν", "μαρτυρίαν", "ἡμῶν", "ὅτι", "πιστεύουσιν", "ὅτι", "τὴν", "ἀλήθειαν", "λαλοῦμεν"], clauses=[[["ἔλαβον"], ["τὴν", "μαρτυρίαν", "ἡμῶν"]], [["ὅτι"]], [["πιστεύουσιν"]], [["ὅτι"]], [["τὴν", "ἀλήθειαν"], ["λαλοῦμεν"]]]),
        en_gk("h26_7", "Exercise 5(b).2", "The Son of man ascended into heaven.", ["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου", "ἀνέβη", "εἰς", "τὸν", "οὐρανόν"], clauses=[[["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου"], ["ἀνέβη"], ["εἰς", "τὸν", "οὐρανόν"]]]),
        en_gk("h26_8", "Exercise 5(b).3", "God loved the world from the beginning, and he gave his only-begotten Son, that every one who believes on him may have eternal life.", ["ὁ", "θεὸς", "ἀπʼ", "ἀρχῆς", "ἠγάπησεν", "τὸν", "κόσμον,", "καὶ", "τὸν", "υἱὸν", "τὸν", "μονογενῆ", "ἔδωκεν,", "ἵνα", "πᾶς", "ὁ", "πιστεύων", "εἰς", "αὐτὸν", "ἔχῃ", "ζωὴν", "αἰώνιον"], clauses=[[["ὁ", "θεὸς"], ["ἀπʼ", "ἀρχῆς"], ["ἠγάπησεν"], ["τὸν", "κόσμον,"]], [["καὶ"]], [["τὸν", "υἱὸν", "τὸν", "μονογενῆ"], ["ἔδωκεν,"]], [["ἵνα"]], [["πᾶς", "ὁ", "πιστεύων", "εἰς", "αὐτὸν"], ["ἔχῃ"], ["ζωὴν", "αἰώνιον"]]]),
        en_gk("h26_9", "Exercise 5(b).4", "He came that he might judge the world.", ["ἦλθεν", "ἵνα", "κρίνῃ", "τὸν", "κόσμον"], clauses=[[["ἦλθεν"]], [["ἵνα"]], [["κρίνῃ"], ["τὸν", "κόσμον"]]]),
        en_gk("h26_10", "Exercise 5(b).5", "He has been judged because he has not believed.", ["κέκριται", "ὅτι", "μὴ", "πεπίστευκεν"], clauses=[[["κέκριται"]], [["ὅτι"]], [["μὴ", "πεπίστευκεν"]]]),
        en_gk("h26_11", "Exercise 5(b).6", "They loved the world, and they did not believe the testimony which the angel gave.", ["ἠγάπησαν", "τὸν", "κόσμον,", "καὶ", "οὐκ", "ἐπίστευσαν", "τῇ", "μαρτυρίᾳ", "ἣν", "ἔδωκεν", "ὁ", "ἄγγελος"], clauses=[[["ἠγάπησαν"], ["τὸν", "κόσμον,"]], [["καὶ"]], [["οὐκ", "ἐπίστευσαν"], ["τῇ", "μαρτυρίᾳ"]], [["ἣν"], ["ἔδωκεν"], ["ὁ", "ἄγγελος"]]]),
        en_gk("h26_12", "Exercise 5(b).7", "They lifted up this serpent in this wilderness.", ["ὕψωσαν", "τοῦτον", "τὸν", "ὄφιν", "ἐν", "ταύτῃ", "τῇ", "ἐρήμῳ"], clauses=[[["ὕψωσαν"], ["τοῦτον", "τὸν", "ὄφιν"], ["ἐν", "ταύτῃ", "τῇ", "ἐρήμῳ"]]]),
    ],
    "27": [
        gk_en("h27_1", "Exercise 4(b).1", "Τὴν κρίσιν πᾶσαν δέδωκεν τῷ υἱῷ.", "He has given all judgment to the Son.", ["He has given all things into the hand of the Son.", "The Son has not come to judge the world.", "This is the judgment that the light has come."]),
        gk_en("h27_2", "Exercise 4(b).2", "Λέγω ὑμῖν ὅτι ὁ τὸν λόγον μου ἀκούων καὶ πιστεύων τῷ πέμψαντί με ἔχει ζωὴν αἰώνιον, καὶ εἰς κρίσιν οὐκ ἔρχεται.", "I say to you that he who hears my word and believes him who sent me has eternal life, and does not come into judgment.", ["He who believes on the Son has eternal life, but he who disobeys shall not see life.", "I say to you that he who keeps my word shall never see darkness.", "He who hears the voice of the bridegroom rejoices with joy."]),
        gk_en("h27_3", "Exercise 4(b).3", "Ἠγάπησαν γὰρ τὴν δόξαν τῶν ἀνθρώπων μᾶλλον ἢ τὴν δόξαν τοῦ θεοῦ.", "For they loved the glory of men more than the glory of God.", ["For men loved the darkness rather than the light.", "For they sought the testimony of men rather than God.", "For the Father loves the Son and manifests his glory."]),
        gk_en("h27_4", "Exercise 4(b).4", "Οὐ δύναται ὁ κόσμος μισεῖν ὑμᾶς, ἐμὲ δὲ μισεῖ, ὅτι ἐγὼ μαρτυρῶ περὶ αὐτοῦ ὅτι τὰ ἔργα αὐτοῦ πονηρά ἐστιν.", "The world cannot hate you, but it hates me, because I bear witness concerning it that its works are evil.", ["Every one who practices evil hates the light, because his works are evil.", "The world hates you because you bear witness concerning the truth.", "They cannot come to the light lest their works be convicted."]),
        gk_en("h27_5", "Exercise 4(b).5", "Εἰ ταῦτα ποιεῖς, φανέρωσον σεαυτὸν τῷ κόσμῳ.", "If thou doest these things, manifest thyself to the world.", ["No one can do these signs unless God is with him.", "If thou art the Christ, tell us plainly.", "He manifested his glory to his disciples."]),
        gk_en("h27_6", "Exercise 4(b).6", "Ταῦτα λελάληκα ὑμῖν ἵνα ἡ χαρὰ ἡ ἐμὴ ἐν ὑμῖν ᾖ, καὶ ἡ χαρὰ ὑμῶν πληρωθῇ.", "These things I have spoken to you that my joy may be in you, and that your joy may be fulfilled.", ["This my joy therefore has been fulfilled.", "I have spoken these things that ye may believe on me.", "He rejoices with joy because of the bridegroom's voice."]),
        en_gk("h27_7", "Exercise 5(b).1", "This woman came into the city.", ["αὕτη", "ἡ", "γυνὴ", "ἦλθεν", "εἰς", "τὴν", "πόλιν"], clauses=[[["αὕτη", "ἡ", "γυνὴ"], ["ἦλθεν"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h27_8", "Exercise 5(b).2", "Who is this man?", ["τίς", "ἐστιν", "οὗτος", "ὁ", "ἄνθρωπος;"], clauses=[[["τίς"], ["ἐστιν"], ["οὗτος", "ὁ", "ἄνθρωπος;"]]]),
        en_gk("h27_9", "Exercise 5(b).3", "After these things, he finds this man in the temple and said to him, Who art thou?", ["μετὰ", "ταῦτα", "εὑρίσκει", "τοῦτον", "τὸν", "ἄνθρωπον", "ἐν", "τῷ", "ἱερῷ", "καὶ", "εἶπεν", "αὐτῷ,", "τίς", "εἶ", "σύ;"], clauses=[[["μετὰ", "ταῦτα"], ["εὑρίσκει"], ["τοῦτον", "τὸν", "ἄνθρωπον"], ["ἐν", "τῷ", "ἱερῷ"]], [["καὶ"]], [["εἶπεν"], ["αὐτῷ,"]], [["τίς"], ["εἶ"], ["σύ;"]]]),
        en_gk("h27_10", "Exercise 5(b).4", "He gave power to him to make judgment.", ["ἐξουσίαν", "ἔδωκεν", "αὐτῷ", "κρίσιν", "ποιεῖν"], clauses=[[["ἐξουσίαν"], ["ἔδωκεν"], ["αὐτῷ"], ["κρίσιν", "ποιεῖν"]]]),
        en_gk("h27_11", "Exercise 5(b).5", "If I bear witness concerning this truth, my witness is true.", ["ἐὰν", "ἐγὼ", "μαρτυρῶ", "περὶ", "ταύτης", "τῆς", "ἀληθείας,", "ἡ", "μαρτυρία", "μου", "ἀληθής", "ἐστιν"], clauses=[[["ἐὰν"], ["ἐγὼ"], ["μαρτυρῶ"], ["περὶ", "ταύτης", "τῆς", "ἀληθείας,"]], [["ἡ", "μαρτυρία", "μου"], ["ἀληθής"], ["ἐστιν"]]]),
        en_gk("h27_12", "Exercise 5(b).6", "I know that true is the witness which he witnesses concerning him.", ["οἶδα", "ὅτι", "ἀληθής", "ἐστιν", "ἡ", "μαρτυρία", "ἣν", "μαρτυρεῖ", "περὶ", "αὐτοῦ"], clauses=[[["οἶδα"]], [["ὅτι"]], [["ἀληθής"], ["ἐστιν"], ["ἡ", "μαρτυρία"]], [["ἣν"], ["μαρτυρεῖ"], ["περὶ", "αὐτοῦ"]]]),
        en_gk("h27_13", "Exercise 5(b).7", "They beheld these signs which Jesus did.", ["ἐθεώρουν", "ταῦτα", "τὰ", "σημεῖα", "ἃ", "ἐποίει", "ὁ", "Ἰησοῦς"], clauses=[[["ἐθεώρουν"], ["ταῦτα", "τὰ", "σημεῖα"]], [["ἃ"], ["ἐποίει"], ["ὁ", "Ἰησοῦς"]]]),
        en_gk("h27_14", "Exercise 5(b).8", "I have come in the name of my father.", ["ἐλήλυθα", "ἐν", "τῷ", "ὀνόματι", "τοῦ", "πατρός", "μου"], clauses=[[["ἐλήλυθα"], ["ἐν", "τῷ", "ὀνόματι", "τοῦ", "πατρός", "μου"]]]),
        en_gk("h27_15", "Exercise 5(b).9", "Ye do not wish to come unto me, that ye may have eternal life.", ["οὐ", "θέλετε", "ἐλθεῖν", "πρός", "με,", "ἵνα", "ζωὴν", "αἰώνιον", "ἔχητε"], clauses=[[["οὐ", "θέλετε"], ["ἐλθεῖν"], ["πρός", "με,"]], [["ἵνα"]], [["ζωὴν", "αἰώνιον"], ["ἔχητε"]]]),
    ],
    "28": [
        gk_en("h28_1", "Exercise 4(b).1", "Ὃ ἦν ἀπʼ ἀρχῆς, ὃ ἀκηκόαμεν, ὃ ἑωράκαμεν τοῖς ὀφθαλμοῖς ἡμῶν, ὃ ἐθεασάμεθα καὶ αἱ χεῖρες ἡμῶν ἐψηλάφησαν, περὶ τοῦ λόγου τῆς ζωῆς.", "That which was from the beginning, which we have heard, which we have seen with our eyes, which we beheld and our hands handled, concerning the Word of life.", ["In the beginning was the Word, and we beheld his glory.", "We speak what we have heard and seen concerning the living water.", "That which was from the beginning was manifested to the world."]),
        gk_en("h28_2", "Exercise 4(b).2", "Καὶ ἡ ζωὴ ἐφανερώθη, καὶ ἑωράκαμεν καὶ μαρτυροῦμεν καὶ ἀπαγγέλλομεν ὑμῖν τὴν ζωὴν τὴν αἰώνιον ἥτις ἦν πρὸς τὸν πατέρα καὶ ἐφανερώθη ἡμῖν.", "And the life was manifested, and we have seen and bear witness and declare to you the eternal life which was with the Father and was manifested to us.", ["The life was the light of men, and we received it from the Father.", "We have seen the Son of God and declare his word to the world.", "He who drinks of this water shall have eternal life."]),
        gk_en("h28_3", "Exercise 4(b).3", "Ὃ ἑωράκαμεν καὶ ἀκηκόαμεν ἀπαγγέλλομεν καὶ ὑμῖν, ἵνα καὶ ὑμεῖς κοινωνίαν ἔχητε μεθʼ ἡμῶν· καὶ ἡ κοινωνία δὲ ἡ ἡμετέρα μετὰ τοῦ πατρὸς καὶ μετὰ τοῦ υἱοῦ αὐτοῦ Ἰησοῦ Χριστοῦ.", "What we have seen and heard we declare to you also, that ye also may have fellowship with us; and our fellowship is with the Father and with his Son Jesus Christ.", ["What we have seen we write to you, that ye may believe on Jesus Christ.", "Our fellowship is with the disciples who heard him speaking.", "We declare to you the gift of God, that ye may never thirst."]),
        gk_en("h28_4", "Exercise 4(b).4", "Καὶ ταῦτα γράφομεν ἡμεῖς ἵνα ἡ χαρὰ ἡμῶν ᾖ πεπληρωμένη.", "And these things we write that our joy may be fulfilled.", ["These things I have spoken that your joy may be in you.", "We write these things that ye may know the Father.", "These things were written that ye might believe."]),
        en_gk("h28_5", "Exercise 5(b).1", "The prophet was baptizing the disciples of Jesus beyond the Jordan.", ["ὁ", "προφήτης", "ἐβάπτιζεν", "τοὺς", "μαθητὰς", "τοῦ", "Ἰησοῦ", "πέραν", "τοῦ", "Ἰορδάνου"], clauses=[[["ὁ", "προφήτης"], ["ἐβάπτιζεν"], ["τοὺς", "μαθητὰς", "τοῦ", "Ἰησοῦ"], ["πέραν", "τοῦ", "Ἰορδάνου"]]]),
        en_gk("h28_6", "Exercise 5(b).2", "It is necessary for me to go through Samaria.", ["δεῖ", "με", "διέρχεσθαι", "διὰ", "τῆς", "Σαμαρείας"], clauses=[[["δεῖ"], ["με"], ["διέρχεσθαι"], ["διὰ", "τῆς", "Σαμαρείας"]]]),
        en_gk("h28_7", "Exercise 5(b).3", "Being wearied of their journey, the men were sitting by the well.", ["κεκοπιακότες", "ἐκ", "τῆς", "ὁδοιπορίας,", "οἱ", "ἄνθρωποι", "ἐκαθέζοντο", "ἐπὶ", "τῇ", "πηγῇ"], clauses=[[["κεκοπιακότες", "ἐκ", "τῆς", "ὁδοιπορίας,"], ["οἱ", "ἄνθρωποι"], ["ἐκαθέζοντο"], ["ἐπὶ", "τῇ", "πηγῇ"]]]),
        en_gk("h28_8", "Exercise 5(b).4", "These men came to draw water.", ["οὗτοι", "οἱ", "ἄνθρωποι", "ἦλθον", "ἀντλῆσαι", "ὕδωρ"], clauses=[[["οὗτοι", "οἱ", "ἄνθρωποι"], ["ἦλθον"], ["ἀντλῆσαι", "ὕδωρ"]]]),
        en_gk("h28_9", "Exercise 5(b).5", "He had departed into the city that he might buy food.", ["ἀπεληλύθει", "εἰς", "τὴν", "πόλιν", "ἵνα", "τροφὰς", "ἀγοράσῃ"], clauses=[[["ἀπεληλύθει"], ["εἰς", "τὴν", "πόλιν"]], [["ἵνα"]], [["τροφὰς"], ["ἀγοράσῃ"]]]),
        en_gk("h28_10", "Exercise 5(b).6", "Do ye ask of me water to drink?", ["παρʼ", "ἐμοῦ", "ὕδωρ", "πεῖν", "αἰτεῖτε;"], clauses=[[["παρʼ", "ἐμοῦ"], ["ὕδωρ", "πεῖν"], ["αἰτεῖτε;"]]]),
        en_gk("h28_11", "Exercise 5(b).7", "Whence have ye this living water?", ["πόθεν", "ἔχετε", "τοῦτο", "τὸ", "ὕδωρ", "τὸ", "ζῶν;"], clauses=[[["πόθεν"], ["ἔχετε"], ["τοῦτο", "τὸ", "ὕδωρ", "τὸ", "ζῶν;"]]]),
        en_gk("h28_12", "Exercise 5(b).8", "Are ye greater than God?", ["μὴ", "ὑμεῖς", "μείζονές", "ἐστε", "τοῦ", "θεοῦ;"], clauses=[[["μὴ"], ["ὑμεῖς"], ["μείζονές", "ἐστε"], ["τοῦ", "θεοῦ;"]]]),
        en_gk("h28_13", "Exercise 5(b).9", "I will give to him the water of life, and he shall not thirst unto eternity.", ["δώσω", "αὐτῷ", "τὸ", "ὕδωρ", "τῆς", "ζωῆς,", "καὶ", "οὐ", "μὴ", "διψήσει", "εἰς", "τὸν", "αἰῶνα"], clauses=[[["δώσω"], ["αὐτῷ"], ["τὸ", "ὕδωρ", "τῆς", "ζωῆς,"]], [["καὶ"]], [["οὐ", "μὴ", "διψήσει"], ["εἰς", "τὸν", "αἰῶνα"]]]),
        en_gk("h28_14", "Exercise 5(b).10", "My fellowship is with the Father.", ["ἡ", "κοινωνία", "μου", "μετὰ", "τοῦ", "πατρός", "ἐστιν"], clauses=[[["ἡ", "κοινωνία", "μου"], ["μετὰ", "τοῦ", "πατρός"], ["ἐστιν"]]]),
        en_gk("h28_15", "Exercise 5(b).11", "We declare unto you the testimony which we have seen, and which we have heard.", ["ἀπαγγέλλομεν", "ὑμῖν", "τὴν", "μαρτυρίαν", "ἣν", "ἑωράκαμεν", "καὶ", "ἣν", "ἀκηκόαμεν"], clauses=[[["ἀπαγγέλλομεν"], ["ὑμῖν"], ["τὴν", "μαρτυρίαν"]], [["ἣν", "ἑωράκαμεν"]], [["καὶ"]], [["ἣν", "ἀκηκόαμεν"]]]),
        en_gk("h28_16", "Exercise 5(b).12", "These things we write unto you, because we believe his testimony concerning the word of life.", ["ταῦτα", "γράφομεν", "ὑμῖν,", "ὅτι", "πιστεύομεν", "τῇ", "μαρτυρίᾳ", "αὐτοῦ", "περὶ", "τοῦ", "λόγου", "τῆς", "ζωῆς"], clauses=[[["ταῦτα"], ["γράφομεν"], ["ὑμῖν,"]], [["ὅτι"]], [["πιστεύομεν"], ["τῇ", "μαρτυρίᾳ", "αὐτοῦ"], ["περὶ", "τοῦ", "λόγου", "τῆς", "ζωῆς"]]]),
    ],
    "29": [
        gk_en("h29_1", "Exercise 4(b).1", "Καὶ ἔστιν αὕτη ἡ ἀγγελία ἣν ἀκηκόαμεν ἀπʼ αὐτοῦ καὶ ἀναγγέλλομεν ὑμῖν, ὅτι ὁ θεὸς φῶς ἐστιν καὶ σκοτία οὐκ ἔστιν ἐν αὐτῷ οὐδεμία.", "And this is the message which we have heard from him and declare to you, that God is light and in him there is no darkness at all.", ["This is the testimony of John, that the light shines in the darkness.", "We have heard from him that God is spirit and those who worship must worship in truth.", "This is the message which we write to you, that God loves the world."]),
        gk_en("h29_2", "Exercise 4(b).2", "Ἐὰν εἴπωμεν ὅτι κοινωνίαν ἔχομεν μετʼ αὐτοῦ, καὶ ἐν τῷ σκότει περιπατῶμεν, ψευδόμεθα καὶ οὐ ποιοῦμεν τὴν ἀλήθειαν.", "If we say that we have fellowship with him, and walk in the darkness, we lie and do not do the truth.", ["If we say that we know him and do not keep his word, we are in darkness.", "If we walk in the light, we have fellowship with him and speak the truth.", "He who walks in darkness does not know where he goes."]),
        gk_en("h29_3", "Exercise 4(b).3", "Ἐὰν δὲ ἐν τῷ φωτὶ περιπατῶμεν ὡς αὐτός ἐστιν ἐν τῷ φωτί, κοινωνίαν ἔχομεν μετʼ ἀλλήλων καὶ τὸ αἷμα Ἰησοῦ τοῦ υἱοῦ καθαρίζει ἡμᾶς ἀπὸ πάσης ἁμαρτίας.", "But if we walk in the light as he himself is in the light, we have fellowship with one another, and the blood of Jesus his Son cleanses us from all sin.", ["If we abide in the light, we know the Father and have eternal life.", "If we worship in spirit and truth, the Father seeks such worshipers.", "He who walks in the light does not stumble and has no sin."]),
        en_gk("h29_4", "Exercise 5(b).1", "He comes hither to draw water, in order that he may not thirst.", ["ἔρχεται", "ἐνθάδε", "ἀντλῆσαι", "ὕδωρ,", "ἵνα", "μὴ", "διψᾷ"], clauses=[[["ἔρχεται"], ["ἐνθάδε"], ["ἀντλῆσαι", "ὕδωρ,"]], [["ἵνα"]], [["μὴ", "διψᾷ"]]]),
        en_gk("h29_5", "Exercise 5(b).2", "Do not call your wives, but come hither.", ["μὴ", "φωνήσητε", "τὰς", "γυναῖκας", "ὑμῶν,", "ἀλλὰ", "δεῦτε"], clauses=[[["μὴ", "φωνήσητε"], ["τὰς", "γυναῖκας", "ὑμῶν,"]], [["ἀλλὰ"]], [["δεῦτε"]]]),
        en_gk("h29_6", "Exercise 5(b).3", "They saw that he was a prophet.", ["εἶδον", "ὅτι", "προφήτης", "ἦν"], clauses=[[["εἶδον"]], [["ὅτι"]], [["προφήτης"], ["ἦν"]]]),
        en_gk("h29_7", "Exercise 5(b).4", "I will worship God in this temple.", ["προσκυνήσω", "τῷ", "θεῷ", "ἐν", "τούτῳ", "τῷ", "ναῷ"], clauses=[[["προσκυνήσω"], ["τῷ", "θεῷ"], ["ἐν", "τούτῳ", "τῷ", "ναῷ"]]]),
        en_gk("h29_8", "Exercise 5(b).5", "I worshipped the Father in this mountain.", ["προσεκύνησα", "τῷ", "πατρὶ", "ἐν", "τῷ", "ὄρει", "τούτῳ"], clauses=[[["προσεκύνησα"], ["τῷ", "πατρὶ"], ["ἐν", "τῷ", "ὄρει", "τούτῳ"]]]),
        en_gk("h29_9", "Exercise 5(b).6", "They will announce to them the truth.", ["ἀναγγελοῦσιν", "αὐτοῖς", "τὴν", "ἀλήθειαν"], clauses=[[["ἀναγγελοῦσιν"], ["αὐτοῖς"], ["τὴν", "ἀλήθειαν"]]]),
        en_gk("h29_10", "Exercise 5(b).7", "He marvels that the woman speaks with this man.", ["θαυμάζει", "ὅτι", "ἡ", "γυνὴ", "μετὰ", "τούτου", "τοῦ", "ἀνθρώπου", "λαλεῖ"], clauses=[[["θαυμάζει"]], [["ὅτι"]], [["ἡ", "γυνὴ"], ["μετὰ", "τούτου", "τοῦ", "ἀνθρώπου"], ["λαλεῖ"]]]),
        en_gk("h29_11", "Exercise 5(b).8", "He has food to eat which the others do not know.", ["βρῶσιν", "ἔχει", "φαγεῖν", "ἣν", "οἱ", "ἄλλοι", "οὐκ", "οἴδασιν"], clauses=[[["βρῶσιν"], ["ἔχει"], ["φαγεῖν"]], [["ἣν"], ["οἱ", "ἄλλοι"], ["οὐκ", "οἴδασιν"]]]),
        en_gk("h29_12", "Exercise 5(b).9", "They brought me food to eat, but I was not able to eat it.", ["ἤνεγκάν", "μοι", "βρῶμα", "φαγεῖν,", "ἀλλʼ", "οὐκ", "ἠδυνάμην", "φαγεῖν", "αὐτό"], clauses=[[["ἤνεγκάν", "μοι"], ["βρῶμα"], ["φαγεῖν,"]], [["ἀλλʼ"]], [["οὐκ", "ἠδυνάμην"], ["φαγεῖν"], ["αὐτό"]]]),
        en_gk("h29_13", "Exercise 5(b).10", "He who sows reaps his reward.", ["ὁ", "σπείρων", "τὸν", "μισθὸν", "αὐτοῦ", "θερίζει"], clauses=[[["ὁ", "σπείρων"], ["τὸν", "μισθὸν", "αὐτοῦ"], ["θερίζει"]]]),
    ],
    "30": [
        gk_en("h30_1", "Exercise 4(b).1", "Ἐὰν εἴπωμεν ὅτι ἁμαρτίαν οὐκ ἔχομεν, ἑαυτοὺς πλανῶμεν, καὶ ἡ ἀλήθεια οὐκ ἔστιν ἐν ἡμῖν.", "If we say that we have no sin, we deceive ourselves, and the truth is not in us.", ["If we say that we know God and walk in darkness, we lie.", "If we confess that we have sin, God cleanses us.", "If we say that we have not seen him, the truth is not in us."]),
        gk_en("h30_2", "Exercise 4(b).2", "Ἐὰν ὁμολογῶμεν τὰς ἁμαρτίας ἡμῶν, πιστός ἐστιν καὶ δίκαιος ἵνα ἀφῇ ἡμῖν τὰς ἁμαρτίας καὶ καθαρίσῃ ἡμᾶς ἀπὸ πάσης ἀδικίας.", "If we confess our sins, he is faithful and righteous to forgive us our sins and cleanse us from all unrighteousness.", ["If we walk in the light, the blood of Jesus cleanses us from all sin.", "If we believe on his name, he gives us eternal life.", "If we ask him, he heals our sickness and forgives us."]),
        gk_en("h30_3", "Exercise 4(b).3", "Ἐὰν εἴπωμεν ὅτι οὐχ ἡμαρτήκαμεν, ψεύστην ποιοῦμεν αὐτὸν καὶ ὁ λόγος αὐτοῦ οὐκ ἔστιν ἐν ἡμῖν.", "If we say that we have not sinned, we make him a liar and his word is not in us.", ["If we say that we have fellowship with him, we do the truth.", "If we do not believe his word, we deceive ourselves.", "He who keeps his word has the truth in him."]),
        en_gk("h30_4", "Exercise 5(b).1", "After these things he goes up into the mountain, and abides there two days.", ["μετὰ", "ταῦτα", "ἀναβαίνει", "εἰς", "τὸ", "ὄρος,", "καὶ", "μένει", "ἐκεῖ", "δύο", "ἡμέρας"], clauses=[[["μετὰ", "ταῦτα"], ["ἀναβαίνει"], ["εἰς", "τὸ", "ὄρος,"]], [["καὶ"]], [["μένει"], ["ἐκεῖ"], ["δύο", "ἡμέρας"]]]),
        en_gk("h30_5", "Exercise 5(b).2", "He came into his own country, but they did not receive him.", ["ἦλθεν", "εἰς", "τὴν", "ἰδίαν", "πατρίδα,", "ἀλλʼ", "οὐκ", "ἐδέξαντο", "αὐτόν"], clauses=[[["ἦλθεν"], ["εἰς", "τὴν", "ἰδίαν", "πατρίδα,"]], [["ἀλλʼ"]], [["οὐκ", "ἐδέξαντο"], ["αὐτόν"]]]),
        en_gk("h30_6", "Exercise 5(b).3", "He was coming unto the feast.", ["ἤρχετο", "εἰς", "τὴν", "ἑορτήν"], clauses=[[["ἤρχετο"], ["εἰς", "τὴν", "ἑορτήν"]]]),
        en_gk("h30_7", "Exercise 5(b).4", "They were asking that he should come up.", ["ἠρώτων", "ἵνα", "ἀναβῇ"], clauses=[[["ἠρώτων"]], [["ἵνα"]], [["ἀναβῇ"]]]),
        en_gk("h30_8", "Exercise 5(b).5", "He is not willing to die, but he must die.", ["οὐ", "θέλει", "ἀποθανεῖν,", "ἀλλὰ", "δεῖ", "αὐτὸν", "ἀποθανεῖν"], clauses=[[["οὐ", "θέλει"], ["ἀποθανεῖν,"]], [["ἀλλὰ"]], [["δεῖ"], ["αὐτὸν"], ["ἀποθανεῖν"]]]),
        en_gk("h30_9", "Exercise 5(b).6", "Come up before that my father dies.", ["ἀνάβηθι", "πρὶν", "ἀποθανεῖν", "τὸν", "πατέρα", "μου"], clauses=[[["ἀνάβηθι"], ["πρὶν", "ἀποθανεῖν", "τὸν", "πατέρα", "μου"]]]),
        en_gk("h30_10", "Exercise 5(b).7", "His father will live, and he shall eat of the fruit of his labor.", ["ὁ", "πατὴρ", "αὐτοῦ", "ζήσεται,", "καὶ", "φάγεται", "ἐκ", "τοῦ", "καρποῦ", "τοῦ", "κόπου", "αὐτοῦ"], clauses=[[["ὁ", "πατὴρ", "αὐτοῦ"], ["ζήσεται,"]], [["καὶ"]], [["φάγεται"], ["ἐκ", "τοῦ", "καρποῦ", "τοῦ", "κόπου", "αὐτοῦ"]]]),
        en_gk("h30_11", "Exercise 5(b).8", "The men believed the word which he spoke to them, and the father of the child in that hour believed on the name of the Saviour of the world.", ["οἱ", "ἄνθρωποι", "ἐπίστευσαν", "τῷ", "λόγῳ", "ᾧ", "εἶπεν", "αὐτοῖς,", "καὶ", "ὁ", "πατὴρ", "τοῦ", "παιδίου", "ἐν", "ἐκείνῃ", "τῇ", "ὥρᾳ", "ἐπίστευσεν", "εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου"], clauses=[[["οἱ", "ἄνθρωποι"], ["ἐπίστευσαν"], ["τῷ", "λόγῳ"]], [["ᾧ"], ["εἶπεν"], ["αὐτοῖς,"]], [["καὶ"]], [["ὁ", "πατὴρ", "τοῦ", "παιδίου"], ["ἐν", "ἐκείνῃ", "τῇ", "ὥρᾳ"], ["ἐπίστευσεν"], ["εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου"]]]),
        en_gk("h30_12", "Exercise 5(b).9", "This did Jesus as a second miracle.", ["τοῦτο", "δεύτερον", "σημεῖον", "ἐποίησεν", "ὁ", "Ἰησοῦς"], clauses=[[["τοῦτο"], ["δεύτερον", "σημεῖον"], ["ἐποίησεν"], ["ὁ", "Ἰησοῦς"]]]),
    ],
}


def main():
    with open(UNIT_JSON, encoding="utf-8") as f:
        data = json.load(f)

    total_charts = total_words = total_rules = total_practice = total_clauses = 0

    for i in range(21, 31):
        lid = str(i)
        L = data["lessons"][lid]

        L["chartExtra"] = CHARTS[lid]
        L["words"] = VOCAB[lid]
        L.pop("phrases", None)
        L["rules"] = RULES[lid]

        items = PRACTICE[lid]
        L["practice"] = items

        ch = [x for x in items if x["kind"] == "choose"][:2]
        wr = [x for x in items if x["kind"] == "tiles"][:2]
        L["choices"] = [
            {
                "key": "c0" if idx == 0 else "c1",
                "prompt": x["prompt"],
                "greek": x["greek"],
                "options": x["options"],
                "answer": x["answer"],
                "yes": x["yes"],
                "no": x["no"],
            }
            for idx, x in enumerate(ch)
        ]
        L["writes"] = []
        for idx, x in enumerate(wr):
            w = {
                "key": "w0" if idx == 0 else "w1",
                "english": x["english"].strip("“”"),
                "tiles": x["tiles"],
                "target": x["target"],
                "yes": x["yes"],
                "no": x["no"],
            }
            if "clauses" in x:
                w["clauses"] = x["clauses"]
            L["writes"].append(w)

        c_cnt = len(L["chartExtra"])
        w_cnt = len(L["words"])
        r_cnt = len(L["rules"])
        p_cnt = len(L["practice"])
        cl_cnt = sum(1 for x in items if x.get("clauses"))
        total_charts += c_cnt
        total_words += w_cnt
        total_rules += r_cnt
        total_practice += p_cnt
        total_clauses += cl_cnt
        print(f"Lesson {i:2d}: {c_cnt} chart, {w_cnt:2d} words, {r_cnt} rules, {p_cnt:2d} exercises ({cl_cnt} flexible)")

    with open(UNIT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(DATA_JS, "w", encoding="utf-8") as f:
        f.write("window.GALLICANTUS_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(f"\nTOTAL (Lessons 21–30): {total_charts} charts, {total_words} words, {total_rules} rules, {total_practice} exercises, {total_clauses} flexible.")


if __name__ == "__main__":
    main()
