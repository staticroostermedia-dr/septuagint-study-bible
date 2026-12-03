#!/usr/bin/env python3
"""
Audit and align Workbook Lessons 11–20 (John 1:20–51) in workbook/data/unit1.json
and workbook/js/data.js against Harper & Weidner (1889), An Introductory New
Testament Greek Method (Public Domain):
  1. Lesson-specific Charts (chartExtra) for every lesson 11–20
  2. Exact Harper & Weidner (1889) Vocabulary (words & phrases)
  3. 3–4 crisp, exercise-driven Observations (rules) per lesson
  4. Verbatim Harper & Weidner (1889) Greek->English & English->Greek exercises
  5. Flexible Greek word-order `clauses` on every English->Greek sentence tile
     exercise, validated with exact token-multiset assertions.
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


# ---------------------------------------------------------------------------
# 1. LESSON-SPECIFIC CHARTS (chartExtra) — Lessons 11–20
# ---------------------------------------------------------------------------
CHARTS = {
    "11": [
        {
            "value": "aor1_voices",
            "label": "1st Aorist Ind. (Act / Mid / Pass)",
            "columns": ["Person", "Active (ἐρωτάω)", "Middle (ἀρνέομαι)", "Passive (ἀποκρίνομαι)"],
            "rows": [
                ["1 sg.", "ἠρώτησα (I asked)", "ἠρνησάμην (I denied)", "ἀπεκρίθην (I answered)"],
                ["2 sg.", "ἠρώτησας", "ἠρνήσω", "ἀπεκρίθης"],
                ["3 sg.", "ἠρώτησε(ν)", "ἠρνήσατο", "ἀπεκρίθη"],
                ["1 pl.", "ἠρωτήσαμεν", "ἠρνησάμεθα", "ἀπεκρίθημεν"],
                ["2 pl.", "ἠρωτήσατε", "ἠρνήσασθε", "ἀπεκρίθητε"],
                ["3 pl.", "ἠρώτησαν", "ἠρνήσαντο", "ἀπεκρίθησαν"],
            ],
            "note": "First aorist active adds -σα-, middle -σαμην/-σατο, passive -θην/-θη. Compound verbs place the augment after the preposition (ἀπ-ε-κρίθη).",
        },
        {
            "value": "masc_decl1",
            "label": "1st Declension Masculine (προφήτης)",
            "columns": ["Case", "Singular", "Plural"],
            "rows": [
                ["Nom.", "ὁ προφήτης", "οἱ προφῆται"],
                ["Gen.", "τοῦ προφήτου", "τῶν προφητῶν"],
                ["Dat.", "τῷ προφήτῃ", "τοῖς προφήταις"],
                ["Acc.", "τὸν προφήτην", "τοὺς προφήτας"],
                ["Voc.", "προφῆτα", "προφῆται"],
            ],
            "note": "Masculines of the 1st declension end in -ης or -ας (προφήτης, Ἰωάννης, Ἠλίας) and take -ου in the genitive singular.",
        },
    ],
    "12": [
        {
            "value": "fem_decl2",
            "label": "Feminine 2nd Declension (ὁδός, ἔρημος)",
            "columns": ["Case", "ὁδός (way)", "ἔρημος (desert)"],
            "rows": [
                ["Nom. sg.", "ἡ ὁδός", "ἡ ἔρημος"],
                ["Gen. sg.", "τῆς ὁδοῦ", "τῆς ἐρήμου"],
                ["Dat. sg.", "τῇ ὁδῷ", "τῇ ἐρήμῳ"],
                ["Acc. sg.", "τὴν ὁδόν", "τὴν ἔρημον"],
                ["Nom. pl.", "αἱ ὁδοί", "αἱ ἔρημοι"],
            ],
            "note": "A few nouns in -ος are feminine (ἡ ὁδός, ἡ ἔρημος). Their endings match λόγος, while the article shows the feminine gender.",
        },
        {
            "value": "part_endings",
            "label": "Participle Endings & Periphrastic Pluperfect",
            "columns": ["Form", "Endings (M / F / N)", "Example in John 1:23–25"],
            "rows": [
                ["Pres. Act. Part.", "-ων, -ουσα, -ον", "βοῶντος (from βοάοντος, crying)"],
                ["Pres. Mid./Pass. Part.", "-όμενος, -ομένη, -όμενον", "ἐρχόμενος (coming)"],
                ["Perf. Pass. Part.", "-μένος, -μένη, -μένον", "ἀπεσταλμένοι (having been sent)"],
                ["Periphrastic Pluperf.", "ἦν / ἦσαν + perf. part.", "ἀπεσταλμένοι ἦσαν (they had been sent)"],
            ],
            "note": "In βοῶντος, α + ο contracts to ω. Combining ἦσαν with the perfect participle ἀπεσταλμένοι expresses a pluperfect state.",
        },
    ],
    "13": [
        {
            "value": "rel_pron",
            "label": "Relative Pronoun (ὅς, ἥ, ὅ)",
            "columns": ["Case", "Masc. (sg. / pl.)", "Fem. (sg. / pl.)", "Neut. (sg. / pl.)"],
            "rows": [
                ["Nom.", "ὅς / οἵ", "ἥ / αἵ", "ὅ / ἅ"],
                ["Gen.", "οὗ / ὧν", "ἧς / ὧν", "οὗ / ὧν"],
                ["Dat.", "ᾧ / οἷς", "ᾗ / αἷς", "ᾧ / οἷς"],
                ["Acc.", "ὅν / οὕς", "ἥν / ἅς", "ὅ / ἅ"],
            ],
            "note": "Every form of the relative pronoun has a rough breathing and an accent (unlike the article ὁ, ἡ, οἱ, αἱ, which are unaccented proclitics).",
        },
        {
            "value": "decl3_stems",
            "label": "3rd Declension Noun Stems (Harper Study Table)",
            "columns": ["Gen. Sing.", "Stem", "Nom. Sing.", "Meaning"],
            "rows": [
                ["αἵματος", "αἱματ-", "αἷμα", "blood (neut.)"],
                ["θελήματος", "θεληματ-", "θέλημα", "will (neut.)"],
                ["ὀνόματος", "ὀνοματ-", "ὄνομα", "name (neut.)"],
                ["ὑποδήματος", "ὑποδηματ-", "ὑπόδημα", "sandal (neut.)"],
                ["σαρκός", "σαρκ-", "σάρξ", "flesh (fem.)"],
                ["χάριτος", "χαριτ-", "χάρις", "grace (fem.)"],
                ["ἱμάντος", "ἱμαντ-", "ἱμάς", "thong (masc.)"],
                ["πατρός", "πατερ-", "πατήρ", "father (masc.)"],
                ["ἀνδρός", "ἀνερ-", "ἀνήρ", "man (masc.)"],
            ],
            "note": "Drop -ος from the genitive singular to find the 3rd-declension stem. Neuter -ματ- stems drop final τ in the nominative.",
        },
    ],
    "14": [
        {
            "value": "pres_mp",
            "label": "Present Ind. Middle & Passive (λύομαι / ἔρχομαι)",
            "columns": ["Person", "Singular", "Plural"],
            "rows": [
                ["1", "λύομαι / ἔρχομαι", "λυόμεθα / ἐρχόμεθα"],
                ["2", "λύῃ / ἔρχῃ", "λύεσθε / ἔρχεσθε"],
                ["3", "λύεται / ἔρχεται", "λύονται / ἔρχονται"],
            ],
            "note": "Deponent verbs like ἔρχομαι (I come) and γίνομαι (I become) use these middle/passive endings with active meaning.",
        },
        {
            "value": "enclitics_crasis",
            "label": "Crasis, Elision & Enclitics (Harper Study Table)",
            "columns": ["Phenomenon", "Example", "Explanation"],
            "rows": [
                ["Crasis", "κἀγώ = καὶ ἐγώ", "Two words merge into one; marked by a coronis (᾽)."],
                ["Elision", "ἀλλʼ ἵνα, διʼ αὐτοῦ", "Short final vowel drops before a following vowel."],
                ["Before vowel", "ἐκ → ἐξ, οὐ → οὐκ", "ἐκ θεοῦ vs. ἐξ αἱμάτων; οὐ παρέλαβον vs. οὐκ οἴδατε."],
                ["Enclitics", "ἔμπροσθέν μου, οὗτός ἐστιν", "Enclitics throw an extra acute onto a preceding proparoxytone or properispomenon."],
            ],
            "note": "Enclitics (μου, μοι, με; σου, σοι, σε; present of εἰμί except εἶ) lean on the preceding word; in emphasis they keep their own accent.",
        },
    ],
    "15": [
        {
            "value": "perf_act",
            "label": "Perfect Active Indicative (λύω / μαρτυρέω / ὁράω)",
            "columns": ["Person", "λέλυκα (I have loosed)", "Verb in John 1:32–34"],
            "rows": [
                ["1 sg.", "λέλυκα", "ἑώρακα (I have seen), μεμαρτύρηκα (I have witnessed)"],
                ["2 sg.", "λέλυκας", "ἑώρακας, μεμαρτύρηκας"],
                ["3 sg.", "λέλυκε(ν)", "ἑώρακε(ν), μεμαρτύρηκε(ν)"],
                ["1 pl.", "λελύκαμεν", "ἑωράκαμεν, μεμαρτυρήκαμεν"],
                ["2 pl.", "λελύκατε", "ἑωράκατε, μεμαρτυρήκατε"],
                ["3 pl.", "λελύκασι(ν)", "ἑωράκασι(ν), μεμαρτυρήκασι(ν)"],
            ],
            "note": "The 1st perfect active combines reduplication (με-, τε-, λε-) with the tense-sign -κα to express completed action with present result.",
        },
        {
            "value": "pres_subj_aor",
            "label": "Subjunctive Active & Vowel/Liquid 1st Aorist",
            "columns": ["Person", "Pres. Subj. (λύω)", "Vowel / Liquid 1st Aorist"],
            "rows": [
                ["1 sg.", "λύω", "ἐρωτάω → ἠρώτησα (α → η)"],
                ["2 sg.", "λύῃς (cf. ἴδῃς)", "μαρτυρέω → ἐμαρτύρησα (ε → η)"],
                ["3 sg.", "λύῃ (cf. πιστεύσῃ)", "σκηνόω → ἐσκήνωσα (ο → ω)"],
                ["1 pl.", "λύωμεν", "μένω → ἔμεινα (liquid: no σ, ε → ει)"],
                ["2 pl.", "λύητε", "ἀποστέλλω → ἀπέστειλα (liquid: ε → ει)"],
                ["3 pl.", "λύωσι(ν)", "εὐθύνω → εὔθυνα (liquid: ῠ → ῡ)"],
            ],
            "note": "The subjunctive lengthens the connecting vowel (ο/ε → ω/η). Liquid verbs (λ, μ, ν, ρ) drop σ in the 1st aorist and lengthen the stem vowel.",
        },
    ],
    "16": [
        {
            "value": "pres_part_act",
            "label": "Present Active Participle (λέγων, -ουσα, -ον)",
            "columns": ["Case", "Masculine", "Feminine", "Neuter"],
            "rows": [
                ["Nom. sg.", "λέγων", "λέγουσα", "λέγον"],
                ["Gen. sg.", "λέγοντος", "λεγούσης", "λέγοντος"],
                ["Dat. sg.", "λέγοντι", "λεγούσῃ", "λέγοντι"],
                ["Acc. sg.", "λέγοντα", "λέγουσαν", "λέγον"],
                ["Nom. pl.", "λέγοντες", "λέγουσαι", "λέγοντα"],
                ["Gen. pl.", "λεγόντων", "λεγουσῶν", "λεγόντων"],
                ["Dat. pl.", "λέγουσι(ν)", "λεγούσαις", "λέγουσι(ν)"],
                ["Acc. pl.", "λέγοντας", "λεγούσας", "λέγοντα"],
            ],
            "note": "Masculine and neuter follow the 3rd declension (stem -οντ-); feminine follows the 1st declension. Contracted -έω stems yield λαλῶν, λαλοῦντος, περιπατοῦντι.",
        },
        {
            "value": "aor1_part_act",
            "label": "1st Aorist Active Participle (πέμψας, -ασα, -αν)",
            "columns": ["Case", "Masculine", "Feminine", "Neuter"],
            "rows": [
                ["Nom. sg.", "πέμψας", "πέμψασα", "πέμψαν"],
                ["Gen. sg.", "πέμψαντος", "πεμψάσης", "πέμψαντος"],
                ["Dat. sg.", "πέμψαντι", "πεμψάσῃ", "πέμψαντι"],
                ["Acc. sg.", "πέμψαντα", "πέμψασαν", "πέμψαν"],
                ["Nom. pl.", "πέμψαντες", "πέμψασαι", "πέμψαντα"],
                ["Dat. pl.", "πέμψασι(ν)", "πεμψάσαις", "πέμψασι(ν)"],
            ],
            "note": "Declined like πᾶς, πᾶσα, πᾶν (stem -σαντ-). Examples in John 1: πέμψας, ἐμβλέψας (having looked upon), ἀκούσας (having heard).",
        },
    ],
    "17": [
        {
            "value": "fut_opsomai",
            "label": "Future Middle Indicative (ὄψομαι, I shall see)",
            "columns": ["Person", "Singular", "Plural"],
            "rows": [
                ["1", "ὄψομαι (I shall see)", "ὀψόμεθα (we shall see)"],
                ["2", "ὄψῃ (thou shalt see)", "ὄψεσθε (ye shall see)"],
                ["3", "ὄψεται (he shall see)", "ὄψονται (they shall see)"],
            ],
            "note": "ὁράω is a mixed-class verb: present ὁράω, future ὄψομαι (stem ὀπ- + σ = ψ), 2nd aorist εἶδον, perfect ἑώρακα.",
        },
        {
            "value": "heis_aor2a",
            "label": "εἷς, μία, ἕν & 2nd Aorists with -α Endings",
            "columns": ["Case / Verb", "Masculine / 2nd Aor.", "Feminine / -α Form", "Neuter / Meaning"],
            "rows": [
                ["Nom.", "εἷς", "μία", "ἕν (one)"],
                ["Gen.", "ἑνός", "μιᾶς", "ἑνός"],
                ["Dat.", "ἑνί", "μιᾷ", "ἑνί"],
                ["Acc.", "ἕνα", "μίαν", "ἕν"],
                ["εἶπον", "εἶπον (3 pl.)", "εἶπαν", "they said"],
                ["εἶδον", "εἶδον (3 pl.)", "εἶδαν", "they saw"],
                ["ἦλθον", "ἦλθον (3 pl.)", "ἦλθαν", "they came"],
            ],
            "note": "In the New Testament, three common 2nd aorists (εἶπον, εἶδον, ἦλθον) frequently take 1st-aorist -α endings in the plural (εἶπαν, εἶδαν, ἦλθαν).",
        },
    ],
    "18": [
        {
            "value": "polis_hydor",
            "label": "3rd Declension: πόλις (-εως) & ὕδωρ (ὕδατος)",
            "columns": ["Case", "πόλις (city, sg. / pl.)", "ὕδωρ (water, sg. / pl.)"],
            "rows": [
                ["Nom.", "ἡ πόλις / αἱ πόλεις", "τὸ ὕδωρ / τὰ ὕδατα"],
                ["Gen.", "τῆς πόλεως / τῶν πόλεων", "τοῦ ὕδατος / τῶν ὑδάτων"],
                ["Dat.", "τῇ πόλει / ταῖς πόλεσι(ν)", "τῷ ὕδατι / τοῖς ὕδασι(ν)"],
                ["Acc.", "τὴν πόλιν / τὰς πόλεις", "τὸ ὕδωρ / τὰ ὕδατα"],
            ],
            "note": "Close-vowel ι-stems like πόλις and ἀπόκρισις take -εως in the genitive singular (the accent stays on the antepenult despite the long ω).",
        },
        {
            "value": "syncopated_futpass",
            "label": "Syncopated Stems (πατήρ, ἀνήρ) & 1st Future Passive",
            "columns": ["Case / Form", "πατήρ (father)", "ἀνήρ (man)", "Fut. Pass. (καλέω)"],
            "rows": [
                ["Nom. / 1 sg.", "πατήρ", "ἀνήρ", "κληθήσομαι"],
                ["Gen. / 2 sg.", "πατρός", "ἀνδρός", "κληθήσῃ (thou shalt be called)"],
                ["Dat. / 3 sg.", "πατρί", "ἀνδρί", "κληθήσεται"],
                ["Acc. / 1 pl.", "πατέρα", "ἄνδρα", "κληθησόμεθα"],
                ["Voc. / 3 pl.", "πάτερ", "ἄνερ", "κληθήσονται"],
            ],
            "note": "Syncope drops ε in πατ(έ)ρος → πατρός and ἀν(έ)ρος → ἀνδρός (inserting δ for pronunciation). κληθήσῃ is 1st future passive (-θησ-) of καλέω.",
        },
    ],
    "19": [
        {
            "value": "pres_imper",
            "label": "Present Imperative (Active & Middle/Passive)",
            "columns": ["Person", "Active (λύω)", "Mid./Pass. (λύομαι / ἔρχομαι)"],
            "rows": [
                ["2 sg.", "λῦε (loose!)", "λύου / ἔρχου (come!)"],
                ["3 sg.", "λυέτω", "λυέσθω / ἐρχέσθω"],
                ["2 pl.", "λύετε", "λύεσθε / ἔρχεσθε (come ye!)"],
                ["3 pl.", "λυέτωσαν", "λυέσθωσαν / ἐρχέσθωσαν"],
            ],
            "note": "Note also 2nd aorist imperative ἴδε (see! behold!) and contracted present imperative ἀκολούθει (from ἀκολούθεε, follow!).",
        },
        {
            "value": "tis_meizon",
            "label": "Indefinite τις vs. Interrogative τίς & μείζων",
            "columns": ["Case", "Interrogative (who?)", "Indefinite (anyone)", "μείζων (greater)"],
            "rows": [
                ["Nom. sg.", "τίς, τί", "τις, τι (enclitic)", "μείζων, μεῖζον"],
                ["Gen. sg.", "τίνος", "τινός", "μείζονος"],
                ["Dat. sg.", "τίνι", "τινί", "μείζονι"],
                ["Acc. sg.", "τίνα, τί", "τινά, τι", "μείζονα / μείζω"],
                ["Neut. pl.", "τίνα", "τινά", "μείζονα / μείζω (greater things)"],
            ],
            "note": "Interrogative τίς always keeps an acute on the first syllable; indefinite τις is an enclitic. μείζω contracts μείζο(ν)α; it takes the genitive of comparison (μείζω τούτων).",
        },
    ],
    "20": [
        {
            "value": "ch1_declensions",
            "label": "Chapter 1 Review: The Three Noun Declensions",
            "columns": ["Declension", "Pattern", "Gen. Sing.", "John 1 Examples"],
            "rows": [
                ["1st (Fem.)", "-η / -α (after ε, ι, ρ)", "-ης / -ας", "ἀρχή, φωνή, ἁμαρτία, ὥρα"],
                ["1st (Masc.)", "-ης / -ας", "-ου / -α", "προφήτης, μαθητής, Ἠλίας, Κηφᾶς"],
                ["2nd (Masc./Fem.)", "-ος", "-ου", "λόγος, κύριος, ἡ ὁδός, ἡ ἔρημος"],
                ["2nd (Neut.)", "-ον (pl. -α)", "-ου", "τέκνον, ἴδιον"],
                ["3rd (Cons./ι-stem)", "varies", "-ος / -εως", "πνεῦμα, ὕδωρ, πατήρ, ἀνήρ, πόλις, βασιλεύς"],
            ],
            "note": "Always learn a noun with its nominative, genitive singular, and article — those three facts tell you its declension, stem, and gender.",
        },
        {
            "value": "ch1_tenses",
            "label": "Chapter 1 Review: Verb Tense Systems",
            "columns": ["Tense", "Marker", "Example (John 1)", "Meaning"],
            "rows": [
                ["Present", "present stem", "βαπτίζει, ἔρχεται", "ongoing / general action"],
                ["Imperfect", "augment + pres. stem", "ἦν, ἔφη", "continuous past action"],
                ["Future", "-σ- / -θησ-", "ὄψεσθε, κληθήσῃ", "future action"],
                ["1st Aorist", "aug. + -σα- / -θη-", "ἐμαρτύρησεν, ἀπεκρίθη", "simple past event"],
                ["2nd Aorist", "aug. + 2nd aor. stem", "εἶδον, ἦλθεν, ἔλαβον", "simple past event"],
                ["Perfect", "reduplication + -κα", "ἑώρακα, μεμαρτύρηκα, εὕρηκα", "completed action with present result"],
            ],
            "note": "Of the 95 verbs and 196 nouns/adjectives occurring 50+ times in the New Testament, 42 verbs and 79 nouns/adjectives appear right here in John 1.",
        },
    ],
}

# ---------------------------------------------------------------------------
# 2. EXACT HARPER & WEIDNER (1889) VOCABULARY (words & phrases) — Lessons 11–20
# ---------------------------------------------------------------------------
VOCAB = {
    "11": {
        "words": [
            ["ἀποκρίνομαι", "I answer"],
            ["ἀπόκρισις, -εως, ἡ", "answer"],
            ["ἀρνέομαι", "I deny"],
            ["Ἠλίας, -ου, ὁ", "Elijah"],
            ["ὁμολογέω", "I confess"],
            ["πέμπω", "I send"],
            ["προφήτης, -ου, ὁ", "prophet"],
            ["σεαυτοῦ", "of thyself (masc.)"],
        ],
        "phrases": [
            ["ἠρώτησα, -ας, -ε(ν)", "I asked, thou didst ask, he asked"],
            ["ἠρωτήσαμεν, -ατε, -αν", "we asked, ye asked, they asked"],
            ["ἠρνησάμην, ἠρνήσω, ἠρνήσατο", "I denied, thou deniedst, he denied"],
            ["ἠρνησάμεθα, ἠρνήσασθε, ἠρνήσαντο", "we denied, ye denied, they denied"],
            ["ἀπεκρίθην, -ης, -η", "I answered, thou didst answer, he answered"],
            ["ἀπεκρίθημεν, -ητε, -ησαν", "we answered, ye answered, they answered"],
        ],
    },
    "12": {
        "words": [
            ["βαπτίζω", "I baptize"],
            ["βοάω, -ῶ", "I cry aloud"],
            ["εἰ", "if"],
            ["ἔρημος, -ου, ἡ", "desert"],
            ["εὐθύνω", "I make straight"],
            ["Ἠσαΐας, -ου, ὁ", "Isaiah"],
            ["καθώς", "according as"],
            ["κύριος, -ου, ὁ", "Lord"],
            ["ὁδός, -οῦ, ἡ", "way, road"],
            ["Φαρισαῖος, -ου, ὁ", "Pharisee"],
            ["φημί", "I say"],
            ["φωνή, -ῆς, ἡ", "voice"],
        ],
        "phrases": None,
    },
    "13": {
        "words": [
            ["ἄξιος, -α, -ον", "worthy"],
            ["Βηθανία, -ας, ἡ", "Bethany"],
            ["ἱμάς, ἱμάντος, ὁ", "thong"],
            ["Ἰορδάνης, -ου, ὁ", "Jordan"],
            ["λύω", "I loosen, unloose"],
            ["μέσος, -η, -ον", "middle, midst"],
            ["οἶδα", "I know"],
            ["ὅπου", "where"],
            ["πέραν", "beyond (with gen.)"],
            ["στήκω", "I stand"],
            ["ὕδωρ, ὕδατος, τό", "water"],
            ["ὑπόδημα, -τος, τό", "sandal"],
        ],
        "phrases": None,
    },
    "14": {
        "words": [
            ["αἴρω", "I take away, bear"],
            ["ἁμαρτία, -ας, ἡ", "sin"],
            ["ἀμνός, -οῦ, ὁ", "lamb"],
            ["βλέπω", "I see"],
            ["διά (with acc.)", "on account of"],
            ["ἐπαύριον", "on the morrow"],
            ["ᾔδειν", "I knew"],
            ["ἴδε", "behold! see thou!"],
            ["κἀγώ (= καὶ ἐγώ)", "and I"],
            ["ὑπέρ", "about, in reference to (gen.)"],
            ["φανερόω, -ῶ", "I make manifest"],
        ],
        "phrases": None,
    },
    "15": {
        "words": [
            ["ἅγιος, -α, -ον", "holy"],
            ["εἶδον", "I saw"],
            ["καταβαίνω", "I descend"],
            ["μένω", "I abide, remain"],
            ["οὐρανός, -οῦ, ὁ", "heaven"],
            ["περιστερά, -ᾶς, ἡ", "dove"],
            ["πνεῦμα, -τος, τό", "spirit"],
        ],
        "phrases": None,
    },
    "16": {
        "words": [
            ["ἀκολουθέω, -ῶ", "I follow"],
            ["ἀκούω", "I hear"],
            ["διδάσκαλος, -ου, ὁ", "teacher"],
            ["δύο", "two"],
            ["ἐμβλέπω", "I look at"],
            ["ζητέω, -ῶ", "I seek"],
            ["ἵστημι", "I cause to stand"],
            ["λαλέω, -ῶ", "I speak"],
            ["μαθητής, -οῦ, ὁ", "disciple"],
            ["μεθερμηνεύω", "I interpret"],
            ["πάλιν", "again"],
            ["περιπατέω, -ῶ", "I walk"],
            ["ποῦ", "where?"],
            ["Ῥαββεί", "Rabbi"],
            ["στρέφω", "I turn"],
        ],
        "phrases": None,
    },
    "17": {
        "words": [
            ["ἀδελφός, -οῦ, ὁ", "brother"],
            ["Ἀνδρέας, -ου, ὁ", "Andrew"],
            ["δέκατος, -η, -ον", "tenth"],
            ["εἷς, μία, ἕν", "one"],
            ["εὑρίσκω", "I find"],
            ["Μεσσίας, -ου, ὁ", "Messiah"],
            ["ὄψομαι", "I shall see"],
            ["παρά", "with gen., from beside; with dat., with, beside"],
            ["Πέτρος, -ου, ὁ", "Peter"],
            ["Σίμων, -ωνος, ὁ", "Simon"],
            ["ὥρα, -ας, ἡ", "hour"],
            ["ὡς", "as, about"],
        ],
        "phrases": None,
    },
    "18": {
        "words": [
            ["ἄγω", "I lead, bring"],
            ["Βηθσαϊδά, ἡ (indecl.)", "Bethsaida"],
            ["Γαλιλαία, -ας, ἡ", "Galilee"],
            ["γράφω", "I write"],
            ["ἐξέρχομαι", "I go forth"],
            ["ἑρμηνεύω", "I interpret"],
            ["θέλω", "I will, have in mind"],
            ["Ἰωσήφ, ὁ (indecl.)", "Joseph"],
            ["καλέω, -ῶ", "I call"],
            ["Κηφᾶς, -ᾶ, ὁ", "Cephas"],
            ["Ναθαναήλ, ὁ (indecl.)", "Nathanael"],
            ["Ναζαρέτ, ἡ (indecl.)", "Nazareth"],
            ["πόλις, -εως, ἡ", "city"],
            ["Φίλιππος, -ου, ὁ", "Philip"],
        ],
        "phrases": None,
    },
    "19": {
        "words": [
            ["ἀγαθός, -ή, -όν", "good"],
            ["ἄγγελος, -ου, ὁ", "angel"],
            ["ἀληθῶς", "truly, indeed"],
            ["ἀμήν", "truly, verily"],
            ["ἀναβαίνω", "I go up, ascend"],
            ["ἀνοίγω", "I open"],
            ["βασιλεύς, -έως, ὁ", "king"],
            ["δόλος, -ου, ὁ", "guile, deceit"],
            ["δύναμαι", "I can, am able"],
            ["Ἰσραηλείτης, -ου, ὁ", "Israelite"],
            ["μέγας, μεγάλη, μέγα", "great"],
            ["μείζων, μεῖζον", "greater"],
            ["πόθεν", "whence?"],
            ["πρό", "before (always with gen.)"],
            ["συκῆ, -ῆς, ἡ", "fig-tree"],
            ["τις, τι", "any one, anything"],
            ["ὑπό", "under (here with acc.)"],
            ["ὑποκάτω", "underneath (with gen.)"],
            ["φωνέω, -ῶ", "I call"],
        ],
        "phrases": None,
    },
    "20": {
        "words": [
            ["ἀποκρίνομαι / ὁμολογέω", "I answer / I confess"],
            ["ἀκούω / ἀκολουθέω", "I hear / I follow"],
            ["εὑρίσκω / μένω", "I find / I abide"],
            ["γράφω / λαλέω", "I write / I speak"],
            ["οἶδα / ᾔδειν", "I know / I knew"],
            ["εἶδον / ὄψομαι", "I saw / I shall see"],
            ["προφήτης / μαθητής", "prophet / disciple"],
            ["κύριος / βασιλεύς", "Lord / king"],
            ["ὁδός / πόλις", "way / city"],
            ["πνεῦμα / ὕδωρ", "spirit / water"],
            ["ἁμαρτία / ἀμνός", "sin / lamb"],
            ["οὐρανός / ἄγγελος", "heaven / angel"],
        ],
        "phrases": None,
    },
}

# ---------------------------------------------------------------------------
# 3. EXERCISE-DRIVEN OBSERVATIONS (rules) — 3–4 crisp rules per lesson
# ---------------------------------------------------------------------------
RULES = {
    "11": [
        {
            "title": "First Aorist in All Three Voices",
            "rule": "The first aorist indicative marks simple past action with an augment plus -σα- (active: ἠρώτησεν), -σαμην/-σατο (middle: ἠρνήσατο), or -θη- (passive: ἀπεκρίθη). In compound verbs the augment follows the preposition (ἀπ-ε-κρίθη).",
        },
        {
            "title": "Direct Quotation with ὅτι",
            "rule": "In New Testament Greek, ὅτι often introduces a direct quotation and functions like quotation marks rather than being translated 'that' (ὡμολόγησεν ὅτι Ἐγὼ οὐκ εἰμὶ ὁ Χριστός).",
        },
        {
            "title": "Masculines of the 1st Declension",
            "rule": "Masculine nouns of the 1st declension end in -ης or -ας in the nominative singular (ὁ προφήτης, Ἰωάννης, Ἠλίας) and take -ου in the genitive singular.",
        },
        {
            "title": "Accent on τίς / τί and Standalone οὔ",
            "rule": "Interrogative τίς, τί (who? what?) always keeps its acute accent, and οὐ takes an acute (οὔ) when standing alone as 'No.'",
        },
    ],
    "12": [
        {
            "title": "Feminine Nouns of the 2nd Declension",
            "rule": "A few nouns in -ος are feminine (ἡ ὁδός, way; ἡ ἔρημος, desert). They decline like λόγος, and the feminine article (ἡ, τῆς, τῇ, τήν) reveals their gender.",
        },
        {
            "title": "Periphrastic Pluperfect (ἦσαν + Participle)",
            "rule": "Combining the imperfect of εἰμί (ἦν / ἦσαν) with a perfect passive participle expresses a pluperfect state: ἀπεσταλμένοι ἦσαν, they had been sent.",
        },
        {
            "title": "Liquid First Aorists Reject σ",
            "rule": "Verbs whose stem ends in a liquid (λ, μ, ν, ρ) drop σ in the 1st aorist and lengthen the stem vowel instead (εὐθύνω → εὐθύνατε, make straight!).",
        },
        {
            "title": "Distinguishing εἶ (thou art) vs. εἰ (if)",
            "rule": "The circumflex accent distinguishes εἶ (2nd pers. sing. of εἰμί, thou art) from the unaccented conjunction εἰ (if).",
        },
    ],
    "13": [
        {
            "title": "Finding 3rd-Declension Stems",
            "rule": "Drop -ος from the genitive singular to get the 3rd-declension stem: ὕδατος → ὑδατ-, ὑποδήματος → ὑποδηματ-, ἱμάντος → ἱμαντ-. Neuter -ματ- stems drop final τ in the nominative (ὑπόδημα).",
        },
        {
            "title": "Relative Pronoun ὅς, ἥ, ὅ",
            "rule": "The relative pronoun (who, which: ὅς, ἥ, ὅ; gen. οὗ; acc. ὅν) agrees with its antecedent in gender and number, while its case is determined by its role in its own clause.",
        },
        {
            "title": "Emphatic Subject Pronouns (Syntax Principles 1–2)",
            "rule": "The subject of a finite verb is in the nominative. Because the verb ending already shows person, expressing ἐγώ, σύ, ἡμεῖς, or ὑμεῖς adds emphasis or contrast (ὑμεῖς οὐκ οἴδατε, ἀλλʼ ἐγὼ οἶδα).",
        },
        {
            "title": "οἶδα — Perfect in Form, Present in Meaning",
            "rule": "οἶδα (I know; 2 pl. οἴδατε) is an irregular 2nd perfect used with present meaning. Its pluperfect ᾔδειν means 'I knew.'",
        },
    ],
    "14": [
        {
            "title": "Present Middle & Passive (-ομαι, -ῃ, -εται)",
            "rule": "Deponent verbs like ἔρχομαι (I come) and γίνομαι (I become) use middle/passive endings (-ομαι, -ῃ, -εται, -όμεθα, -εσθε, -ονται) with active meaning.",
        },
        {
            "title": "Crasis (κἀγώ) & Prepositions with Different Cases",
            "rule": "κἀγώ merges καὶ + ἐγώ into one word (marked by the coronis ᾽). Watch preposition cases: διά + genitive = 'through', but διά + accusative (διὰ τοῦτο) = 'on account of.'",
        },
        {
            "title": "Omitted 3rd-Person Subject & Verb Agreement (Principles 3–4)",
            "rule": "A finite verb agrees with its subject in number and person, and a 3rd-person subject pronoun is normally omitted when clear from context (καὶ ὡμολόγησεν καὶ οὐκ ἠρνήσατο).",
        },
        {
            "title": "First Aorist Passive Subjunctive (φανερωθῇ)",
            "rule": "In ἵνα φανερωθῇ (that he might be made manifest), -θ- marks the 1st aorist passive and -ῇ marks the 3rd pers. sing. subjunctive.",
        },
    ],
    "15": [
        {
            "title": "Perfect Active Indicative (-κα)",
            "rule": "The perfect active (ἑώρακα, I have seen; μεμαρτύρηκα, I have borne witness) pairs reduplication with -κα to express a completed act whose result still stands.",
        },
        {
            "title": "Neuter Plural Subject with Singular Verb (Principle 5)",
            "rule": "A neuter plural subject frequently takes a singular verb in Greek: πάντα διʼ αὐτοῦ ἐγένετο; ταῦτα ἐν Βηθανίᾳ ἐγένετο.",
        },
        {
            "title": "Predicate Nominative after Copulative Verbs (Principle 6)",
            "rule": "After linking verbs like εἰμί and γίνομαι, the predicate noun stands in the same case as the subject (ὁ λόγος σὰρξ ἐγένετο; ἐγὼ οὐκ εἰμὶ ὁ Χριστός).",
        },
        {
            "title": "Subjunctive with ἄν (ἐφʼ ὃν ἂν ἴδῃς)",
            "rule": "In a relative clause with ἄν, the subjunctive (ἴδῃς, from εἶδον) expresses an indefinite condition: 'upon whomever you may see.'",
        },
    ],
    "16": [
        {
            "title": "Article + Participle = 'He Who / Those Who' (Principle 8)",
            "rule": "An attributive participle with the article acts as a noun and is best translated with a relative clause: ὁ αἴρων (he who takes away), τοῖς πέμψασιν (to those who sent).",
        },
        {
            "title": "Case Governance: ἀκούω (Gen.) & ἀκολουθέω (Dat.)",
            "rule": "Verbs of hearing often take the genitive of the person heard (ἤκουσαν αὐτοῦ λαλοῦντος), while verbs of following take the dative (ἠκολούθησαν αὐτῷ).",
        },
        {
            "title": "Present (-ων) vs. 1st Aorist (-ας) Active Participles",
            "rule": "Present active participles end in -ων, -ουσα, -ον (stem -οντ-; contracted λαλοῦντος, περιπατοῦντι); 1st aorist active participles end in -ας, -ασα, -αν (stem -σαντ-, e.g., ἐμβλέψας).",
        },
        {
            "title": "Agreement of Participles & Adjectives (Principle 7)",
            "rule": "Participles, adjectives, and the article agree with the noun they modify in case, number, and gender (τῷ Ἰησοῦ περιπατοῦντι, dat. sg. masc.).",
        },
    ],
    "17": [
        {
            "title": "Future Middle ὄψομαι (I Shall See)",
            "rule": "ὁράω uses the future middle ὄψομαι (2 sg. ὄψῃ, 2 pl. ὄψεσθε) for 'shall see,' built from stem ὀπ- + σ → ψ.",
        },
        {
            "title": "Second Aorists with -α Endings (εἶπαν, εἶδαν, ἦλθαν)",
            "rule": "In New Testament Greek, εἶπον, εἶδον, and ἦλθον often take 1st-aorist -α endings in the plural (εἶπαν, εἶδαν, ἦλθαν) with no change in meaning.",
        },
        {
            "title": "Predicate Adjectives & the Article (Principles 9–10)",
            "rule": "A predicate adjective agrees with its subject (ὥρα ἦν ὡς δεκάτη). Predicate nouns usually omit the article; when they include it (ἐγὼ οὐκ εἰμὶ ὁ Χριστός), they assert exact identity.",
        },
        {
            "title": "παρά with Genitive vs. Dative",
            "rule": "παρά + genitive means 'from beside' (παρὰ θεοῦ, from God), while παρά + dative means 'with / beside' (παρʼ αὐτοῖς ἔμεινεν, he abode with them).",
        },
    ],
    "18": [
        {
            "title": "Attributive Position (Principle 11)",
            "rule": "An attributive adjective or phrase may come before or after its noun, but always has the article immediately before it: τὸ ἀληθινὸν φῶς or τὸ φῶς τὸ ἀληθινόν; τὸν ἀδελφὸν τὸν ἴδιον.",
        },
        {
            "title": "Close-Vowel Stems (πόλις, πόλεως) & Syncopation (πατήρ, ἀνήρ)",
            "rule": "ι-stems like πόλις take -εως in the genitive singular (πόλεως). πατήρ and ἀνήρ drop ε in the genitive/dative singular (πατρός, ἀνδρός — with δ inserted for ease of sound).",
        },
        {
            "title": "First Future Passive (-θήσομαι)",
            "rule": "Adding -θησ- to the passive stem forms the 1st future passive: κληθήσῃ (thou shalt be called, from καλέω).",
        },
        {
            "title": "Irregular Aorists: ἤγαγεν, ἠθέλησεν, ἐξελθεῖν",
            "rule": "ἄγω forms a reduplicated 2nd aorist ἤγαγεν (he brought), θέλω takes aorist ἠθέλησεν (he willed), and ἐξέρχομαι forms 2nd aorist infinitive ἐξελθεῖν (to go forth).",
        },
    ],
    "19": [
        {
            "title": "Present Imperative (Active & Middle/Passive)",
            "rule": "Commands use -ε / -ετε in the active (ἀκολούθει < ἀκολούθεε) and -ου / -εσθε in the middle/passive (ἔρχου, come!; ἔρχεσθε, come ye!). Note also 2nd aorist imperative ἴδε (see!).",
        },
        {
            "title": "Indefinite τις vs. Interrogative τίς",
            "rule": "Interrogative τίς, τί (who? what?) always carries an acute on the first syllable, whereas indefinite τις, τι (anyone, anything) is an enclitic (δύναταί τι ἀγαθὸν εἶναι;).",
        },
        {
            "title": "Comparative μείζω + Genitive of Comparison",
            "rule": "μείζων (irregular comparative of μέγας, great) contracts neut. pl. μείζονα to μείζω (greater things). Comparisons use the genitive without 'than': μείζω τούτων (greater things than these).",
        },
        {
            "title": "Proper & Indeclinable Names (Principles 12–13)",
            "rule": "Greek proper names may appear with or without the article (Ἰωάννης or ὁ Ἰωάννης). Indeclinable names (Ἰσραήλ, Ναθαναήλ, Ἰωσήφ) usually take the article in oblique cases to show their case.",
        },
    ],
    "20": [
        {
            "title": "Mastering the 3 Declensions",
            "rule": "Every Greek noun belongs to the 1st (-α/-η, masc. -ης/-ας), 2nd (-ος/-ον), or 3rd (consonant/ι-stem, gen. -ος/-εως) declension. Learn nominative, genitive, and article together.",
        },
        {
            "title": "Recognizing the 6 Tense Stems",
            "rule": "Identify verbs by their stem markers: augment (past), -σ- (future), -σα-/-θη- (1st aorist), reduplication + -κα (perfect), and -ων/-ας/-μενος (participles).",
        },
        {
            "title": "Core Syntax of Chapter 1 (Principles 1–13)",
            "rule": "Watch agreement (verbs with subjects, adjectives/participles with nouns), neuter plurals with singular verbs, attributive article placement, and articular participles ('he who...').",
        },
    ],
}

# ---------------------------------------------------------------------------
# 4 & 5. VERBATIM HARPER & WEIDNER (1889) EXERCISES + FLEXIBLE WORD ORDER
# ---------------------------------------------------------------------------
PRACTICE = {
    "11": [
        gk_en("h11_1", "Exercise 2.1", "Σὺ τίς εἶ; σὺ Ἰωάννης εἶ;", "Who art thou? Art thou John?", ["Who is he? Is he John?", "What sayest thou? I am John.", "Art thou the prophet? Art thou Elijah?"]),
        gk_en("h11_2", "Exercise 2.2", "Ἐγὼ οὐκ εἰμὶ ὁ προφήτης.", "I am not the prophet.", ["I am the prophet.", "Thou art not the prophet.", "I am not the Christ."]),
        gk_en("h11_3", "Exercise 2.3", "Ἠρώτησεν αὐτόν· Τίς εἶ; καὶ ἀπεκρίθη· Ἐγώ εἰμι Ἰωάννης.", "He asked him, Who art thou? And he answered, I am John.", ["They asked him, Who art thou? And he denied.", "He said to him, Art thou Elijah? And he answered, No.", "He asked John, Art thou the prophet? And he confessed."]),
        gk_en("h11_4", "Exercise 2.4", "Αὐτοῖς ἀπόκρισιν δίδωμι.", "I give an answer to them.", ["He gave an answer to them.", "The answer was given to them.", "We may give an answer to them."]),
        gk_en("h11_5", "Exercise 2.5", "Τί λέγεις περὶ σεαυτοῦ;", "What sayest thou concerning thyself?", ["Who art thou? What dost thou say?", "What does he say concerning himself?", "Why dost thou witness concerning thyself?"]),
        gk_en("h11_6", "Exercise 2.6", "Ἐγώ εἰμι τὸ φῶς τοῦ κόσμου.", "I am the light of the world.", ["He was the light of the world.", "I am not the light of the world.", "The light shines in the world."]),
        gk_en("h11_7", "Exercise 2.7", "Αὐτῷ ἀπόκρισιν ἔδωκεν.", "He gave an answer to him.", ["I give an answer to him.", "An answer was given to him.", "They gave an answer to him."]),
        gk_en("h11_8", "Exercise 2.8", "Ἡ ἀπόκρισις αὐτοῖς ἐδόθη.", "The answer was given to them.", ["He gave the answer to them.", "They gave an answer to him.", "The law was given to them."]),
        gk_en("h11_9", "Exercise 2.9", "Φαίνει, φωτίζει, μαρτυρεῖ, ἐστίν· ἐγένετο, ἔλαβον, κατέλαβεν, παρέλαβον, ἦλθεν· ἐσκήνωσεν, ἠρώτησεν, ἠρώτησαν· ἐδόθη, ἀπεκρίθη.", "shines, lighteth, witnesses, is; became, took, apprehended, received, came; dwelt, asked, they asked; was given, answered.", ["shone, lighted, witnessed, was; becomes, takes, apprehends, receives, comes.", "I shine, I witness, I dwell, I ask, I answer.", "they shine, they witness, they became, they answered."]),
        en_gk("h11_10", "Exercise 3.1", "Art thou the prophet?", ["σὺ", "εἶ", "ὁ", "προφήτης;"], clauses=[[["σὺ"], ["εἶ"], ["ὁ", "προφήτης;"]]]),
        en_gk("h11_11", "Exercise 3.2", "He says, I am not.", ["λέγει,", "οὐκ", "εἰμί"], clauses=[[["λέγει,"]], [["οὐκ", "εἰμί"]]]),
        en_gk("h11_12", "Exercise 3.3", "He said to him, Who art thou?", ["εἶπεν", "αὐτῷ,", "τίς", "εἶ;"], clauses=[[["εἶπεν"], ["αὐτῷ,"]], [["τίς"], ["εἶ;"]]]),
        en_gk("h11_13", "Exercise 3.4", "What sayest thou of thyself?", ["τί", "λέγεις", "περὶ", "σεαυτοῦ;"], clauses=[[["τί"], ["λέγεις"], ["περὶ", "σεαυτοῦ;"]]]),
        en_gk("h11_14", "Exercise 3.5", "He answered, I am not a priest, but I am a prophet.", ["ἀπεκρίθη,", "οὐκ", "εἰμὶ", "ἱερεύς,", "ἀλλὰ", "προφήτης", "εἰμί"], clauses=[[["ἀπεκρίθη,"]], [["οὐκ", "εἰμὶ"], ["ἱερεύς,"]], [["ἀλλὰ"]], [["προφήτης"], ["εἰμί"]]]),
        en_gk("h11_15", "Exercise 3.6", "The law gave an answer to them.", ["ὁ", "νόμος", "ἀπόκρισιν", "αὐτοῖς", "ἔδωκεν"], clauses=[[["ὁ", "νόμος"], ["ἀπόκρισιν"], ["αὐτοῖς"], ["ἔδωκεν"]]]),
        en_gk("h11_16", "Exercise 3.7", "John confessed and denied not.", ["Ἰωάννης", "ὡμολόγησεν", "καὶ", "οὐκ", "ἠρνήσατο"], clauses=[[["Ἰωάννης"], ["ὡμολόγησεν"]], [["καὶ"]], [["οὐκ", "ἠρνήσατο"]]]),
        en_gk("h11_17", "Exercise 3.8", "He came that he might witness concerning the Christ, who is the light of the world.", ["ἦλθεν", "ἵνα", "μαρτυρήσῃ", "περὶ", "τοῦ", "Χριστοῦ,", "ὅς", "ἐστιν", "τὸ", "φῶς", "τοῦ", "κόσμου"], clauses=[[["ἦλθεν"]], [["ἵνα"]], [["μαρτυρήσῃ"], ["περὶ", "τοῦ", "Χριστοῦ,"]], [["ὅς"], ["ἐστιν"], ["τὸ", "φῶς", "τοῦ", "κόσμου"]]]),
        en_gk("h11_18", "Exercise 3.9", "I give, he gave, we may give, it was given.", ["δίδωμι,", "ἔδωκεν,", "δῶμεν,", "ἐδόθη"]),
    ],
    "12": [
        gk_en("h12_1", "Exercise 1.1", "Ἔφη· Ἐγὼ φῶς ἐρχόμενον εἰς τὸν κόσμον.", "He said, I [am] a light coming into the world.", ["He said, I am the voice crying in the desert.", "I say, The light came into the world.", "He answered, I am not the light of the world."]),
        gk_en("h12_2", "Exercise 1.2", "Τὴν ὁδὸν κυρίου οἶδα.", "I know the way of the Lord.", ["Make straight the way of the Lord.", "He knows the way of the prophet.", "We do not know the way of the Lord."]),
        gk_en("h12_3", "Exercise 1.3", "Εἶπεν οὖν αὐτῷ Ἠσαΐας· Ὁ προφήτης εἶ σύ;", "Isaiah therefore said to him, Art thou the prophet?", ["He said therefore, As Isaiah the prophet said.", "Isaiah answered him, I am not the prophet.", "They asked him, Art thou Isaiah the prophet?"]),
        gk_en("h12_4", "Exercise 1.4", "Καὶ ὡμολόγησεν ὅτι Ἐγώ εἰμι Φαρισαῖος.", "And he confessed, I am a Pharisee.", ["And he denied, saying, I am not a Pharisee.", "And those who were sent were of the Pharisees.", "And he confessed that he was the prophet."]),
        gk_en("h12_5", "Exercise 1.5", "Καὶ ἠρώτησεν αὐτὸν καὶ εἶπεν αὐτῷ· Τί οὖν μαρτυρεῖς εἰ σὺ οὐκ εἶ ὁ προφήτης;", "And he asked him and said to him, Why then dost thou bear witness if thou art not the prophet?", ["And they asked him, Why then dost thou baptize if thou art not the Christ?", "And he answered him, Why dost thou ask me?", "And he said to him, Thou art not the prophet."]),
        gk_en("h12_6", "Exercise 1.6", "Ἐν ἀρχῇ ἦν ἐν τῇ ἐρήμῳ, καὶ ὁ κόσμος αὐτὸν οὐκ ἔγνω.", "In the beginning he was in the desert, and the world knew him not.", ["He was in the world, and the world was made through him.", "In the desert was a voice crying, and the Pharisees knew him not.", "In the beginning he was with God, and the darkness did not apprehend him."]),
        gk_en("h12_7", "Exercise 1.7", "Ὁ ὀπίσω μου ἐρχόμενος ἔμπροσθέν μου γέγονεν.", "He who comes after me has become before me.", ["He who comes before me was after me.", "I come after him who was before me.", "He who is in the desert comes after me."]),
        gk_en("h12_8", "Exercise 1.8", "Οἱ ἐρχόμενοι ἦσαν ἐκ τῶν Φαρισαίων.", "Those who were coming were of the Pharisees.", ["Those who had been sent were of the Pharisees.", "The Pharisees came to him in the desert.", "Those who came were not Pharisees."]),
        en_gk("h12_9", "Exercise 2(b).1", "Why then does he witness concerning him?", ["τί", "οὖν", "μαρτυρεῖ", "περὶ", "αὐτοῦ;"], clauses=[[["τί", "οὖν"], ["μαρτυρεῖ"], ["περὶ", "αὐτοῦ;"]]]),
        en_gk("h12_10", "Exercise 2(b).2", "He answered them saying, This is the true light.", ["ἀπεκρίθη", "αὐτοῖς", "λέγων,", "τοῦτό", "ἐστιν", "τὸ", "φῶς", "τὸ", "ἀληθινόν"], clauses=[[["ἀπεκρίθη"], ["αὐτοῖς"], ["λέγων,"]], [["τοῦτό", "ἐστιν"], ["τὸ", "φῶς", "τὸ", "ἀληθινόν"]]]),
        en_gk("h12_11", "Exercise 2(b).3", "This was he who said, I am not Elijah.", ["οὗτος", "ἦν", "ὁ", "εἰπών,", "οὐκ", "εἰμὶ", "Ἠλίας"], clauses=[[["οὗτος"], ["ἦν"], ["ὁ", "εἰπών,"]], [["οὐκ", "εἰμὶ"], ["Ἠλίας"]]]),
        en_gk("h12_12", "Exercise 2(b).4", "He makes straight the way of the prophet.", ["εὐθύνει", "τὴν", "ὁδὸν", "τοῦ", "προφήτου"], clauses=[[["εὐθύνει"], ["τὴν", "ὁδὸν", "τοῦ", "προφήτου"]]]),
        en_gk("h12_13", "Exercise 2(b).5", "They were in the desert.", ["ἦσαν", "ἐν", "τῇ", "ἐρήμῳ"], clauses=[[["ἦσαν"], ["ἐν", "τῇ", "ἐρήμῳ"]]]),
        en_gk("h12_14", "Exercise 2(b).6", "No one has at-any-time seen the prophet.", ["τὸν", "προφήτην", "οὐδεὶς", "ἑώρακεν", "πώποτε"], clauses=[[["τὸν", "προφήτην"], ["οὐδεὶς"], ["ἑώρακεν"], ["πώποτε"]]]),
        en_gk("h12_15", "Exercise 2(b).7", "I am the way, the truth, and the life.", ["ἐγώ", "εἰμι", "ἡ", "ὁδὸς", "καὶ", "ἡ", "ἀλήθεια", "καὶ", "ἡ", "ζωή"], clauses=[[["ἐγώ", "εἰμι"], ["ἡ", "ὁδὸς", "καὶ", "ἡ", "ἀλήθεια", "καὶ", "ἡ", "ζωή"]]]),
        en_gk("h12_16", "Exercise 2(b).8", "I am the voice of one crying in the darkness of the world.", ["ἐγώ", "εἰμι", "φωνὴ", "βοῶντος", "ἐν", "τῇ", "σκοτίᾳ", "τοῦ", "κόσμου"], clauses=[[["ἐγώ", "εἰμι"], ["φωνὴ", "βοῶντος"], ["ἐν", "τῇ", "σκοτίᾳ", "τοῦ", "κόσμου"]]]),
        en_gk("h12_17", "Exercise 2(b).9", "He was in the bosom of the Father.", ["ἦν", "εἰς", "τὸν", "κόλπον", "τοῦ", "πατρός"], clauses=[[["ἦν"], ["εἰς", "τὸν", "κόλπον", "τοῦ", "πατρός"]]]),
    ],
    "13": [
        gk_en("h13_1", "Exercise 3.1", "Αὐτῷ ἀπεκρίθη λέγων· Ἐκ τῆς χάριτος αὐτοῦ ἡμεῖς πάντες ἐλάβομεν.", "He answered him saying, Out of his grace we all received.", ["He answered them saying, Out of his fullness we all received.", "I answered him saying, We received grace and truth.", "He said to him, All men received his grace."]),
        gk_en("h13_2", "Exercise 3.2", "Οὐκ εἰμὶ ἄξιος ἵνα μαρτυρήσω περὶ τῆς ἀληθείας.", "I am not worthy that I should bear witness concerning the truth.", ["I am not worthy to unloose the thong of his sandal.", "He is worthy to bear witness concerning the light.", "We are not worthy to know the truth."]),
        gk_en("h13_3", "Exercise 3.3", "Τὸν ἱμάντα τῶν ὑποδημάτων αὐτοῦ λύω.", "I unloose the thong of his sandals.", ["I am not worthy to unloose the thong of his sandal.", "He unlooses the thong of my sandals.", "We unloosed the thongs of their sandals."]),
        gk_en("h13_4", "Exercise 3.4", "Πέραν τῆς Βηθανίας, ὅπου ὁ προφήτης ἐσκήνωσεν, ταῦτα ἐγένετο.", "Beyond Bethany, where the prophet dwelt, these things were done.", ["In Bethany beyond the Jordan, where John was baptizing, these things were done.", "Beyond the Jordan, where the prophet was, he bore witness.", "In Bethany the prophet dwelt and spoke these things."]),
        gk_en("h13_5", "Exercise 3.5", "Τὴν ἀπόκρισιν ταύτην τοῖς πέμψασιν ἡμᾶς ἔδωκα.", "I gave this answer to those who sent us.", ["That we may give an answer to those who sent us.", "He gave this answer to those who sent him.", "They gave an answer to the Pharisees who sent them."]),
        en_gk("h13_6", "Exercise 4.1", "Ye do not know them, but I know them.", ["ὑμεῖς", "οὐκ", "οἴδατε", "αὐτούς,", "ἀλλʼ", "ἐγὼ", "οἶδα", "αὐτούς"], clauses=[[["ὑμεῖς"], ["οὐκ", "οἴδατε"], ["αὐτούς,"]], [["ἀλλʼ"]], [["ἐγὼ"], ["οἶδα"], ["αὐτούς"]]]),
        en_gk("h13_7", "Exercise 4.2", "John baptizes beyond the Jordan, where the prophet bears witness.", ["Ἰωάννης", "βαπτίζει", "πέραν", "τοῦ", "Ἰορδάνου,", "ὅπου", "ὁ", "προφήτης", "μαρτυρεῖ"], clauses=[[["Ἰωάννης"], ["βαπτίζει"], ["πέραν", "τοῦ", "Ἰορδάνου,"]], [["ὅπου"]], [["ὁ", "προφήτης"], ["μαρτυρεῖ"]]]),
        en_gk("h13_8", "Exercise 4.3", "I see the man of God.", ["ὁρῶ", "τὸν", "ἄνθρωπον", "τοῦ", "θεοῦ"], clauses=[[["ὁρῶ"], ["τὸν", "ἄνθρωπον", "τοῦ", "θεοῦ"]]]),
        en_gk("h13_9", "Exercise 4.4", "This is he who said, He who comes after me has been before me.", ["οὗτός", "ἐστιν", "ὁ", "εἰπών,", "ὁ", "ὀπίσω", "μου", "ἐρχόμενος", "ἔμπροσθέν", "μου", "γέγονεν"], clauses=[[["οὗτός", "ἐστιν"], ["ὁ", "εἰπών,"]], [["ὁ", "ὀπίσω", "μου", "ἐρχόμενος"], ["ἔμπροσθέν", "μου"], ["γέγονεν"]]]),
        en_gk("h13_10", "Exercise 4.5", "The prophet is worthy that he should bear witness concerning the Christ.", ["ὁ", "προφήτης", "ἄξιός", "ἐστιν", "ἵνα", "μαρτυρήσῃ", "περὶ", "τοῦ", "Χριστοῦ"], clauses=[[["ὁ", "προφήτης"], ["ἄξιός", "ἐστιν"]], [["ἵνα"]], [["μαρτυρήσῃ"], ["περὶ", "τοῦ", "Χριστοῦ"]]]),
        en_gk("h13_11", "Exercise 4.6", "We beheld the glory of the only-begotten of the Father.", ["ἐθεασάμεθα", "τὴν", "δόξαν", "τοῦ", "μονογενοῦς", "παρὰ", "πατρός"], clauses=[[["ἐθεασάμεθα"], ["τὴν", "δόξαν", "τοῦ", "μονογενοῦς", "παρὰ", "πατρός"]]]),
        en_gk("h13_12", "Exercise 4.7", "Art thou a prophet? He answered, No.", ["προφήτης", "εἶ", "σύ;", "ἀπεκρίθη,", "οὔ"], clauses=[[["προφήτης"], ["εἶ"], ["σύ;"]], [["ἀπεκρίθη,"]], [["οὔ"]]]),
        en_gk("h13_13", "Exercise 4.8", "This man and his father came from beyond Jordan.", ["οὗτος", "ὁ", "ἄνθρωπος", "καὶ", "ὁ", "πατὴρ", "αὐτοῦ", "ἦλθον", "πέραν", "τοῦ", "Ἰορδάνου"], clauses=[[["οὗτος", "ὁ", "ἄνθρωπος", "καὶ", "ὁ", "πατὴρ", "αὐτοῦ"], ["ἦλθον"], ["πέραν", "τοῦ", "Ἰορδάνου"]]]),
        en_gk("h13_14", "Exercise 4.9", "The laws were given through the prophets.", ["οἱ", "νόμοι", "διὰ", "τῶν", "προφητῶν", "ἐδόθησαν"], clauses=[[["οἱ", "νόμοι"], ["διὰ", "τῶν", "προφητῶν"], ["ἐδόθησαν"]]]),
        en_gk("h13_15", "Exercise 4.10", "If thou art not a prophet, why then dost thou bear witness concerning the light, coming into the world?", ["εἰ", "σὺ", "οὐκ", "εἶ", "προφήτης,", "τί", "οὖν", "μαρτυρεῖς", "περὶ", "τοῦ", "φωτός,", "ἐρχομένου", "εἰς", "τὸν", "κόσμον;"], clauses=[[["εἰ"]], [["σὺ"], ["οὐκ", "εἶ"], ["προφήτης,"]], [["τί", "οὖν"], ["μαρτυρεῖς"], ["περὶ", "τοῦ", "φωτός,"], ["ἐρχομένου", "εἰς", "τὸν", "κόσμον;"]]]),
    ],
    "14": [
        gk_en("h14_1", "Exercise 3.1", "Τὸν ἄνθρωπον ἐρχόμενον πρὸς αὐτοὺς βλέπουσιν.", "They see the man coming to them.", ["He sees Jesus coming to him.", "They saw the prophet coming from God.", "The man sees them coming to him."]),
        gk_en("h14_2", "Exercise 3.2", "Καὶ λέγει· Οὐκ εἰμὶ ὁ ἀνὴρ ἀπεσταλμένος παρὰ θεοῦ.", "And he says, I am not the man sent from God.", ["And he says, I am the man sent from God.", "There was a man sent from God.", "And he answered, I am not the prophet of God."]),
        gk_en("h14_3", "Exercise 3.3", "Οὗτός ἐστιν ὁ ἀμνὸς τοῦ θεοῦ· ὁ ὀπίσω μου ἐρχόμενος ἔμπροσθέν μου γέγονεν.", "This is the Lamb of God; he who comes after me has become before me.", ["Behold the Lamb of God who takes away the sin of the world.", "This is the man of whom I said, He was before me.", "He who comes after me is the Lamb of God."]),
        gk_en("h14_4", "Exercise 3.4", "Εἰς τὸν κόσμον ἦλθεν, κἀγὼ οὐκ ᾔδειν αὐτόν.", "He came into the world, and I knew him not.", ["He was in the world, and the world knew him not.", "I came into the world, and they knew me not.", "He came to Israel, and I knew him."]),
        gk_en("h14_5", "Exercise 3.5", "Ἔρχεται ὁ προφήτης λέγων· Διὰ τοῦτο ἦλθον ἐν ὕδατι βαπτίζων.", "The prophet comes saying, On account of this I came baptizing in water.", ["John came saying, I baptize in water.", "The prophet came that he might baptize Israel in water.", "He comes saying, Why then dost thou baptize in water?"]),
        gk_en("h14_6", "Exercise 3.6", "Ἔρχεται ἵνα περὶ τοῦ φωτὸς μαρτυρήσῃ, καὶ ἵνα ὁ Χριστὸς τῷ Ἰσραὴλ φανερωθῇ.", "He comes that he may bear witness concerning the light, and that Christ may be made manifest to Israel.", ["He came that Israel might believe in the light.", "Christ comes to bear witness concerning Israel.", "He came baptizing in water that he might know Christ."]),
        gk_en("h14_7", "Exercise 3.7", "Τὴν ἁμαρτίαν τῶν ἀνθρώπων τὸ φῶς τοῦ κόσμου αἴρει.", "The light of the world takes away the sin of men.", ["The Lamb of God takes away the sin of the world.", "The sin of the world did not apprehend the light.", "The light of men shines in the darkness."]),
        en_gk("h14_8", "Exercise 4(b).1", "This is the lamb of God which beareth the sin of the world.", ["οὗτός", "ἐστιν", "ὁ", "ἀμνὸς", "τοῦ", "θεοῦ", "ὁ", "αἴρων", "τὴν", "ἁμαρτίαν", "τοῦ", "κόσμου"], clauses=[[["οὗτός", "ἐστιν"], ["ὁ", "ἀμνὸς", "τοῦ", "θεοῦ"], ["ὁ", "αἴρων", "τὴν", "ἁμαρτίαν", "τοῦ", "κόσμου"]]]),
        en_gk("h14_9", "Exercise 4(b).2", "There was a man sent from God.", ["ἐγένετο", "ἄνθρωπος", "ἀπεσταλμένος", "παρὰ", "θεοῦ"], clauses=[[["ἐγένετο"], ["ἄνθρωπος"], ["ἀπεσταλμένος", "παρὰ", "θεοῦ"]]]),
        en_gk("h14_10", "Exercise 4(b).3", "He comes after me, but he has been before me.", ["ὀπίσω", "μου", "ἔρχεται,", "ἀλλὰ", "ἔμπροσθέν", "μου", "γέγονεν"], clauses=[[["ὀπίσω", "μου"], ["ἔρχεται,"]], [["ἀλλὰ"]], [["ἔμπροσθέν", "μου"], ["γέγονεν"]]]),
        en_gk("h14_11", "Exercise 4(b).4", "He came that he might bear witness concerning the light, and that Christ might be manifested to Israel.", ["ἦλθεν", "ἵνα", "μαρτυρήσῃ", "περὶ", "τοῦ", "φωτός,", "καὶ", "ἵνα", "ὁ", "Χριστὸς", "τῷ", "Ἰσραὴλ", "φανερωθῇ"], clauses=[[["ἦλθεν"]], [["ἵνα"]], [["μαρτυρήσῃ"], ["περὶ", "τοῦ", "φωτός,"]], [["καὶ", "ἵνα"]], [["ὁ", "Χριστὸς"], ["τῷ", "Ἰσραὴλ"], ["φανερωθῇ"]]]),
        en_gk("h14_12", "Exercise 4(b).5", "I am not a prophet, but I know the prophet.", ["οὐκ", "εἰμὶ", "προφήτης,", "ἀλλὰ", "τὸν", "προφήτην", "οἶδα"], clauses=[[["οὐκ", "εἰμὶ"], ["προφήτης,"]], [["ἀλλὰ"]], [["τὸν", "προφήτην"], ["οἶδα"]]]),
        en_gk("h14_13", "Exercise 4(b).6", "I knew this man.", ["ᾔδειν", "τοῦτον", "τὸν", "ἄνθρωπον"], clauses=[[["ᾔδειν"], ["τοῦτον", "τὸν", "ἄνθρωπον"]]]),
        en_gk("h14_14", "Exercise 4(b).7", "The law was not given through John, but through Moses.", ["ὁ", "νόμος", "οὐ", "διὰ", "Ἰωάννου", "ἐδόθη,", "ἀλλὰ", "διὰ", "Μωϋσέως"], clauses=[[["ὁ", "νόμος"], ["οὐ", "διὰ", "Ἰωάννου"], ["ἐδόθη,"]], [["ἀλλὰ", "διὰ", "Μωϋσέως"]]]),
    ],
    "15": [
        gk_en("h15_1", "Exercise 4.1", "Τὸ πνεῦμα ὡς περιστερὰ ἐξ οὐρανοῦ καταβαίνει.", "The Spirit descends as a dove out of heaven.", ["I have beheld the Spirit descending as a dove.", "The dove descended from heaven upon him.", "The Spirit abides in heaven."]),
        gk_en("h15_2", "Exercise 4.2", "Περὶ τῆς ἀληθείας ἐμαρτύρησεν ὁ μαθητής.", "The disciple bore witness concerning the truth.", ["John bore witness concerning the light.", "The disciple knew the truth.", "The prophet bore witness concerning the Spirit."]),
        gk_en("h15_3", "Exercise 4.3", "Ἐν ὕδατι βαπτίζει καὶ μαρτυρεῖ περὶ αὐτοῦ.", "He baptizes in water and bears witness concerning him.", ["He baptizes in the Holy Spirit and bears witness.", "I baptize in water and know him not.", "They baptize in water and witness to the truth."]),
        gk_en("h15_4", "Exercise 4.4", "Ὁ αἴρων τὴν ἁμαρτίαν τοῦ κόσμου, ἐκεῖνός μοι εἶπεν· Οὗτός ἐστιν ὁ προφήτης.", "He who takes away the sin of the world, that one said to me, This is the prophet.", ["He who sent me to baptize said to me, This is the Son of God.", "This is the prophet who takes away the sin of the world.", "That one said to me, Behold the Lamb of God."]),
        gk_en("h15_5", "Exercise 4.5", "Εἶδον τὸ πνεῦμα καταβαῖνον καὶ μένον ἐπʼ αὐτόν.", "I saw the Spirit descending and abiding upon him.", ["I have beheld the Spirit descending out of heaven.", "He saw the Spirit abiding upon the Son of God.", "We saw the Holy Spirit coming from heaven."]),
        gk_en("h15_6", "Exercise 4.6", "Ἑώρακα τὸν υἱὸν τοῦ θεοῦ.", "I have seen the Son of God.", ["I have borne witness that this is the Son of God.", "No one has seen God at any time.", "We saw the Son of Man."]),
        gk_en("h15_7", "Exercise 4.7", "Κέκραγεν λέγων· Οὗτος ἦν ὃν εἶπον· Ὁ ὀπίσω μου ἐρχόμενος ἔμπροσθέν μου γέγονεν.", "He cried saying, This was he of whom I said, He who comes after me has become before me.", ["He bore witness saying, This is the Son of God.", "He cried saying, I am the voice of one crying in the desert.", "I said, He who was before me comes after me."]),
        gk_en("h15_8", "Exercise 4.8", "Οὗτός ἐστιν ὁ μονογενὴς υἱὸς τοῦ θεοῦ.", "This is the only-begotten Son of God.", ["This is the Lamb of God.", "He was the only-begotten from the Father.", "I have seen the Son of God."]),
        en_gk("h15_9", "Exercise 5.1", "I saw the son of man coming from heaven.", ["εἶδον", "τὸν", "υἱὸν", "τοῦ", "ἀνθρώπου", "ἐρχόμενον", "ἐξ", "οὐρανοῦ"], clauses=[[["εἶδον"], ["τὸν", "υἱὸν", "τοῦ", "ἀνθρώπου"], ["ἐρχόμενον", "ἐξ", "οὐρανοῦ"]]]),
        en_gk("h15_10", "Exercise 5.2", "I have beheld the Holy Spirit descending upon him.", ["τεθέαμαι", "τὸ", "πνεῦμα", "τὸ", "ἅγιον", "καταβαῖνον", "ἐπʼ", "αὐτόν"], clauses=[[["τεθέαμαι"], ["τὸ", "πνεῦμα", "τὸ", "ἅγιον"], ["καταβαῖνον", "ἐπʼ", "αὐτόν"]]]),
        en_gk("h15_11", "Exercise 5.3", "He said to me, I baptize with water, but upon whom thou mayst see the Holy Spirit descending, this one it is who baptizes with the Holy Spirit.", ["εἶπέν", "μοι,", "ἐγὼ", "βαπτίζω", "ἐν", "ὕδατι,", "ἐφʼ", "ὃν", "δʼ", "ἂν", "ἴδῃς", "τὸ", "πνεῦμα", "τὸ", "ἅγιον", "καταβαῖνον,", "οὗτός", "ἐστιν", "ὁ", "βαπτίζων", "ἐν", "πνεύματι", "ἁγίῳ"], clauses=[[["εἶπέν", "μοι,"]], [["ἐγὼ"], ["βαπτίζω"], ["ἐν", "ὕδατι,"]], [["ἐφʼ", "ὃν", "δʼ", "ἂν"], ["ἴδῃς"], ["τὸ", "πνεῦμα", "τὸ", "ἅγιον"], ["καταβαῖνον,"]], [["οὗτός", "ἐστιν"], ["ὁ", "βαπτίζων", "ἐν", "πνεύματι", "ἁγίῳ"]]]),
        en_gk("h15_12", "Exercise 5.4", "He who is in the bosom of the Father, this one is the only-begotten Son of God.", ["ὁ", "ὢν", "εἰς", "τὸν", "κόλπον", "τοῦ", "πατρός,", "οὗτός", "ἐστιν", "ὁ", "μονογενὴς", "υἱὸς", "τοῦ", "θεοῦ"], clauses=[[["ὁ", "ὢν", "εἰς", "τὸν", "κόλπον", "τοῦ", "πατρός,"]], [["οὗτός", "ἐστιν"], ["ὁ", "μονογενὴς", "υἱὸς", "τοῦ", "θεοῦ"]]]),
        en_gk("h15_13", "Exercise 5.5", "I knew him not, but he said to me, Art thou the prophet?", ["οὐκ", "ᾔδειν", "αὐτόν,", "ἀλλʼ", "εἶπέν", "μοι,", "σὺ", "εἶ", "ὁ", "προφήτης;"], clauses=[[["οὐκ", "ᾔδειν"], ["αὐτόν,"]], [["ἀλλʼ"]], [["εἶπέν", "μοι,"]], [["σὺ"], ["εἶ"], ["ὁ", "προφήτης;"]]]),
        en_gk("h15_14", "Exercise 5.6", "No one has seen God at-any-time.", ["θεὸν", "οὐδεὶς", "ἑώρακεν", "πώποτε"], clauses=[[["θεὸν"], ["οὐδεὶς"], ["ἑώρακεν"], ["πώποτε"]]]),
        en_gk("h15_15", "Exercise 5.7", "He who comes after me, he who is in the world, he who bears the sins of men, he who sent me to baptize.", ["ὁ", "ὀπίσω", "μου", "ἐρχόμενος,", "ὁ", "ὢν", "ἐν", "τῷ", "κόσμῳ,", "ὁ", "αἴρων", "τὰς", "ἁμαρτίας", "τῶν", "ἀνθρώπων,", "ὁ", "πέμψας", "με", "βαπτίζειν"]),
        en_gk("h15_16", "Exercise 5.8", "I have seen, I have borne witness, I have been, I have beheld.", ["ἑώρακα,", "μεμαρτύρηκα,", "γέγονα,", "τεθέαμαι"]),
    ],
    "16": [
        gk_en("h16_1", "Exercise 4.1", "Ἐμαρτύρησεν ὁ Ἰωάννης λέγων ὅτι Τεθέαμαι τὸν υἱὸν τοῦ θεοῦ καταβαίνοντα ἐξ οὐρανοῦ.", "John bore witness saying, I have beheld the Son of God descending out of heaven.", ["John bore witness saying, I have beheld the Spirit descending as a dove.", "The disciples said, We have seen the Son of God walking.", "John said to his disciples, Behold the Lamb of God."]),
        gk_en("h16_2", "Exercise 4.2", "Οὗτος ὁ ἄνθρωπος εἰς τὸν κόσμον ἦλθεν, καὶ αὐτὸν ἑώρακα, καὶ περὶ αὐτοῦ μεμαρτύρηκα.", "This man came into the world, and I have seen him, and I have borne witness concerning him.", ["This man was in the world, and the world did not know him.", "I came into the world, and he saw me and bore witness.", "This prophet came into the world, and we followed him."]),
        gk_en("h16_3", "Exercise 4.3", "Ὁ προφήτης, ὃν ὑμεῖς οὐκ οἴδατε, τὴν ὁδὸν κυρίου λύει.", "The prophet, whom ye know not, unlooses the way of the Lord.", ["The prophet, whom we know, makes straight the way of the Lord.", "Ye do not know the prophet who walks in the way of the Lord.", "The disciple unlooses the thong of his sandal."]),
        gk_en("h16_4", "Exercise 4.4", "Τοῦ προφήτου λαλοῦντος ἤκουσα, καὶ αὐτῷ ἠκολούθησα.", "I heard the prophet speaking, and I followed him.", ["The two disciples heard him speaking and followed Jesus.", "The prophet heard me speaking and followed me.", "We heard the teacher speaking and sought him."]),
        en_gk("h16_5", "Exercise 5.1", "I abide, I abode; thou hearest, ye heard; he seeks, we seek; I bear witness, I bore witness, I have borne witness.", ["μένω,", "ἔμεινα·", "ἀκούεις,", "ἠκούσατε·", "ζητεῖ,", "ζητοῦμεν·", "μαρτυρῶ,", "ἐμαρτύρησα,", "μεμαρτύρηκα"]),
        en_gk("h16_6", "Exercise 5.2", "The man, whom he sent, knows the way.", ["ὁ", "ἄνθρωπος,", "ὃν", "ἀπέστειλεν,", "οἶδεν", "τὴν", "ὁδόν"], clauses=[[["ὁ", "ἄνθρωπος,"]], [["ὃν", "ἀπέστειλεν,"]], [["οἶδεν"], ["τὴν", "ὁδόν"]]]),
        en_gk("h16_7", "Exercise 5.3", "On account of this he came, that he might be manifested to the world.", ["διὰ", "τοῦτο", "ἦλθεν,", "ἵνα", "φανερωθῇ", "τῷ", "κόσμῳ"], clauses=[[["διὰ", "τοῦτο"], ["ἦλθεν,"]], [["ἵνα"]], [["φανερωθῇ"], ["τῷ", "κόσμῳ"]]]),
        en_gk("h16_8", "Exercise 5.4", "He said to him, I have seen this man baptizing at Bethany, beyond the Jordan.", ["εἶπεν", "αὐτῷ,", "ἑώρακα", "τοῦτον", "τὸν", "ἄνθρωπον", "βαπτίζοντα", "ἐν", "Βηθανίᾳ,", "πέραν", "τοῦ", "Ἰορδάνου"], clauses=[[["εἶπεν"], ["αὐτῷ,"]], [["ἑώρακα"], ["τοῦτον", "τὸν", "ἄνθρωπον"], ["βαπτίζοντα"], ["ἐν", "Βηθανίᾳ,"], ["πέραν", "τοῦ", "Ἰορδάνου"]]]),
        en_gk("h16_9", "Exercise 5.5", "Where does he abide? I do not know.", ["ποῦ", "μένει;", "οὐκ", "οἶδα"], clauses=[[["ποῦ"], ["μένει;"]], [["οὐκ", "οἶδα"]]]),
        en_gk("h16_10", "Exercise 5.6", "The disciples heard him speaking, and they said, We have beheld the glory of the only-begotten Son of the Father.", ["οἱ", "μαθηταὶ", "ἤκουσαν", "αὐτοῦ", "λαλοῦντος,", "καὶ", "εἶπον,", "τεθεάμεθα", "τὴν", "δόξαν", "τοῦ", "μονογενοῦς", "υἱοῦ", "τοῦ", "πατρός"], clauses=[[["οἱ", "μαθηταὶ"], ["ἤκουσαν"], ["αὐτοῦ", "λαλοῦντος,"]], [["καὶ"]], [["εἶπον,"]], [["τεθεάμεθα"], ["τὴν", "δόξαν", "τοῦ", "μονογενοῦς", "υἱοῦ", "τοῦ", "πατρός"]]]),
        en_gk("h16_11", "Exercise 5.7", "The Holy Spirit descends from heaven.", ["τὸ", "πνεῦμα", "τὸ", "ἅγιον", "καταβαίνει", "ἐξ", "οὐρανοῦ"], clauses=[[["τὸ", "πνεῦμα", "τὸ", "ἅγιον"], ["καταβαίνει"], ["ἐξ", "οὐρανοῦ"]]]),
        en_gk("h16_12", "Exercise 5.8", "This is the true witness, but all do not receive his word.", ["αὕτη", "ἐστὶν", "ἡ", "μαρτυρία", "ἡ", "ἀληθινή,", "ἀλλὰ", "πάντες", "οὐ", "λαμβάνουσιν", "τὸν", "λόγον", "αὐτοῦ"], clauses=[[["αὕτη", "ἐστὶν"], ["ἡ", "μαρτυρία", "ἡ", "ἀληθινή,"]], [["ἀλλὰ"]], [["πάντες"], ["οὐ", "λαμβάνουσιν"], ["τὸν", "λόγον", "αὐτοῦ"]]]),
    ],
    "17": [
        gk_en("h17_1", "Exercise 4.1", "Λέγει αὐτῷ· Ἔρχου καὶ ὄψῃ.", "He says to him, Come and thou shalt see.", ["He says to them, Come and ye shall see.", "They came and saw where he abides.", "He said to him, Follow me."]),
        gk_en("h17_2", "Exercise 4.2", "Οὗτος ὁ ἄνθρωπος παρʼ αὐτοῖς τὴν ἡμέραν ἐκείνην ἔμεινεν.", "This man abode with them that day.", ["They abode with him that day.", "This man came to them on the morrow.", "He abode in the desert that day."]),
        gk_en("h17_3", "Exercise 4.3", "Εὑρήκαμεν τὸν ἄνθρωπον τοῦτον.", "We have found this man.", ["We have found the Messiah.", "I have found this man.", "They found Simon Peter."]),
        gk_en("h17_4", "Exercise 4.4", "Ἠκούσαμεν αὐτῶν λαλούντων.", "We heard them speaking.", ["They heard him speaking.", "I heard the prophet speaking.", "We saw them walking."]),
        gk_en("h17_5", "Exercise 4.5", "Εἶδαν τὸν Ἰησοῦν ἐρχόμενον πρὸς αὐτούς.", "They saw Jesus coming toward them.", ["He saw Jesus walking.", "They followed Jesus and saw where he abides.", "We saw Jesus coming from Bethany."]),
        gk_en("h17_6", "Exercise 4.6", "Οὗτός ἐστιν ὁ ἀδελφὸς τοῦ ἀνδρός, ἀλλʼ ἐκεῖνος αὐτὸν οὐ γινώσκει.", "This is the brother of the man, but that one does not know him.", ["Andrew was the brother of Simon Peter.", "This man finds his own brother Simon.", "That one is his brother, and he knows him."]),
        en_gk("h17_7", "Exercise 5(b).1", "He who says, he who said, he who comes, he who sent, they who sent.", ["ὁ", "λέγων,", "ὁ", "εἰπών,", "ὁ", "ἐρχόμενος,", "ὁ", "πέμψας,", "οἱ", "πέμψαντες"]),
        en_gk("h17_8", "Exercise 5(b).2", "He said to him, What seekest thou?", ["εἶπεν", "αὐτῷ,", "τί", "ζητεῖς;"], clauses=[[["εἶπεν"], ["αὐτῷ,"]], [["τί"], ["ζητεῖς;"]]]),
        en_gk("h17_9", "Exercise 5(b).3", "He answered him, I seek Jesus, but I do not know where he abides. Dost thou know where he dwells?", ["ἀπεκρίθη", "αὐτῷ,", "ζητῶ", "τὸν", "Ἰησοῦν,", "ἀλλʼ", "οὐκ", "οἶδα", "ποῦ", "μένει.", "οἶδας", "σὺ", "ποῦ", "μένει;"], clauses=[[["ἀπεκρίθη"], ["αὐτῷ,"]], [["ζητῶ"], ["τὸν", "Ἰησοῦν,"]], [["ἀλλʼ"]], [["οὐκ", "οἶδα"]], [["ποῦ"], ["μένει."]], [["οἶδας"], ["σὺ"]], [["ποῦ"], ["μένει;"]]]),
        en_gk("h17_10", "Exercise 5(b).4", "This man first finds his own brothers and says to them, I have found the truth and the life.", ["εὑρίσκει", "οὗτος", "πρῶτον", "τοὺς", "ἀδελφοὺς", "τοὺς", "ἰδίους", "καὶ", "λέγει", "αὐτοῖς,", "εὕρηκα", "τὴν", "ἀλήθειαν", "καὶ", "τὴν", "ζωήν"], clauses=[[["εὑρίσκει"], ["οὗτος"], ["πρῶτον"], ["τοὺς", "ἀδελφοὺς", "τοὺς", "ἰδίους"]], [["καὶ"]], [["λέγει"], ["αὐτοῖς,"]], [["εὕρηκα"], ["τὴν", "ἀλήθειαν", "καὶ", "τὴν", "ζωήν"]]]),
        en_gk("h17_11", "Exercise 5(b).5", "I gave a true answer to those who sent me.", ["ἀπόκρισιν", "ἀληθινὴν", "ἔδωκα", "τοῖς", "πέμψασίν", "με"], clauses=[[["ἀπόκρισιν", "ἀληθινὴν"], ["ἔδωκα"], ["τοῖς", "πέμψασίν", "με"]]]),
    ],
    "18": [
        gk_en("h18_1", "Exercise 4.1", "Παρʼ αὐτοῖς τὴν ἡμέραν ταύτην μένω.", "I abide with them this day.", ["He abode with them that day.", "We abide with him today.", "They went forth from them that day."]),
        gk_en("h18_2", "Exercise 4.2", "Ὁ προφήτης ὁ ἀληθινὸς περὶ τῆς χάριτος ἐμαρτύρησεν.", "The true prophet bore witness concerning the grace.", ["The prophet bore witness concerning the true light.", "Moses wrote concerning grace and truth.", "The true witness was concerning the law."]),
        gk_en("h18_3", "Exercise 4.3", "Τὴν ἀλήθειαν ἐν τῷ νόμῳ τοῦ θεοῦ εὑρίσκομεν.", "We find the truth in the law of God.", ["We have found him of whom Moses wrote in the law.", "They know the truth of the law of God.", "I find grace and truth in the law."]),
        gk_en("h18_4", "Exercise 4.4", "Τὸν ἀδελφὸν τὸν ἴδιον οὐ γινώσκει.", "He does not know his own brother.", ["He first finds his own brother.", "His own brother did not receive him.", "He brought his own brother to Jesus."]),
        gk_en("h18_5", "Exercise 4.5", "Τὸν λόγον τῶν προφητῶν ἑρμηνεύει, ἀλλʼ εἰς τὸ ὄνομα τοῦ υἱοῦ τοῦ θεοῦ οὐ πιστεύει.", "He interprets the word of the prophets, but he does not believe on the name of the Son of God.", ["The prophets wrote his word, and they believed on the Son of God.", "He hears the word of the prophets and believes in God.", "He does not interpret the law, but believes on the name of Jesus."]),
        en_gk("h18_6", "Exercise 5(b).1", "When he saw Jesus, he cried, saying, Behold the lamb of God, which taketh away the sins of the world.", ["ἰδὼν", "τὸν", "Ἰησοῦν", "ἔκραξεν", "λέγων,", "ἴδε", "ὁ", "ἀμνὸς", "τοῦ", "θεοῦ", "ὁ", "αἴρων", "τὰς", "ἁμαρτίας", "τοῦ", "κόσμου"], clauses=[[["ἰδὼν", "τὸν", "Ἰησοῦν"], ["ἔκραξεν"], ["λέγων,"]], [["ἴδε"], ["ὁ", "ἀμνὸς", "τοῦ", "θεοῦ"], ["ὁ", "αἴρων", "τὰς", "ἁμαρτίας", "τοῦ", "κόσμου"]]]),
        en_gk("h18_7", "Exercise 5(b).2", "His disciples heard him and they followed him.", ["οἱ", "μαθηταὶ", "αὐτοῦ", "ἤκουσαν", "αὐτοῦ", "καὶ", "ἠκολούθησαν", "αὐτῷ"], clauses=[[["οἱ", "μαθηταὶ", "αὐτοῦ"], ["ἤκουσαν"], ["αὐτοῦ"]], [["καὶ"]], [["ἠκολούθησαν"], ["αὐτῷ"]]]),
        en_gk("h18_8", "Exercise 5(b).3", "Thou art my teacher, but I follow this man.", ["σὺ", "εἶ", "ὁ", "διδάσκαλός", "μου,", "ἀλλʼ", "ἐγὼ", "ἀκολουθῶ", "τούτῳ", "τῷ", "ἀνθρώπῳ"], clauses=[[["σὺ"], ["εἶ"], ["ὁ", "διδάσκαλός", "μου,"]], [["ἀλλʼ"]], [["ἐγὼ"], ["ἀκολουθῶ"], ["τούτῳ", "τῷ", "ἀνθρώπῳ"]]]),
        en_gk("h18_9", "Exercise 5(b).4", "I heard them speaking.", ["ἤκουσα", "αὐτῶν", "λαλούντων"], clauses=[[["ἤκουσα"], ["αὐτῶν", "λαλούντων"]]]),
        en_gk("h18_10", "Exercise 5(b).5", "The brother of that man came, and he said, I have found the true prophet.", ["ὁ", "ἀδελφὸς", "ἐκείνου", "τοῦ", "ἀνθρώπου", "ἦλθεν,", "καὶ", "εἶπεν,", "εὕρηκα", "τὸν", "προφήτην", "τὸν", "ἀληθινόν"], clauses=[[["ὁ", "ἀδελφὸς", "ἐκείνου", "τοῦ", "ἀνθρώπου"], ["ἦλθεν,"]], [["καὶ"]], [["εἶπεν,"]], [["εὕρηκα"], ["τὸν", "προφήτην", "τὸν", "ἀληθινόν"]]]),
        en_gk("h18_11", "Exercise 5(b).6", "He finds the man, but he does not know him.", ["εὑρίσκει", "τὸν", "ἄνθρωπον,", "ἀλλʼ", "αὐτὸν", "οὐ", "γινώσκει"], clauses=[[["εὑρίσκει"], ["τὸν", "ἄνθρωπον,"]], [["ἀλλʼ"]], [["αὐτὸν"], ["οὐ", "γινώσκει"]]]),
        en_gk("h18_12", "Exercise 5(b).7", "The prophets were born of God, and wrote the law.", ["οἱ", "προφῆται", "ἐκ", "θεοῦ", "ἐγεννήθησαν,", "καὶ", "τὸν", "νόμον", "ἔγραψαν"], clauses=[[["οἱ", "προφῆται"], ["ἐκ", "θεοῦ"], ["ἐγεννήθησαν,"]], [["καὶ"]], [["τὸν", "νόμον"], ["ἔγραψαν"]]]),
        en_gk("h18_13", "Exercise 5(b).8", "Looking at the man walking, he says, This is my brother.", ["ἐμβλέψας", "τῷ", "ἀνθρώπῳ", "περιπατοῦντι", "λέγει,", "οὗτός", "ἐστιν", "ὁ", "ἀδελφός", "μου"], clauses=[[["ἐμβλέψας", "τῷ", "ἀνθρώπῳ", "περιπατοῦντι"], ["λέγει,"]], [["οὗτός", "ἐστιν"], ["ὁ", "ἀδελφός", "μου"]]]),
    ],
    "19": [
        gk_en("h19_1", "Exercise 4.1", "Τὸν ἄγγελον καταβαίνοντα εἶδεν, καὶ ὁ ἄγγελος τῷ ἀνθρώπῳ καὶ τῷ ἀδελφῷ αὐτοῦ ἦλθεν.", "He saw the angel descending, and the angel came to the man and to his brother.", ["They saw the angels ascending and descending upon the Son of Man.", "The angel saw the man and his brother coming.", "I saw the angel descending out of heaven."]),
        gk_en("h19_2", "Exercise 4.2", "Τοὺς ἄνδρας ἐρχομένους πρὸς αὐτοὺς εἶδαν, καὶ λέγουσιν περὶ αὐτῶν· Ἴδετε οἱ προφῆται τοῦ θεοῦ.", "They saw the men coming toward them, and they say concerning them, Behold the prophets of God.", ["He saw Nathanael coming to him, and says, Behold an Israelite indeed.", "The men saw the prophets coming and followed them.", "They said concerning the angels, Behold the messengers of God."]),
        gk_en("h19_3", "Exercise 4.3", "Τὸν υἱὸν τοῦτον τοῦ ἀνθρώπου εὑρήκαμεν.", "We have found this Son of Man.", ["We have found the Son of God.", "Thou art the Son of God, the King of Israel.", "They saw the Son of Man ascending."]),
        gk_en("h19_4", "Exercise 4.4", "Σὺ τίς εἶ; ὄνομα αὐτῷ Πέτρος.", "Who art thou? His name is Peter.", ["Thou shalt be called Cephas, which is Peter.", "Who is he? His name was John.", "Thou art Simon; thy name shall be Peter."]),
        gk_en("h19_5", "Exercise 4.5", "Οἱ προφῆται ἐν τῷ νόμῳ τοῦ θεοῦ τοὺς λόγους τῆς ζωῆς ἔγραψαν.", "The prophets wrote the words of life in the law of God.", ["Moses wrote concerning him in the law and the prophets.", "The prophets spoke the words of truth to Israel.", "We found the words of life in the law."]),
        gk_en("h19_6", "Exercise 4.6", "Τὸν οὐρανὸν ἀνεῳγότα ὄψῃ.", "Thou shalt see heaven opened.", ["Ye shall see heaven opened and the angels of God.", "Thou shalt see greater things than these.", "I have seen heaven opened."]),
        en_gk("h19_7", "Exercise 5(b).1", "I saw him under the fig-tree.", ["εἶδον", "αὐτὸν", "ὑποκάτω", "τῆς", "συκῆς"], clauses=[[["εἶδον"], ["αὐτὸν"], ["ὑποκάτω", "τῆς", "συκῆς"]]]),
        en_gk("h19_8", "Exercise 5(b).2", "I saw the angel of God descending upon this man.", ["εἶδον", "τὸν", "ἄγγελον", "τοῦ", "θεοῦ", "καταβαίνοντα", "ἐπὶ", "τοῦτον", "τὸν", "ἄνθρωπον"], clauses=[[["εἶδον"], ["τὸν", "ἄγγελον", "τοῦ", "θεοῦ"], ["καταβαίνοντα", "ἐπὶ", "τοῦτον", "τὸν", "ἄνθρωπον"]]]),
        en_gk("h19_9", "Exercise 5(b).3", "They saw him and said unto him, This man is a true prophet, because he knows the truth of God and bears witness concerning the true light.", ["εἶδαν", "αὐτὸν", "καὶ", "εἶπον", "αὐτῷ,", "οὗτος", "ὁ", "ἄνθρωπός", "ἐστιν", "προφήτης", "ἀληθινός,", "ὅτι", "οἶδεν", "τὴν", "ἀλήθειαν", "τοῦ", "θεοῦ", "καὶ", "μαρτυρεῖ", "περὶ", "τοῦ", "φωτὸς", "τοῦ", "ἀληθινοῦ"], clauses=[[["εἶδαν"], ["αὐτὸν"]], [["καὶ"]], [["εἶπον"], ["αὐτῷ,"]], [["οὗτος", "ὁ", "ἄνθρωπός"], ["ἐστιν"], ["προφήτης", "ἀληθινός,"]], [["ὅτι"]], [["οἶδεν"], ["τὴν", "ἀλήθειαν", "τοῦ", "θεοῦ"]], [["καὶ"]], [["μαρτυρεῖ"], ["περὶ", "τοῦ", "φωτὸς", "τοῦ", "ἀληθινοῦ"]]]),
        en_gk("h19_10", "Exercise 5(b).4", "The angels came into the world, and they gave testimony to men.", ["οἱ", "ἄγγελοι", "εἰς", "τὸν", "κόσμον", "ἦλθον,", "καὶ", "μαρτυρίαν", "τοῖς", "ἀνθρώποις", "ἔδωκαν"], clauses=[[["οἱ", "ἄγγελοι"], ["εἰς", "τὸν", "κόσμον"], ["ἦλθον,"]], [["καὶ"]], [["μαρτυρίαν"], ["τοῖς", "ἀνθρώποις"], ["ἔδωκαν"]]]),
        en_gk("h19_11", "Exercise 5(b).5", "He heard him speaking, and answered him.", ["ἤκουσεν", "αὐτοῦ", "λαλοῦντος,", "καὶ", "ἀπεκρίθη", "αὐτῷ"], clauses=[[["ἤκουσεν"], ["αὐτοῦ", "λαλοῦντος,"]], [["καὶ"]], [["ἀπεκρίθη"], ["αὐτῷ"]]]),
        en_gk("h19_12", "Exercise 5(b).6", "He remains in the desert that day, and his two disciples came unto him.", ["μένει", "ἐν", "τῇ", "ἐρήμῳ", "τὴν", "ἡμέραν", "ἐκείνην,", "καὶ", "οἱ", "δύο", "μαθηταὶ", "αὐτοῦ", "ἦλθον", "πρὸς", "αὐτόν"], clauses=[[["μένει"], ["ἐν", "τῇ", "ἐρήμῳ"], ["τὴν", "ἡμέραν", "ἐκείνην,"]], [["καὶ"]], [["οἱ", "δύο", "μαθηταὶ", "αὐτοῦ"], ["ἦλθον"], ["πρὸς", "αὐτόν"]]]),
        en_gk("h19_13", "Exercise 5(b).7", "The prophet wrote the words of Moses in the law of God.", ["ὁ", "προφήτης", "ἔγραψεν", "τοὺς", "λόγους", "Μωϋσέως", "ἐν", "τῷ", "νόμῳ", "τοῦ", "θεοῦ"], clauses=[[["ὁ", "προφήτης"], ["ἔγραψεν"], ["τοὺς", "λόγους", "Μωϋσέως"], ["ἐν", "τῷ", "νόμῳ", "τοῦ", "θεοῦ"]]]),
    ],
    "20": [
        gk_en("h20_1", "Review 4.1", "Ταῦτα γράφομεν ἡμεῖς περὶ τοῦ λόγου τῆς ζωῆς.", "These things we write concerning the Word of life.", ["We bear witness concerning the Word of life.", "The prophets wrote these things concerning the light.", "These things were written about the Son of God."]),
        gk_en("h20_2", "Review 4.2", "Ἡ ζωὴ ἡ ἀληθινὴ ἦν πρὸς τὸν πατέρα καὶ ἐφανερώθη ἡμῖν.", "The true life was with the Father and was manifested to us.", ["The Word was with God and became flesh among us.", "The true light came into the world and shone upon us.", "The life was the light of men, and was given to us."]),
        gk_en("h20_3", "Review 4.3", "Ὁ λόγος ἐφανερώθη, καὶ ἑωράκαμεν αὐτόν, καὶ μαρτυροῦμεν περὶ τοῦ υἱοῦ τοῦ θεοῦ.", "The Word was manifested, and we have seen him, and we bear witness concerning the Son of God.", ["The Word became flesh, and we beheld his glory.", "We have found the Messiah, and we bear witness to Israel.", "John bore witness that he had seen the Son of God."]),
        gk_en("h20_4", "Review 4.4", "Ὃ ἦν ἀπʼ ἀρχῆς ἐθεασάμεθα.", "That which was from the beginning we beheld.", ["In the beginning was the Word, and we saw him.", "That which has been made was life in him.", "We heard that which was from the beginning."]),
        gk_en("h20_5", "Review 4.5", "Ἐν τῷ φωτί ἐστιν, ὅτι ἐν τῷ φωτὶ περιπατεῖ.", "He is in the light, because he walks in the light.", ["The light shines in the darkness, and he walks in it.", "He came into the light, because he knows the truth.", "He abides in the truth, because he follows the light."]),
        en_gk("h20_6", "Review 5.1", "John confessed and denied not.", ["Ἰωάννης", "ὡμολόγησεν", "καὶ", "οὐκ", "ἠρνήσατο"], clauses=[[["Ἰωάννης"], ["ὡμολόγησεν"]], [["καὶ"]], [["οὐκ", "ἠρνήσατο"]]]),
        en_gk("h20_7", "Review 5.2", "I am the way, the truth, and the life.", ["ἐγώ", "εἰμι", "ἡ", "ὁδὸς", "καὶ", "ἡ", "ἀλήθεια", "καὶ", "ἡ", "ζωή"], clauses=[[["ἐγώ", "εἰμι"], ["ἡ", "ὁδὸς", "καὶ", "ἡ", "ἀλήθεια", "καὶ", "ἡ", "ζωή"]]]),
        en_gk("h20_8", "Review 5.3", "The laws were given through the prophets.", ["οἱ", "νόμοι", "διὰ", "τῶν", "προφητῶν", "ἐδόθησαν"], clauses=[[["οἱ", "νόμοι"], ["διὰ", "τῶν", "προφητῶν"], ["ἐδόθησαν"]]]),
        en_gk("h20_9", "Review 5.4", "This is the lamb of God which beareth the sin of the world.", ["οὗτός", "ἐστιν", "ὁ", "ἀμνὸς", "τοῦ", "θεοῦ", "ὁ", "αἴρων", "τὴν", "ἁμαρτίαν", "τοῦ", "κόσμου"], clauses=[[["οὗτός", "ἐστιν"], ["ὁ", "ἀμνὸς", "τοῦ", "θεοῦ"], ["ὁ", "αἴρων", "τὴν", "ἁμαρτίαν", "τοῦ", "κόσμου"]]]),
        en_gk("h20_10", "Review 5.5", "The Holy Spirit descends from heaven.", ["τὸ", "πνεῦμα", "τὸ", "ἅγιον", "καταβαίνει", "ἐξ", "οὐρανοῦ"], clauses=[[["τὸ", "πνεῦμα", "τὸ", "ἅγιον"], ["καταβαίνει"], ["ἐξ", "οὐρανοῦ"]]]),
        en_gk("h20_11", "Review 5.6", "I gave a true answer to those who sent me.", ["ἀπόκρισιν", "ἀληθινὴν", "ἔδωκα", "τοῖς", "πέμψασίν", "με"], clauses=[[["ἀπόκρισιν", "ἀληθινὴν"], ["ἔδωκα"], ["τοῖς", "πέμψασίν", "με"]]]),
        en_gk("h20_12", "Review 5.7", "I saw him under the fig-tree.", ["εἶδον", "αὐτὸν", "ὑποκάτω", "τῆς", "συκῆς"], clauses=[[["εἶδον"], ["αὐτὸν"], ["ὑποκάτω", "τῆς", "συκῆς"]]]),
    ],
}


def main():
    with open(UNIT_JSON, encoding="utf-8") as f:
        data = json.load(f)

    total_charts = 0
    total_words = 0
    total_rules = 0
    total_practice = 0
    total_clauses = 0

    for i in range(11, 21):
        lid = str(i)
        L = data["lessons"][lid]

        # 1. Charts
        L["chartExtra"] = CHARTS[lid]
        total_charts += len(CHARTS[lid])

        # 2. Vocabulary
        L["words"] = VOCAB[lid]["words"]
        if VOCAB[lid]["phrases"]:
            L["phrases"] = VOCAB[lid]["phrases"]
        else:
            L.pop("phrases", None)
        total_words += len(L["words"])

        # 3. Observations
        L["rules"] = RULES[lid]
        total_rules += len(L["rules"])

        # 4 & 5. Practice + Choices + Writes
        items = PRACTICE[lid]
        L["practice"] = items
        total_practice += len(items)
        total_clauses += sum(1 for x in items if x.get("clauses"))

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

        print(
            f"Lesson {i:2d}: {len(L['chartExtra'])} charts, "
            f"{len(L['words']):2d} words, {len(L['rules'])} rules, "
            f"{len(L['practice']):2d} exercises "
            f"({sum(1 for x in items if x.get('clauses'))} flexible word-order)"
        )

    with open(UNIT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with open(DATA_JS, "w", encoding="utf-8") as f:
        f.write("window.GALLICANTUS_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(
        f"\nTOTAL (Lessons 11–20): {total_charts} charts, {total_words} vocab words, "
        f"{total_rules} observations, {total_practice} Harper exercises, "
        f"{total_clauses} flexible word-order tile exercises."
    )


if __name__ == "__main__":
    main()
