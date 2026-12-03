#!/usr/bin/env python3
"""
Align Lessons 1–20 `chartExtra` in workbook/data/unit1.json and workbook/js/data.js
EXACTLY to the printed tables/paradigms in Harper & Weidner (1889), An Introductory
New Testament Greek Method (Vocabulary B paradigms with full English meanings, and
Forms for Special Study tables). Lessons with no printed table in Harper get [].
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UNIT_JSON = os.path.join(ROOT, "workbook", "data", "unit1.json")
DATA_JS = os.path.join(ROOT, "workbook", "js", "data.js")

EXACT_HARPER_CHARTS = {
    # Lesson 1: No printed chart in Harper
    "1": [],

    # Lesson 2: Harper 6. VOCABULARY B (exact Greek + English meanings)
    "2": [
        {
            "value": "ginomai",
            "label": "γίνομαι (Vocabulary B)",
            "columns": ["Tense", "1st Person Sing.", "3rd Person Sing."],
            "rows": [
                ["Present Mid. & Pass.", "γίν-ομαι — I am, become, am made", "γίν-εται — he is, becomes, is made"],
                ["2 Aorist Mid.", "ἐγεν-όμην — I became, was made", "ἐγέν-ετο — he became, was made"],
                ["2 Perfect Act.", "γέγον-α — I have become, been made", "γέγον-ε(ν) — he (it) has become, been made"],
            ],
        }
    ],

    # Lesson 3: Harper 6. VOCABULARY B (exact Greek + English meanings for every person)
    "3": [
        {
            "value": "pisteuo_pres",
            "label": "Pres. Ind. Active (πιστεύω)",
            "columns": ["Person", "Singular", "Plural"],
            "rows": [
                ["1", "πιστεύ-ω — I believe", "πιστεύ-ομεν — we believe"],
                ["2", "πιστεύ-εις — thou believest", "πιστεύ-ετε — you believe"],
                ["3", "πιστεύ-ει — he believes", "πιστεύ-ουσι(ν) — they believe"],
            ],
        },
        {
            "value": "aor2_elabon_egenomen",
            "label": "Second Aorist (ἔλαβον / ἐγενόμην)",
            "columns": ["Person", "Ind. Active (ἔλαβον)", "Ind. Middle (ἐγενόμην)"],
            "rows": [
                ["1 sg.", "ἔλαβ-ον — I took", "ἐγεν-όμην — I was, became"],
                ["2 sg.", "ἔλαβ-ες — thou tookest", "ἐγέν-ου — thou wast"],
                ["3 sg.", "ἔλαβ-ε(ν) — he took", "ἐγέν-ετο — he was"],
                ["1 pl.", "ἐλάβ-ομεν — we took", "ἐγεν-όμεθα — we were"],
                ["2 pl.", "ἐλάβ-ετε — you took", "ἐγέν-εσθε — you were"],
                ["3 pl.", "ἔλαβ-ον — they took", "ἐγέν-οντο — they were"],
            ],
        },
    ],

    # Lesson 4: Harper VOCABULARY B — 1 Aor. Subj. (exact Greek + English meanings)
    "4": [
        {
            "value": "pisteuso_subj",
            "label": "1 Aor. Subj. (πιστεύσω)",
            "columns": ["Person", "Singular", "Plural"],
            "rows": [
                ["1", "πιστεύσ-ω — I might believe", "πιστεύσ-ωμεν — we might believe"],
                ["2", "πιστεύσ-ῃς — thou mightst believe", "πιστεύσ-ητε — ye might believe"],
                ["3", "πιστεύσ-ῃ — he might believe", "πιστεύσ-ωσι(ν) — they might believe"],
            ],
        }
    ],

    # Lesson 5: Harper VOCABULARY B — Attributive & Predicate position (exact)
    "5": [
        {
            "value": "attr_pred",
            "label": "Attributive & Predicate Position",
            "columns": ["Greek", "Meaning & Position"],
            "rows": [
                ["τὸ φῶς τὸ ἀληθινόν", "the true light (attributive position)"],
                ["τὸ ἀληθινὸν φῶς", "the true light (attributive position)"],
                ["ἀληθινὸν τὸ φῶς", "the light is true (predicate position)"],
                ["τὸ φῶς ἀληθινόν", "the light is true (predicate position)"],
            ],
        }
    ],

    # Lessons 6–10: No printed charts in Harper
    "6": [],
    "7": [],
    "8": [],
    "9": [],
    "10": [],

    # Lesson 11: Harper 6. VOCABULARY B (exact 1 Aor. Ind. Act., Mid., Pass. with EVERY English meaning)
    "11": [
        {
            "value": "aor1_act",
            "label": "1 Aor. Ind. Act. (ἐρωτάω)",
            "columns": ["Person", "Greek", "Meaning"],
            "rows": [
                ["1 sg.", "ἠρώτη-σα", "I asked"],
                ["2 sg.", "ἠρώτη-σας", "thou didst ask"],
                ["3 sg.", "ἠρώτη-σε(ν)", "he asked"],
                ["1 pl.", "ἠρωτή-σαμεν", "we asked"],
                ["2 pl.", "ἠρωτή-σατε", "ye asked"],
                ["3 pl.", "ἠρώτη-σαν", "they asked"],
            ],
        },
        {
            "value": "aor1_mid",
            "label": "1 Aor. Ind. Mid. (ἀρνέομαι)",
            "columns": ["Person", "Greek", "Meaning"],
            "rows": [
                ["1 sg.", "ἠρνη-σάμην", "I denied"],
                ["2 sg.", "ἠρνή-σω", "thou deniedst"],
                ["3 sg.", "ἠρνή-σατο", "he denied"],
                ["1 pl.", "ἠρνη-σάμεθα", "we denied"],
                ["2 pl.", "ἠρνή-σασθε", "ye denied"],
                ["3 pl.", "ἠρνή-σαντο", "they denied"],
            ],
        },
        {
            "value": "aor1_pass",
            "label": "1 Aor. Ind. Pass. (ἀποκρίνομαι)",
            "columns": ["Person", "Greek", "Meaning"],
            "rows": [
                ["1 sg.", "ἀπεκρί-θην", "I answered"],
                ["2 sg.", "ἀπεκρί-θης", "thou didst answer"],
                ["3 sg.", "ἀπεκρί-θη", "he answered"],
                ["1 pl.", "ἀπεκρί-θημεν", "we answered"],
                ["2 pl.", "ἀπεκρί-θητε", "ye answered"],
                ["3 pl.", "ἀπεκρί-θησαν", "they answered"],
            ],
        },
    ],

    # Lesson 12: No printed chart in Harper
    "12": [],

    # Lesson 13: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "13": [
        {
            "value": "forms_13",
            "label": "Forms for Special Study",
            "columns": ["Initial ὑ-", "Neuter -ματ- Stems", "Masc. / Fem. 3rd Decl. Stems"],
            "rows": [
                ["ὕδατι (in water)", "αἵματ-ος → αἷμα (blood)", "σαρκ-ός → σάρκς → σάρξ (flesh)"],
                ["υἱός (son)", "θελήματ-ος → θέλημα (will)", "χάριτ-ος → χάριτς → χάρις (grace)"],
                ["ὑμεῖς (ye)", "ὀνόματ-ος → ὄνομα (name)", "ἱμάντ-ος → ἱμάντς → ἱμάς (thong)"],
                ["ὑμῶν (of you)", "πληρώματ-ος → πλήρωμα (fullness)", "πατρ-ός → πατ(έ)ρος → πατήρ (father)"],
                ["ὑποδήματος (of sandal)", "ὑποδήματ-ος → ὑπόδημα (sandal)", "ἀν(δ)ρ-ός → ἀν(έ)ρος → ἀνήρ (man)"],
            ],
        }
    ],

    # Lesson 14: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "14": [
        {
            "value": "forms_14",
            "label": "Forms for Special Study",
            "columns": ["Elision & Crasis", "ἐκ/ἐξ & οὐ/οὐκ", "Proclitics", "Enclitics"],
            "rows": [
                ["ἀλλʼ (but)", "ἐκ θεοῦ (from God)", "ὁ, ἡ, οἱ, αἱ (the)", "ἔμπροσθέν μου (before me)"],
                ["ἀλλʼ ἵνα (but that)", "ἐξ αἱμάτων (of bloods)", "εἰς, ἐν, ἐκ (into, in, out of)", "ὀπίσω μου (after me)"],
                ["διʼ αὐτοῦ (through him)", "οὐ παρέλαβον (received not)", "εἰ, ὡς (if, as)", "πρῶτός μου (before me)"],
                ["κἀγώ = καὶ ἐγώ (and I)", "οὐκ εἰμί (I am not)", "οὐ (not)", "οὗτός ἐστιν (this is)"],
                ["", "οὐκ οἴδατε (ye know not)", "οὐκ εἰμὶ ἐγώ (I am not)", ""],
            ],
        }
    ],

    # Lesson 15: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "15": [
        {
            "value": "forms_15",
            "label": "Forms for Special Study",
            "columns": ["Present", "1st Aorist", "Meaning"],
            "rows": [
                ["ἐρωτάω, -ῶ", "ἠρώτησαν", "I ask / they asked"],
                ["μαρτυρέω, -ῶ", "ἐμαρτύρησε(ν)", "I witness / he bore witness"],
                ["ὁμολογέω, -ῶ", "ὡμολόγησε(ν)", "I confess / he confessed"],
                ["σκηνόω, -ῶ", "ἐσκήνωσε(ν)", "I dwell / he dwelt"],
                ["ἀποστέλλω", "ἀπέστειλαν", "I send forth / they sent forth"],
                ["μένω", "ἔμεινεν", "I abide / he abode"],
            ],
        }
    ],

    # Lesson 16: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "16": [
        {
            "value": "forms_16",
            "label": "Forms for Special Study",
            "columns": ["Participle (Nom.)", "Contracted / Euphonic Form", "Uncontracted Form"],
            "rows": [
                ["ὤν (being)", "βοῶντος (of one crying)", "for βοάοντος"],
                ["λέγων (saying)", "λαλοῦντος (speaking)", "for λαλέοντος"],
                ["βαπτίζων (baptizing)", "περιπατοῦντι (walking)", "for περιπατέοντι"],
                ["καταβαῖνον (descending)", "πιστεύουσι(ν) (to those believing)", "for πιστεύοντσι(ν)"],
                ["πέμψας (having sent)", "ἀκολουθοῦντας (following)", "for ἀκολουθέοντας"],
                ["ἐμβλέψας (having looked)", "πέμψασι(ν) (to those who sent)", "for πέμψαντσι(ν)"],
            ],
        }
    ],

    # Lesson 17: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "17": [
        {
            "value": "forms_17",
            "label": "Forms for Special Study",
            "columns": ["2nd Aorist (-ον / -αν)", "Meaning", "Present → Perfect", "Meaning"],
            "rows": [
                ["εἶπον → εἶπαν", "they said", "μαρτυρέω → μεμαρτύρηκα", "I witness → I have witnessed"],
                ["εἶδον → εἶδαν", "they saw", "θεάομαι → τεθέαμαι", "I behold → I have beheld"],
                ["ἦλθον → ἦλθαν", "they came", "εὑρίσκω → εὑρήκαμεν", "I find → we have found"],
            ],
        }
    ],

    # Lesson 18: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "18": [
        {
            "value": "forms_18",
            "label": "Forms for Special Study",
            "columns": ["πατήρ (father)", "ἀνήρ (man)", "πόλις (city)", "ὕδωρ (water)"],
            "rows": [
                ["(πατέρ-ος)", "ἀνέρ-ος", "πόλ(ε)ι-ος", "ὕδατ-ος (of water)"],
                ["πατρ-ός (of father)", "ἀνρός", "πόλε-ος", "ὕδατ-ι (in water)"],
                ["", "ἀνδρ-ός (of man)", "πόλε-ως (of city)", ""],
            ],
        }
    ],

    # Lesson 19: Harper 3. FORMS FOR SPECIAL STUDY (exact)
    "19": [
        {
            "value": "forms_19",
            "label": "Forms for Special Study",
            "columns": ["ἀνοίγω (open)", "ὁράω (see)", "(εἴδω) (know)", "(εἴδω) (see)", "ἔρχου (come!)"],
            "rows": [
                ["ἀνέῳγα (have opened)", "ἑώρακα (have seen)", "οἶδα (I know)", "εἶδον (I saw)", "ἦλθον (I came)"],
                ["", "ὄψεσθε (ye shall see)", "ᾔδειν (I knew)", "ἴδῃς (thou mayst see)", "ἐξ-ελθεῖν (to go forth)"],
            ],
        }
    ],

    # Lesson 20: No printed chart in Harper (Review lesson)
    "20": [],
}


def main():
    with open(UNIT_JSON, encoding="utf-8") as f:
        data = json.load(f)

    for i in range(1, 21):
        lid = str(i)
        data["lessons"][lid]["chartExtra"] = EXACT_HARPER_CHARTS[lid]
        c = EXACT_HARPER_CHARTS[lid]
        print(f"Lesson {i:2d}: {len(c)} Harper table(s) -> {[x['label'] for x in c]}")

    with open(UNIT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with open(DATA_JS, "w", encoding="utf-8") as f:
        f.write("window.GALLICANTUS_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")


if __name__ == "__main__":
    main()
