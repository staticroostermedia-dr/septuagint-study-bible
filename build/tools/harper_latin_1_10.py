#!/usr/bin/env python3
"""
Generate Batch 1 (Latin Lessons 1-10) of pure Harper-style applied Latin exercises
for workbook/data/latin_unit1.json.

Outputs: build/tools/harper_latin_batches/batch_1.json
"""
import json
import os
import random
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "build", "tools", "harper_latin_batches")
OUT_PATH = os.path.join(OUT_DIR, "batch_1.json")

FORBIDDEN_PROMPT_RE = re.compile(
    r"\b(what case|what tense|what mood|what voice|what declension|what conjugation|"
    r"what grammatical|what form is|what type of|classify|identify|grammatical|"
    r"what construction|which construction|what is a |feminine nom\.|masculine acc\.|"
    r"ablative singular|dative plural|perfect passive|pluperfect subjunctive|"
    r"imperfect subjunctive|present subjunctive|future perfect|genitive gerund|"
    r"passive periphrastic|jussive subjunctive|deponent imperative)\b",
    re.IGNORECASE,
)


def choose(eid, ref, latin, prompt, options, answer, yes, no, rng=None):
    assert len(options) == 4 and len(set(options)) == 4, f"{eid}: need 4 unique options"
    assert answer in options, f"{eid}: answer {answer!r} not in {options!r}"
    opts = list(options)
    if rng is not None:
        rng.shuffle(opts)
    return {
        "id": eid,
        "kind": "choose",
        "ref": ref,
        "greek": latin,
        "prompt": prompt,
        "options": opts,
        "answer": answer,
        "yes": yes,
        "no": no,
    }


def tiles(eid, ref, english, prompt, target_sentence, yes, no, rng):
    target = target_sentence.split()
    shuffled = list(target)
    if len(shuffled) > 1:
        for _ in range(20):
            rng.shuffle(shuffled)
            if shuffled != target:
                break
        if shuffled == target:
            shuffled = shuffled[1:] + shuffled[:1]
    return {
        "id": eid,
        "kind": "tiles",
        "ref": ref,
        "english": english,
        "prompt": prompt,
        "tiles": shuffled,
        "target": target,
        "yes": yes,
        "no": no,
    }


def build_batch():
    rng = random.Random(20260110)

    batch = {}

    # ------------------------------------------------------------------
    # LESSON 1: erat "was" (John 1:1-2)
    # ------------------------------------------------------------------
    batch["1"] = [
        choose(
            "hl1_1",
            "John 1:1",
            "In ___ erat Verbum.",
            'Complete the Latin for "In the beginning was the Word":',
            ["principium", "principio", "principii", "principia"],
            "principio",
            "Right! The preposition in ('in, on') governs the ablative case: 2nd-declension neuter principium becomes principio (-o).",
            "After in ('in, on'), a 2nd-declension neuter noun takes the ablative singular ending -o (principio), not nominative/accusative -um, genitive -ii, or plural -a.",
        ),
        choose(
            "hl1_2",
            "John 1:1",
            "Et Verbum erat apud ___.",
            'Complete the Latin for "And the Word was with God":',
            ["Deus", "Deo", "Deum", "Dei"],
            "Deum",
            "Correct! apud ('with, beside') always governs the accusative case: masculine 2nd-declension Deus becomes Deum (-um).",
            "apud requires the accusative singular (-um: Deum). Deus is nominative, Deo is ablative/dative, and Dei is genitive.",
        ),
        choose(
            "hl1_3",
            "John 1:1",
            "Et ___ erat Verbum.",
            'Complete the Latin for "And the Word was God":',
            ["Deum", "Deo", "Deus", "Dei"],
            "Deus",
            "Spot on! The linking verb erat ('was') equates two nominatives — never a nominative and an accusative — so masculine Deus stays in the nominative (-us).",
            "Linking verbs like erat ('was') take the nominative on both sides (Deus erat Verbum), not the accusative Deum.",
        ),
        choose(
            "hl1_4",
            "John 1:2",
            "___ erat in principio apud Deum.",
            'Complete the Latin for "This one (the Word) was in the beginning with God":',
            ["Hic", "Haec", "Hoc", "His"],
            "Hoc",
            "Yes! Verbum is 2nd-declension neuter singular, so the demonstrative 'this' takes its neuter nominative singular form Hoc.",
            "Because Verbum is neuter singular, it is picked up by the neuter singular demonstrative Hoc (not masculine Hic, feminine Haec, or plural His).",
        ),
        choose(
            "hl1_5",
            "Synthetic",
            "Deus erat in principio, et hoc Verbum erat apud Deum.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "God was in the beginning, and this Word was with God.",
                "God was with the beginning, and this Word was in God.",
                "The Word was in the beginning, and this God was with the Word.",
                "This beginning was in God, and God was with the Word.",
            ],
            "God was in the beginning, and this Word was with God.",
            "Clean reading! in principio (ablative) = 'in the beginning', while apud Deum (accusative) = 'with God', and hoc agrees with neuter Verbum.",
            "Watch the prepositions and nominative subjects: Deus is subject of in principio ('in the beginning'), and hoc Verbum is subject of apud Deum ('with God').",
        ),
        tiles(
            "hl1_6",
            "John 1:1",
            "In the beginning was the Word.",
            "Build the Latin sentence:",
            "In principio erat Verbum.",
            "Well done! in + ablative (principio), followed by linking verb erat and neuter nominative Verbum.",
            "Put the prepositional phrase In principio first, then erat Verbum.",
            rng,
        ),
        tiles(
            "hl1_7",
            "John 1:1",
            "And the Word was with God.",
            "Build the Latin sentence:",
            "Et Verbum erat apud Deum.",
            "Exact! Verbum (nominative) + erat + apud Deum (accusative).",
            "Order: Et + Verbum (subject) + erat + apud Deum (preposition + accusative).",
            rng,
        ),
        tiles(
            "hl1_8",
            "John 1:2",
            "This was in the beginning with God.",
            "Build the Latin sentence:",
            "Hoc erat in principio apud Deum.",
            "Nicely assembled! Neuter Hoc + erat + in principio (ablative) + apud Deum (accusative).",
            "Start with Hoc erat, then in principio, then apud Deum.",
            rng,
        ),
        tiles(
            "hl1_9",
            "Synthetic",
            "God was in the beginning, and this Word was God.",
            "Build the Latin sentence:",
            "Deus erat in principio, et hoc Verbum erat Deus.",
            "Great! Both clauses use linking verb erat with nominatives (Deus, hoc Verbum, Deus) and in + ablative (principio).",
            "First clause: Deus erat in principio, — second clause: et hoc Verbum erat Deus.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 2: factum est "was made" (John 1:3-4)
    # ------------------------------------------------------------------
    batch["2"] = [
        choose(
            "hl2_1",
            "John 1:3",
            "Omnia per ___ facta sunt.",
            'Complete the Latin for "All things were made through him":',
            ["ipse", "ipso", "ipsum", "ipsi"],
            "ipsum",
            "Correct! per ('through') always governs the accusative case: masculine ipse becomes ipsum (-um).",
            "per takes the accusative (ipsum), whereas ipso is ablative (used after sine or in), ipse is nominative, and ipsi is dative/plural.",
        ),
        choose(
            "hl2_2",
            "John 1:3",
            "Sine ___ factum est nihil.",
            'Complete the Latin for "Without him nothing was made":',
            ["ipsum", "ipso", "ipse", "ipsi"],
            "ipso",
            "Right! sine ('without') always governs the ablative case: sine ipso (-o).",
            "Unlike per (+ accusative ipsum), sine takes the ablative singular ipso (-o).",
        ),
        choose(
            "hl2_3",
            "Synthetic",
            "Omnia per Verbum ___ sunt.",
            'Complete the Latin for "All things were made through the Word":',
            ["factum", "factus", "facta", "facti"],
            "facta",
            "Spot on! In the two-word perfect passive, the participle agrees with its subject: neuter plural Omnia requires neuter plural facta (-a).",
            "Omnia ('all things') is neuter plural, so the perfect passive participle must also be neuter plural (-a: facta sunt), not singular factum.",
        ),
        choose(
            "hl2_4",
            "John 1:4",
            "Vita erat lux ___.",
            'Complete the Latin for "The life was the light of men":',
            ["homo", "hominem", "hominibus", "hominum"],
            "hominum",
            "Yes! hominum is the 3rd-declension genitive plural of homo, hominis ('of men').",
            "To express 'of men', use the 3rd-declension genitive plural hominum (not nominative homo, accusative hominem, or dative/ablative hominibus).",
        ),
        choose(
            "hl2_5",
            "Synthetic",
            "Sine Deo nihil factum est, et in ipso vita erat.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "Through God nothing was made, and with him was life.",
                "Without God nothing was made, and in him was life.",
                "Without God all things were made, and in him was life.",
                "Without God nothing was made, and he was in life.",
            ],
            "Without God nothing was made, and in him was life.",
            "Exact! sine Deo (ablative) = 'without God', nihil factum est (neuter singular perfect passive) = 'nothing was made', and in ipso (ablative) = 'in him' with nominative vita.",
            "Check each phrase: sine = 'without', nihil = 'nothing', in ipso = 'in him', and vita is the nominative subject of erat.",
        ),
        choose(
            "hl2_6",
            "Synthetic",
            "Per Verbum omnia facta sunt, et in Verbo erat lux hominum.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "Without the Word all things were made, and in the Word was the light of men.",
                "Through the Word nothing was made, and in men was the light of the Word.",
                "Through the Word all things were made, and in the Word was the light of men.",
                "In the Word all things were made, and through the Word was the light of men.",
            ],
            "Through the Word all things were made, and in the Word was the light of men.",
            "Great reading! per Verbum (accusative) = 'through the Word', omnia facta sunt (neuter plural) = 'all things were made', and in Verbo (ablative) = 'in the Word'.",
            "Keep per ('through') and in ('in') straight, and notice that hominum ('of men') is genitive plural modifying lux.",
        ),
        tiles(
            "hl2_7",
            "John 1:3",
            "All things were made through him.",
            "Build the Latin sentence:",
            "Omnia per ipsum facta sunt.",
            "Clean! Neuter plural Omnia agrees with perfect passive facta sunt, with per + accusative ipsum.",
            "Start with Omnia, then per ipsum, and end with the two-word perfect passive facta sunt.",
            rng,
        ),
        tiles(
            "hl2_8",
            "John 1:4",
            "In him was life, and the life was the light of men.",
            "Build the Latin sentence:",
            "In ipso vita erat, et vita erat lux hominum.",
            "Well done! in ipso (ablative) + vita erat, then et vita erat lux hominum (genitive plural).",
            "First clause: In ipso vita erat, — second clause: et vita erat lux hominum.",
            rng,
        ),
        tiles(
            "hl2_9",
            "Synthetic",
            "Without the Word nothing was made, and in God was life.",
            "Build the Latin sentence:",
            "Sine Verbo factum est nihil, et in Deo erat vita.",
            "Exact! sine Verbo (ablative) + neuter singular factum est nihil, then in Deo (ablative) erat vita.",
            "Use Sine Verbo factum est nihil, followed by et in Deo erat vita.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 3: lucet "shines" (John 1:5-6)
    # ------------------------------------------------------------------
    batch["3"] = [
        choose(
            "hl3_1",
            "John 1:5",
            "Lux in ___ lucet.",
            'Complete the Latin for "The light shines in the darkness":',
            ["tenebrae", "tenebras", "tenebris", "tenebrarum"],
            "tenebris",
            "Correct! tenebrae ('darkness') is always 1st-declension plural, so after in ('in') it takes the ablative plural ending -is: in tenebris.",
            "tenebrae is plural-only, and in ('in, on') takes the ablative plural -is (tenebris), not nominative -ae, accusative -as, or genitive -arum.",
        ),
        choose(
            "hl3_2",
            "John 1:6",
            "Fuit homo missus a ___.",
            'Complete the Latin for "There was a man sent from God":',
            ["Deus", "Deum", "Dei", "Deo"],
            "Deo",
            "Right! The preposition a/ab ('from, by') always governs the ablative case: a Deo (-o).",
            "a/ab takes the ablative (Deo), whereas Deus is nominative, Deum is accusative, and Dei is genitive.",
        ),
        choose(
            "hl3_3",
            "John 1:6",
            "Fuit homo ___ nomen erat Joannes.",
            'Complete the Latin for "There was a man whose name was John":',
            ["qui", "quod", "cui", "quem"],
            "cui",
            "Yes! Latin expresses possession of a name with the dative of possession: cui nomen erat Joannes (literally 'to whom the name was John').",
            "With sum + nomen, Latin uses the dative relative pronoun cui ('to whom'), not nominative qui/quod or accusative quem.",
        ),
        choose(
            "hl3_4",
            "Synthetic",
            "Tenebrae lucem non ___.",
            'Complete the Latin for "The darkness did not grasp the light":',
            ["comprehendit", "comprehenderunt", "comprehendunt", "comprehendere"],
            "comprehenderunt",
            "Spot on! Because tenebrae is grammatically plural in Latin, the 3rd-person plural perfect takes -erunt: comprehenderunt.",
            "tenebrae is always plural in Latin and the action is past ('did not grasp'), requiring 3rd-person plural perfect comprehenderunt (-erunt).",
        ),
        choose(
            "hl3_5",
            "Synthetic",
            "Lux in tenebris lucet, et tenebrae eam non comprehenderunt.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The light shines in the darkness, and the darkness did not comprehend it.",
                "The light shone in the darkness, and the darkness does not comprehend it.",
                "The darkness shines in the light, and the light did not comprehend it.",
                "The light shines in the darkness, and it did not comprehend the darkness.",
            ],
            "The light shines in the darkness, and the darkness did not comprehend it.",
            "Exact! lucet (-t) is present tense ('shines'), comprehenderunt (-erunt) is perfect tense ('comprehended'), and feminine accusative eam refers back to feminine lux.",
            "Check tense and case: lucet is present ('shines'), comprehenderunt is perfect ('comprehended'), and tenebrae (nominative) is the subject while eam (accusative) is the object.",
        ),
        choose(
            "hl3_6",
            "Synthetic",
            "Fuit homo a Deo missus, et in ipso lux non erat.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "There is a man sent to God, and the light was not in him.",
                "A man sent God, and the light was not in him.",
                "There was a man sent from God, and he was not in the light.",
                "There was a man sent from God, and the light was not in him.",
            ],
            "There was a man sent from God, and the light was not in him.",
            "Clean reading! Fuit (perfect of sum) = 'there was', missus a Deo (passive participle + ablative of agent) = 'sent from God', and lux (nominative) was not in ipso ('in him').",
            "Watch the passive participle missus a Deo ('sent from God') and the nominative subject lux in the second clause ('the light was not in him').",
        ),
        tiles(
            "hl3_7",
            "John 1:5",
            "The light shines in the darkness.",
            "Build the Latin sentence:",
            "Lux in tenebris lucet.",
            "Well done! Nominative Lux + in tenebris (ablative plural) + present verb lucet.",
            "Order: Lux (subject) + in tenebris + lucet (verb).",
            rng,
        ),
        tiles(
            "hl3_8",
            "John 1:6",
            "There was a man sent from God, whose name was John.",
            "Build the Latin sentence:",
            "Fuit homo missus a Deo, cui nomen erat Joannes.",
            "Nicely done! Fuit homo missus a Deo (ablative), followed by the dative of possession cui nomen erat Joannes.",
            "First clause: Fuit homo missus a Deo, — second clause: cui nomen erat Joannes.",
            rng,
        ),
        tiles(
            "hl3_9",
            "Synthetic",
            "In the darkness the light of men shines, and the darkness did not grasp it.",
            "Build the Latin sentence:",
            "In tenebris lux hominum lucet, et tenebrae eam non comprehenderunt.",
            "Great recombination! in tenebris (ablative plural), lux hominum (genitive plural), present lucet, and plural perfect comprehenderunt with feminine accusative eam.",
            "First clause: In tenebris lux hominum lucet, — second clause: et tenebrae eam non comprehenderunt.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 4: ut "in order that" (John 1:7-8)
    # ------------------------------------------------------------------
    batch["4"] = [
        choose(
            "hl4_1",
            "John 1:7",
            "Hic venit in ___ de lumine.",
            'Complete the Latin for "This man came for a witness concerning the light":',
            ["testimonio", "testimonium", "testimonii", "testimonia"],
            "testimonium",
            "Correct! With motion or purpose ('into, for'), in governs the accusative: neuter singular testimonium.",
            "Here in expresses purpose ('for a witness'), so it takes the accusative testimonium rather than the ablative testimonio (location).",
        ),
        choose(
            "hl4_2",
            "John 1:7",
            "Venit ut testimonium ___ de lumine.",
            'Complete the Latin for "He came in order that he might bear witness concerning the light":',
            ["perhibet", "perhibere", "perhiberet", "perhiberent"],
            "perhiberet",
            "Right! After past venit, a purpose clause with ut uses the imperfect subjunctive: infinitive perhibere + singular ending -t -> perhiberet.",
            "ut after a past verb takes the imperfect subjunctive (infinitive + personal ending): singular perhiberet, not present indicative perhibet or plural perhiberent.",
        ),
        choose(
            "hl4_3",
            "John 1:7",
            "Venit ut omnes ___ per illum.",
            'Complete the Latin for "He came in order that all might believe through him":',
            ["crederet", "credunt", "crederent", "credidit"],
            "crederent",
            "Spot on! Plural omnes ('all') with ut after past venit takes the 3rd-person plural imperfect subjunctive: credere + -nt -> crederent.",
            "omnes is plural and follows ut after a past verb, so use imperfect subjunctive plural crederent (not singular crederet or indicative credunt/credidit).",
        ),
        choose(
            "hl4_4",
            "John 1:8",
            "Joannes testimonium perhiberet de ___.",
            'Complete the Latin for "John might bear witness concerning the light":',
            ["lumen", "luminis", "lumina", "lumine"],
            "lumine",
            "Yes! de ('concerning, about') always takes the ablative case: 3rd-declension neuter lumen, luminis has ablative singular lumine (-e).",
            "de governs the ablative singular: 3rd-declension lumine (-e), not nominative/accusative lumen, genitive luminis, or plural lumina.",
        ),
        choose(
            "hl4_5",
            "Synthetic",
            "Hic homo venit in testimonium, sed non erat ille lux.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "That man came in a witness, but this one was not the light.",
                "This man came for a witness, and that one was the light.",
                "This man came for a witness, but that one was not the light.",
                "This man comes for a witness, but that one is not the light.",
            ],
            "This man came for a witness, but that one was not the light.",
            "Exact! hic = 'this', ille = 'that (one)', in testimonium (accusative) = 'for a witness', sed = 'but', and venit/erat are past.",
            "Notice the contrast of demonstratives hic ('this') vs. ille ('that one'), the conjunction sed ('but'), and past tense venit/erat.",
        ),
        choose(
            "hl4_6",
            "Synthetic",
            "Homo a Deo missus venit ut omnes crederent per illum.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "A man sent from God came so that all might believe through him.",
                "A man sent from God came because all believed through him.",
                "A man sent from God came so that he might believe through all.",
                "A man sent from God comes so that all may believe without him.",
            ],
            "A man sent from God came so that all might believe through him.",
            "Clean! ut + imperfect subjunctive crederent expresses purpose ('so that all might believe'), and per illum (accusative) = 'through him'.",
            "ut + imperfect subjunctive (crederent) expresses purpose ('so that ... might'), with omnes as plural subject and per illum ('through him').",
        ),
        tiles(
            "hl4_7",
            "John 1:8",
            "He was not the light, but (came) in order to bear witness concerning the light.",
            "Build the Latin sentence:",
            "Non erat ille lux, sed ut testimonium perhiberet de lumine.",
            "Well done! Non erat ille lux, followed by sed ut testimonium perhiberet (imperfect subjunctive) de lumine (ablative).",
            "First clause: Non erat ille lux, — second clause: sed ut testimonium perhiberet de lumine.",
            rng,
        ),
        tiles(
            "hl4_8",
            "John 1:7",
            "This man came for a witness so that all might believe through him.",
            "Build the Latin sentence:",
            "Hic venit in testimonium ut omnes crederent per illum.",
            "Exact! in testimonium (accusative of purpose) + ut omnes crederent (imperfect subjunctive plural) + per illum (accusative).",
            "Order: Hic venit in testimonium + ut omnes crederent per illum.",
            rng,
        ),
        tiles(
            "hl4_9",
            "Synthetic",
            "John came from God in order that he might bear witness concerning the Word.",
            "Build the Latin sentence:",
            "Joannes venit a Deo ut testimonium perhiberet de Verbo.",
            "Great! a Deo (ablative), ut testimonium perhiberet (imperfect subjunctive), and de Verbo (ablative).",
            "Start with Joannes venit a Deo, then the purpose clause ut testimonium perhiberet de Verbo.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 5: lux vera "the true light" (John 1:9-11)
    # ------------------------------------------------------------------
    batch["5"] = [
        choose(
            "hl5_1",
            "John 1:9",
            "Erat lux ___, quae illuminat omnem hominem.",
            'Complete the Latin for "There was the true light, which enlightens every man":',
            ["verus", "verum", "vera", "veri"],
            "vera",
            "Correct! lux is feminine nominative singular, so the adjective verus, -a, -um must match it in gender, number, and case: vera.",
            "Adjectives agree with their noun in gender, number, and case: feminine singular lux requires feminine singular vera.",
        ),
        choose(
            "hl5_2",
            "John 1:10",
            "Mundus per ipsum ___ est.",
            'Complete the Latin for "The world was made through him":',
            ["factum", "facta", "factus", "facti"],
            "factus",
            "Right! mundus is masculine nominative singular, so the perfect passive participle agrees as masculine singular factus (-us).",
            "Compare Verbum factum est (neuter) and omnia facta sunt (neuter plural) with masculine singular mundus factus est (-us).",
        ),
        choose(
            "hl5_3",
            "John 1:9",
            "Lux illuminat omnem hominem ___ in hunc mundum.",
            'Complete the Latin for "The light enlightens every man coming into this world":',
            ["veniens", "venientem", "venientes", "venit"],
            "venientem",
            "Spot on! omnem hominem is masculine accusative singular, so the present active participle veniens agrees in the accusative singular: venientem.",
            "The participle modifies omnem hominem (accusative singular), so it must also be accusative singular: venientem (not nominative veniens or plural venientes).",
        ),
        choose(
            "hl5_4",
            "John 1:11",
            "In ___ venit, et sui eum non receperunt.",
            'Complete the Latin for "He came unto his own home, and his own people did not receive him":',
            ["proprio", "proprius", "propria", "proprii"],
            "propria",
            "Yes! Neuter plural propria is used as a substantive adjective ('his own things / his own home') in the accusative after in ('into, unto').",
            "in + accusative neuter plural propria means 'unto his own things/home', contrasting with masculine plural sui ('his own people').",
        ),
        choose(
            "hl5_5",
            "Synthetic",
            "Lux vera venit in hunc mundum, et mundus eam non cognovit.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The true light was in this world, and it did not recognize the world.",
                "The true light came into this world, and the world did not recognize it.",
                "This world came into the true light, and the light did not recognize it.",
                "The true light came into this world, and the world recognized it.",
            ],
            "The true light came into this world, and the world did not recognize it.",
            "Exact! in hunc mundum (accusative) = 'into this world', mundus (nominative) is subject of cognovit, and feminine accusative eam refers to lux vera.",
            "Check motion vs. location (in hunc mundum = 'into this world'), negation (non cognovit), and subject (mundus) vs. object (eam = 'it').",
        ),
        choose(
            "hl5_6",
            "Synthetic",
            "Verbum venit in propria, sed sui ipsum non receperunt.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "His own people came into the Word, but he did not receive his own home.",
                "The Word was in his own home, and his own people received him.",
                "The Word came unto his own people, but his own home did not receive him.",
                "The Word came unto his own home, but his own people did not receive him.",
            ],
            "The Word came unto his own home, but his own people did not receive him.",
            "Clean reading! Neuter plural in propria = 'unto his own things/home', while masculine plural sui (nominative) = 'his own people', subject of receperunt.",
            "Distinguish the two substantive adjectives: neuter plural in propria ('unto his own home') vs. masculine plural sui ('his own people').",
        ),
        tiles(
            "hl5_7",
            "John 1:10",
            "He was in the world, and the world was made through him.",
            "Build the Latin sentence:",
            "In mundo erat, et mundus per ipsum factus est.",
            "Well done! in mundo (ablative of location), then masculine singular mundus agreeing with factus est.",
            "First clause: In mundo erat, — second clause: et mundus per ipsum factus est.",
            rng,
        ),
        tiles(
            "hl5_8",
            "John 1:11",
            "He came unto his own, and his own people did not receive him.",
            "Build the Latin sentence:",
            "In propria venit, et sui eum non receperunt.",
            "Exact! in propria (accusative neuter plural) venit, et sui (nominative masculine plural) eum non receperunt.",
            "First clause: In propria venit, — second clause: et sui eum non receperunt.",
            rng,
        ),
        tiles(
            "hl5_9",
            "Synthetic",
            "The true light enlightens every man coming into this world.",
            "Build the Latin sentence:",
            "Lux vera illuminat omnem hominem venientem in hunc mundum.",
            "Great! lux vera (feminine nominative), omnem hominem venientem (masculine accusative + present participle), and in hunc mundum (accusative of motion).",
            "Order: Lux vera + illuminat + omnem hominem venientem + in hunc mundum.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 6: filios Dei "sons of God" (John 1:12-13)
    # ------------------------------------------------------------------
    batch["6"] = [
        choose(
            "hl6_1",
            "John 1:12",
            "Quotquot receperunt eum, dedit ___ potestatem.",
            'Complete the Latin for "As many as received him, to them he gave power":',
            ["eos", "eorum", "eis", "ei"],
            "eis",
            "Correct! Verbs of giving (do, dedit) take the dative indirect object for the recipient: plural eis ('to them').",
            "Use the dative plural eis ('to them') as the indirect object of dedit (not accusative eos, genitive eorum, or singular ei).",
        ),
        choose(
            "hl6_2",
            "John 1:12",
            "Dedit eis potestatem ___ Dei fieri.",
            'Complete the Latin for "He gave to them power to become sons of God":',
            ["filii", "filius", "filios", "filiorum"],
            "filios",
            "Right! With the infinitive fieri ('to become'), the predicate noun takes the accusative plural: filios Dei fieri.",
            "In John 1:12 the Vulgate uses accusative plural filios before the infinitive fieri ('to become sons of God').",
        ),
        choose(
            "hl6_3",
            "John 1:13",
            "Non ex ___ carnis, sed ex Deo nati sunt.",
            'Complete the Latin for "They were born not of the will of the flesh, but of God":',
            ["voluntas", "voluntatem", "voluntatis", "voluntate"],
            "voluntate",
            "Spot on! ex ('out of, from') always takes the ablative: 3rd-declension voluntas, voluntatis -> ablative singular voluntate (-e).",
            "ex governs the ablative case: 3rd-declension voluntate (-e), not nominative voluntas, accusative voluntatem, or genitive voluntatis.",
        ),
        choose(
            "hl6_4",
            "Synthetic",
            "Qui credunt in nomine ejus ex Deo ___ sunt.",
            'Complete the Latin for "Those who believe in his name are born of God":',
            ["natus", "nata", "nati", "natum"],
            "nati",
            "Yes! Deponent nascor ('to be born') agrees with its masculine plural subject qui ('those who'): nati sunt.",
            "qui credunt is masculine plural, so the participle of deponent nascor must be masculine plural nati (nati sunt).",
        ),
        choose(
            "hl6_5",
            "Synthetic",
            "Deus dedit eis potestatem, qui credunt in nomine Verbi.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "Those who believe in the name of the Word gave power to God.",
                "God gave power to those who believe in the name of the Word.",
                "God gave power to him who believed in the name of the Word.",
                "God received power from those who believe in the name of the Word.",
            ],
            "God gave power to those who believe in the name of the Word.",
            "Exact! Deus (nominative) dedit eis (dative plural) potestatem (accusative), and qui credunt in nomine Verbi uses the Vulgate idiom credere in + ablative.",
            "Watch the subject (Deus), dative plural indirect object (eis ... qui credunt, present plural), and direct object (potestatem).",
        ),
        choose(
            "hl6_6",
            "Synthetic",
            "Filii Dei non ex voluntate viri, sed ex Deo nati sunt.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The sons of man were born not from the will of God, but from man.",
                "The son of God was born not from the will of man, but from God.",
                "The sons of God were born not from the will of man, but from God.",
                "The sons of God were born from the will of man, and not from God.",
            ],
            "The sons of God were born not from the will of man, but from God.",
            "Clean reading! Filii Dei (nominative plural) agrees with deponent nati sunt, contrasting non ex voluntate viri ('not from the will of man') with sed ex Deo ('but from God').",
            "Check plural Filii Dei ('sons of God'), genitive viri ('of man'), and the negation non ... sed ('not ... but').",
        ),
        tiles(
            "hl6_7",
            "John 1:12",
            "He gave them power to become sons of God.",
            "Build the Latin sentence:",
            "Dedit eis potestatem filios Dei fieri.",
            "Well done! dedit + dative eis + accusative potestatem + filios Dei fieri.",
            "Start with Dedit eis potestatem, then filios Dei fieri.",
            rng,
        ),
        tiles(
            "hl6_8",
            "John 1:13",
            "They were born not of the will of the flesh, but of God.",
            "Build the Latin sentence:",
            "Non ex voluntate carnis, sed ex Deo nati sunt.",
            "Exact! ex + ablative (voluntate, Deo), genitive carnis ('of the flesh'), and deponent nati sunt.",
            "First half: Non ex voluntate carnis, — second half: sed ex Deo nati sunt.",
            rng,
        ),
        tiles(
            "hl6_9",
            "Synthetic",
            "To those who believe in his name he gave power to become sons of God.",
            "Build the Latin sentence:",
            "His qui credunt in nomine ejus dedit potestatem filios Dei fieri.",
            "Great synthesis! Dative plural His qui credunt in nomine ejus + dedit potestatem filios Dei fieri.",
            "Put His qui credunt in nomine ejus first, then dedit potestatem filios Dei fieri.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 7: habitavit in nobis "dwelt among us" (John 1:14-15a)
    # ------------------------------------------------------------------
    batch["7"] = [
        choose(
            "hl7_1",
            "John 1:14",
            "Et ___ gloriam ejus.",
            'Complete the Latin for "And we saw his glory":',
            ["vidit", "vidimus", "viderunt", "vidi"],
            "vidimus",
            "Correct! The universal 1st-person plural perfect ending is -imus: vidimus ('we saw').",
            "Use -imus for 'we' in the perfect tense (vidimus), not -i ('I'), -it ('he/she'), or -erunt ('they').",
        ),
        choose(
            "hl7_2",
            "John 1:14",
            "Verbum habitavit in ___.",
            'Complete the Latin for "The Word dwelt among us":',
            ["nos", "nostri", "nobis", "nostrum"],
            "nobis",
            "Right! in ('in, among') governs the ablative case: the ablative of nos ('we') is nobis (in nobis = 'among us').",
            "After in ('among'), nos takes its ablative form nobis (not nominative/accusative nos or genitive nostri/nostrum).",
        ),
        choose(
            "hl7_3",
            "John 1:14",
            "Verbum habitavit in nobis, plenum gratiae et ___.",
            'Complete the Latin for "The Word dwelt among us, full of grace and of truth":',
            ["veritas", "veritatem", "veritate", "veritatis"],
            "veritatis",
            "Spot on! Adjectives of fullness like plenus govern the genitive case: 3rd-declension veritas -> genitive singular veritatis ('of truth').",
            "plenus ('full of') takes the genitive case: 1st-declension gratiae and 3rd-declension veritatis (-is).",
        ),
        choose(
            "hl7_4",
            "John 1:15",
            "Joannes testimonium perhibet de ipso, et clamat ___.",
            'Complete the Latin for "John bears witness concerning him, and cries out saying":',
            ["dixit", "dicere", "dicens", "dicentem"],
            "dicens",
            "Yes! The present active participle dicens ('saying') is nominative singular, agreeing with the subject Joannes.",
            "To agree with nominative subject Joannes, use the nominative singular present participle dicens (not accusative dicentem, perfect dixit, or infinitive dicere).",
        ),
        choose(
            "hl7_5",
            "Synthetic",
            "Joannes testimonium perhibet de Verbo, et vidimus gloriam Patris.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "John bears witness concerning the Word, and we saw the glory of the Father.",
                "John might bear witness concerning the Word, and he saw the glory of the Father.",
                "John bore witness concerning the Word, and they saw the glory of the Father.",
                "John bears witness concerning the Father, and we saw the glory of the Word.",
            ],
            "John bears witness concerning the Word, and we saw the glory of the Father.",
            "Exact! perhibet (-t) is present indicative ('bears witness', unlike Lesson 4's subjunctive perhiberet), and vidimus (-imus) is 1st-person plural perfect ('we saw').",
            "Check the verb endings: perhibet is present indicative ('bears witness'), vidimus is 'we saw' (-imus), and Patris is genitive ('of the Father').",
        ),
        choose(
            "hl7_6",
            "Synthetic",
            "Unigenitus a Patre habitavit in nobis, plenus gratiae et veritatis.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The Father dwelt among the only-begotten, full of grace and truth.",
                "The only-begotten from the Father dwells among us, without grace and truth.",
                "We dwelt among the only-begotten from the Father, full of grace and truth.",
                "The only-begotten from the Father dwelt among us, full of grace and truth.",
            ],
            "The only-begotten from the Father dwelt among us, full of grace and truth.",
            "Clean reading! Unigenitus (nominative) agrees with plenus, a Patre (ablative) = 'from the Father', habitavit (-it) = perfect 'dwelt', and in nobis = 'among us'.",
            "Match subject and prepositions: Unigenitus (subject) a Patre ('from the Father') habitavit (past 'dwelt') in nobis ('among us').",
        ),
        tiles(
            "hl7_7",
            "John 1:14",
            "And the Word was made flesh, and dwelt among us.",
            "Build the Latin sentence:",
            "Et Verbum caro factum est, et habitavit in nobis.",
            "Well done! Neuter Verbum agrees with factum est, followed by perfect habitavit + in nobis (ablative).",
            "First clause: Et Verbum caro factum est, — second clause: et habitavit in nobis.",
            rng,
        ),
        tiles(
            "hl7_8",
            "Synthetic",
            "The Word dwelt among us, full of grace and truth.",
            "Build the Latin sentence:",
            "Verbum habitavit in nobis, plenum gratiae et veritatis.",
            "Exact! Neuter plenum agrees with Verbum and takes genitives gratiae et veritatis.",
            "Start with Verbum habitavit in nobis, then add plenum gratiae et veritatis.",
            rng,
        ),
        tiles(
            "hl7_9",
            "Synthetic",
            "John cries out saying and bears witness concerning the Father.",
            "Build the Latin sentence:",
            "Joannes clamat dicens et testimonium perhibet de Patre.",
            "Great! Nominative participle dicens agrees with Joannes, present perhibet, and de + ablative Patre.",
            "Order: Joannes clamat dicens + et testimonium perhibet de Patre.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 8: per Jesum Christum (John 1:15b-17)
    # ------------------------------------------------------------------
    batch["8"] = [
        choose(
            "hl8_1",
            "John 1:15",
            "Qui post me ___ est, ante me factus est.",
            'Complete the Latin for "He who is about to come after me was made before me":',
            ["veniens", "venit", "venturus", "venturum"],
            "venturus",
            "Correct! The future active participle (-urus, -a, -um) + sum expresses what is about to happen: masculine nominative venturus est.",
            "Use the masculine nominative singular future active participle venturus with est ('is about to come'), agreeing with qui.",
        ),
        choose(
            "hl8_2",
            "John 1:17",
            "Lex per Moysen ___ est.",
            'Complete the Latin for "The law was given through Moses":',
            ["datus", "datum", "data", "dati"],
            "data",
            "Right! lex, legis is feminine singular, so the perfect passive participle agrees in the feminine singular: data est.",
            "Compare Verbum factum est (neuter) and mundus factus est (masculine) with feminine singular lex data est (-a).",
        ),
        choose(
            "hl8_3",
            "John 1:16",
            "De ___ ejus nos omnes accepimus.",
            'Complete the Latin for "Of his fulness we all have received":',
            ["plenitudo", "plenitudinem", "plenitudinis", "plenitudine"],
            "plenitudine",
            "Spot on! de ('of, from') always takes the ablative: 3rd-declension plenitudo, plenitudinis -> ablative singular plenitudine (-e).",
            "After de, use the 3rd-declension ablative singular plenitudine (-e), not nominative plenitudo, accusative plenitudinem, or genitive plenitudinis.",
        ),
        choose(
            "hl8_4",
            "John 1:16",
            "Accepimus gratiam pro ___.",
            'Complete the Latin for "We have received grace for grace":',
            ["gratiam", "gratiae", "gratia", "gratiis"],
            "gratia",
            "Yes! pro ('for, in place of') always governs the ablative case: 1st-declension ablative singular gratia (-a).",
            "The direct object gratiam is accusative, but after pro ('for, upon') 1st-declension gratia takes the ablative singular ending -a (gratia).",
        ),
        choose(
            "hl8_5",
            "Synthetic",
            "Qui post me venturus est, prior me erat.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "He who came before me is to come after me.",
                "He who is to come after me was before me.",
                "He who is coming after me will be before me.",
                "He who is to come before me was after me.",
            ],
            "He who is to come after me was before me.",
            "Exact! post me (accusative) + venturus est (future active participle) = 'is to come after me', and prior me uses the ablative of comparison ('earlier than / before me').",
            "Check post ('after') vs. prior ('earlier, before'), future participle venturus est ('is to come'), and imperfect erat ('was').",
        ),
        choose(
            "hl8_6",
            "Synthetic",
            "Quia lex per Moysen data est, gratia autem per Jesum Christum facta est.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "Because Moses gave the law, and Jesus Christ received grace.",
                "Because the law was made through Jesus Christ, but grace was given through Moses.",
                "Because the law was given through Moses, but grace was made through Jesus Christ.",
                "Because the law is given without Moses, but grace is made without Jesus Christ.",
            ],
            "Because the law was given through Moses, but grace was made through Jesus Christ.",
            "Clean reading! quia = 'because', lex data est and gratia facta est are both feminine singular perfect passives, and per (+ accusative) = 'through'.",
            "Match each passive verb and per-phrase: lex data est ('the law was given') per Moysen, gratia facta est ('grace was made') per Jesum Christum.",
        ),
        tiles(
            "hl8_7",
            "John 1:15",
            "He who is to come after me was made before me.",
            "Build the Latin sentence:",
            "Qui post me venturus est, ante me factus est.",
            "Well done! Future active participle venturus est with post me (accusative), then ante me (accusative) + perfect passive factus est.",
            "First clause: Qui post me venturus est, — second clause: ante me factus est.",
            rng,
        ),
        tiles(
            "hl8_8",
            "John 1:16",
            "Of his fulness we all have received.",
            "Build the Latin sentence:",
            "De plenitudine ejus nos omnes accepimus.",
            "Exact! de plenitudine (ablative) ejus + nos omnes + 1st-person plural perfect accepimus (-imus).",
            "Start with De plenitudine ejus, then nos omnes accepimus.",
            rng,
        ),
        tiles(
            "hl8_9",
            "Synthetic",
            "The law was given through Moses, and truth was made through Jesus Christ.",
            "Build the Latin sentence:",
            "Lex per Moysen data est, et veritas per Jesum Christum facta est.",
            "Great! Both feminine singular subjects (Lex, veritas) take feminine singular participles (data est, facta est) with per + accusative.",
            "First clause: Lex per Moysen data est, — second clause: et veritas per Jesum Christum facta est.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 9: Deum nemo vidit "no one has seen God" (John 1:18-19)
    # ------------------------------------------------------------------
    batch["9"] = [
        choose(
            "hl9_1",
            "John 1:18",
            "___ nemo vidit umquam.",
            'Complete the Latin for "No one has ever seen God":',
            ["Deus", "Deo", "Dei", "Deum"],
            "Deum",
            "Correct! Even placed first for dramatic emphasis, 'God' is the direct object of vidit, so it must take the accusative ending -um: Deum.",
            "nemo ('no one') is the nominative subject; 'God' is the direct object, so it requires the accusative Deum (-um) despite standing first.",
        ),
        choose(
            "hl9_2",
            "John 1:18",
            "Unigenitus Filius est in ___ Patris.",
            'Complete the Latin for "The only-begotten Son is in the bosom of the Father":',
            ["sinus", "sinum", "sinu", "sinui"],
            "sinu",
            "Right! sinus, -us is a 4th-declension noun, whose ablative singular after in ('in') ends in -u: in sinu Patris.",
            "4th-declension nouns form the ablative singular in -u (in sinu), not nominative -us, accusative -um, or dative -ui.",
        ),
        choose(
            "hl9_3",
            "John 1:19",
            "Miserunt sacerdotes ad eum ut ___ eum.",
            'Complete the Latin for "They sent priests to him in order that they might question him":',
            ["interrogant", "interrogaret", "interrogarent", "interrogaverunt"],
            "interrogarent",
            "Spot on! After past miserunt, ut + imperfect subjunctive plural (infinitive interrogare + -nt -> interrogarent) expresses purpose.",
            "With plural subject ('they') after past miserunt + ut, use 3rd-person plural imperfect subjunctive interrogarent (not singular interrogaret or indicative).",
        ),
        choose(
            "hl9_4",
            "John 1:19",
            "Tu ___ es?",
            'Complete the Latin for "Who are you?":',
            ["quid", "quem", "cui", "quis"],
            "quis",
            "Yes! quis ('who?') is the masculine/feminine nominative singular interrogative pronoun paired with linking verb es ('are').",
            "Use nominative personal quis ('who?') with es (not neuter quid 'what?', accusative quem, or dative cui).",
        ),
        choose(
            "hl9_5",
            "Synthetic",
            "Deum nemo vidit umquam, sed unigenitus Filius ipse enarravit.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "God has never seen anyone, but the only-begotten Son himself has declared him.",
                "No one has ever seen God, but the only-begotten Son himself has declared him.",
                "No one has ever seen the Son, but God himself has declared him.",
                "No one will ever see God, and the only-begotten Son did not declare him.",
            ],
            "No one has ever seen God, but the only-begotten Son himself has declared him.",
            "Exact! Accusative Deum is the direct object of vidit while nominative nemo ('no one') is the subject; unigenitus Filius ipse is subject of perfect enarravit.",
            "Do not let word order fool you: Deum (-um) is the object, nemo is the subject ('No one has ever seen God'), and sed introduces the Son's declaration.",
        ),
        choose(
            "hl9_6",
            "Synthetic",
            "Sacerdotes et Levitas miserunt Judaei ad Joannem ut interrogarent eum.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The priests and Levites sent the Jews to John in order that he might question them.",
                "The Jews sent priests and Levites from John because they questioned him.",
                "John sent priests and Levites to the Jews in order that they might question him.",
                "The Jews sent priests and Levites to John in order that they might question him.",
            ],
            "The Jews sent priests and Levites to John in order that they might question him.",
            "Clean reading! Nominative plural Judaei is the subject of miserunt, Sacerdotes et Levitas (accusative) are the direct objects placed first for emphasis, ad Joannem = 'to John', and ut interrogarent eum = 'in order that they might question him'.",
            "Watch the case endings: Judaei (-i) is nominative subject, Sacerdotes et Levitas (-as) are accusative objects, and ad Joannem means 'to John'.",
        ),
        tiles(
            "hl9_7",
            "John 1:18",
            "No one has ever seen God.",
            "Build the Latin sentence (putting God first for emphasis):",
            "Deum nemo vidit umquam.",
            "Well done! Emphatic object-first word order: Deum (accusative) + nemo (nominative) + vidit + umquam.",
            "Place emphatic Deum first, then nemo vidit umquam.",
            rng,
        ),
        tiles(
            "hl9_8",
            "John 1:18",
            "The only-begotten Son, who is in the bosom of the Father, he has declared him.",
            "Build the Latin sentence:",
            "Unigenitus Filius, qui est in sinu Patris, ipse enarravit.",
            "Exact! 4th-declension ablative in sinu Patris, relative clause qui est ..., and emphatic ipse enarravit.",
            "Order: Unigenitus Filius, + qui est in sinu Patris, + ipse enarravit.",
            rng,
        ),
        tiles(
            "hl9_9",
            "Synthetic",
            "The Jews sent priests to John in order that they might question him.",
            "Build the Latin sentence:",
            "Miserunt Judaei sacerdotes ad Joannem ut interrogarent eum.",
            "Great! Perfect plural Miserunt + Judaei + sacerdotes + ad Joannem (accusative) + ut interrogarent eum (imperfect subjunctive).",
            "First clause: Miserunt Judaei sacerdotes ad Joannem — purpose clause: ut interrogarent eum.",
            rng,
        ),
    ]

    # ------------------------------------------------------------------
    # LESSON 10: Review of Unit 1 (John 1:1-19) — 12 exercises (5 choose + 7 tiles)
    # ------------------------------------------------------------------
    batch["10"] = [
        choose(
            "hl10_1",
            "Synthetic",
            "Filius qui est in ___ Patris venit in hunc mundum.",
            'Complete the Latin for "The Son who is in the bosom of the Father came into this world":',
            ["sinus", "sinum", "sinu", "sinui"],
            "sinu",
            "Correct! Notice the contrast: in sinu Patris uses 4th-declension ablative (-u) for location ('in the bosom'), while in hunc mundum uses accusative for motion ('into this world').",
            "For location ('in the bosom'), in takes the 4th-declension ablative singular sinu (-u), contrasting with accusative in hunc mundum.",
        ),
        choose(
            "hl10_2",
            "Synthetic",
            "Mundus per Verbum ___ est, sed lex per Moysen data est.",
            'Complete the Latin for "The world was made through the Word, but the law was given through Moses":',
            ["factum", "facta", "facti", "factus"],
            "factus",
            "Right! Perfect passive participles agree with their subject: masculine singular Mundus takes factus est, while feminine singular lex takes data est.",
            "Match the gender and number of Mundus (masculine singular -> factus est), contrasting with feminine lex data est and neuter Verbum factum est.",
        ),
        choose(
            "hl10_3",
            "Synthetic",
            "Fuit homo cui nomen erat Joannes; hic venit ut omnes crederent per illum.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "There was a man who named John; this man came because all believed through him.",
                "There was a man whose name was John; this man came so that all might believe through him.",
                "There was a man whose name was John; this man came so that he might believe through all.",
                "John was a man without a name; he came so that all might believe in him.",
            ],
            "There was a man whose name was John; this man came so that all might believe through him.",
            "Spot on! cui nomen erat Joannes is the dative of possession ('whose name was John'), and ut omnes crederent is a purpose clause with imperfect subjunctive plural ('so that all might believe').",
            "Recall the dative of possession (cui nomen erat = 'whose name was') and purpose clause ut + imperfect subjunctive plural crederent ('so that all might believe').",
        ),
        choose(
            "hl10_4",
            "Synthetic",
            "Qui post me venturus est, prior me erat, et de plenitudine ejus nos omnes accepimus.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "He who came before me is to come after me, and of our fulness he received all.",
                "He who is to come before me was after me, and of his fulness we all have received.",
                "He who is to come after me was before me, and of his fulness we all have received.",
                "He who is to come after me was before me, and we gave all things to his fulness.",
            ],
            "He who is to come after me was before me, and of his fulness we all have received.",
            "Exact! venturus est (future active participle = 'is to come'), prior me (ablative of comparison = 'before me'), de plenitudine (ablative), and accepimus (-imus = 'we received').",
            "Check each structure: post me venturus est ('is to come after me'), prior me erat ('was before me'), and nos omnes accepimus ('we all have received').",
        ),
        choose(
            "hl10_5",
            "Synthetic",
            "Gloriam Patris vidimus, et filii Dei ex Deo nati sunt.",
            "Read the Latin carefully and choose the accurate translation:",
            [
                "The glory of the Father saw us, and God was born of the sons of God.",
                "We saw the Father of glory, and the sons of God gave birth to God.",
                "They saw the glory of the Father, and the son of God was born of God.",
                "We saw the glory of the Father, and the sons of God were born of God.",
            ],
            "We saw the glory of the Father, and the sons of God were born of God.",
            "Clean synthesis! Object-first Gloriam Patris + vidimus ('we saw'), followed by plural filii Dei + ex Deo (ablative) + deponent nati sunt ('were born').",
            "Watch endings: Gloriam (-am) is the direct object of vidimus ('we saw'), Patris is genitive ('of the Father'), and filii Dei ... nati sunt is plural deponent ('were born').",
        ),
        tiles(
            "hl10_6",
            "Synthetic",
            "In the beginning was the Word with God, and all things were made through him.",
            "Build the Latin sentence:",
            "In principio erat Verbum apud Deum, et omnia per ipsum facta sunt.",
            "Well done! Combines in + ablative, apud + accusative, per + accusative, and neuter plural perfect passive omnia facta sunt.",
            "First clause: In principio erat Verbum apud Deum, — second clause: et omnia per ipsum facta sunt.",
            rng,
        ),
        tiles(
            "hl10_7",
            "Synthetic",
            "The true light shines in the darkness, and the darkness did not comprehend it.",
            "Build the Latin sentence:",
            "Lux vera in tenebris lucet, et tenebrae eam non comprehenderunt.",
            "Exact! Adjective agreement Lux vera, 1st-declension ablative plural in tenebris, present lucet, and plural perfect comprehenderunt.",
            "First clause: Lux vera in tenebris lucet, — second clause: et tenebrae eam non comprehenderunt.",
            rng,
        ),
        tiles(
            "hl10_8",
            "Synthetic",
            "John came for a witness so that all might believe through him.",
            "Build the Latin sentence:",
            "Joannes venit in testimonium ut omnes crederent per illum.",
            "Clean! in + accusative of purpose (in testimonium) + ut + imperfect subjunctive plural (crederent) + per illum.",
            "Order: Joannes venit in testimonium + ut omnes crederent per illum.",
            rng,
        ),
        tiles(
            "hl10_9",
            "Synthetic",
            "He gave power to become sons of God to those who believe in his name.",
            "Build the Latin sentence:",
            "Dedit eis potestatem filios Dei fieri, qui credunt in nomine ejus.",
            "Nicely done! Dative indirect object eis, infinitive clause filios Dei fieri, and Vulgate credunt in nomine ejus.",
            "First clause: Dedit eis potestatem filios Dei fieri, — relative clause: qui credunt in nomine ejus.",
            rng,
        ),
        tiles(
            "hl10_10",
            "Synthetic",
            "The Word was made flesh, and dwelt among us, full of grace and truth.",
            "Build the Latin sentence:",
            "Verbum caro factum est, et habitavit in nobis, plenum gratiae et veritatis.",
            "Great! Neuter agreement Verbum ... factum est ... plenum, in nobis (ablative), and genitives gratiae et veritatis with plenum.",
            "Order: Verbum caro factum est, + et habitavit in nobis, + plenum gratiae et veritatis.",
            rng,
        ),
        tiles(
            "hl10_11",
            "John 1:15",
            "He who is to come after me was made before me, because he was before me.",
            "Build the Latin sentence:",
            "Qui post me venturus est, ante me factus est, quia prior me erat.",
            "Spot on! Future active participle venturus est, prepositions post/ante + accusative, quia, and ablative of comparison prior me.",
            "First: Qui post me venturus est, — second: ante me factus est, — third: quia prior me erat.",
            rng,
        ),
        tiles(
            "hl10_12",
            "Synthetic",
            "No one has ever seen God: the Son in the bosom of the Father himself has declared him.",
            "Build the Latin sentence:",
            "Deum nemo vidit umquam: Filius in sinu Patris ipse enarravit.",
            "Masterful! Object-first Deum nemo vidit umquam, 4th-declension ablative in sinu Patris, and emphatic ipse enarravit.",
            "First half: Deum nemo vidit umquam: — second half: Filius in sinu Patris ipse enarravit.",
            rng,
        ),
    ]

    for exs in batch.values():
        for ex in exs:
            if ex["kind"] == "choose":
                rng.shuffle(ex["options"])

    return batch


def verify(batch):
    seen_ids = set()
    errors = []
    warnings = []
    summary = []

    for i in range(1, 11):
        lid = str(i)
        prac = batch[lid]
        n_choose = sum(1 for ex in prac if ex["kind"] == "choose")
        n_tiles = sum(1 for ex in prac if ex["kind"] == "tiles")
        summary.append((lid, len(prac), n_choose, n_tiles))

        if lid == "10":
            if len(prac) != 12 or n_choose != 5 or n_tiles != 7:
                errors.append(f"L10 expected 12 (5c+7t), got {len(prac)} ({n_choose}c+{n_tiles}t)")
        else:
            if not (8 <= len(prac) <= 10):
                errors.append(f"L{lid} expected 8-10, got {len(prac)}")
            if not (5 <= n_choose <= 6 and 3 <= n_tiles <= 4):
                errors.append(f"L{lid} expected 5-6c & 3-4t, got {n_choose}c+{n_tiles}t")

        for ex in prac:
            eid = ex["id"]
            if eid in seen_ids:
                errors.append(f"Duplicate ID: {eid}")
            seen_ids.add(eid)

            m = FORBIDDEN_PROMPT_RE.search(ex.get("prompt", ""))
            if m:
                warnings.append(f"L{lid} {eid}: forbidden prompt match {m.group(0)!r}: {ex['prompt']}")

            if ex["kind"] == "choose":
                opts = ex["options"]
                if len(opts) != 4 or len(set(opts)) != 4:
                    errors.append(f"L{lid} {eid}: need 4 unique options")
                if ex["answer"] not in opts:
                    errors.append(f"L{lid} {eid}: answer not in options")
            elif ex["kind"] == "tiles":
                if sorted(ex["tiles"]) != sorted(ex["target"]):
                    errors.append(f"L{lid} {eid}: tiles mismatch target")
                if ex["tiles"] == ex["target"]:
                    warnings.append(f"L{lid} {eid}: tiles not shuffled")
            else:
                errors.append(f"L{lid} {eid}: unknown kind {ex['kind']}")

            if not ex.get("yes") or not ex.get("no"):
                errors.append(f"L{lid} {eid}: missing yes/no")

    return summary, errors, warnings


def main():
    batch = build_batch()
    summary, errors, warnings = verify(batch)

    for lid, total, nc, nt in summary:
        print(f"  L{lid:>2}: {total:>2} exercises ({nc} choose + {nt} tiles)")

    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print("  WARN:", w)
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print("  ERR:", e)
        sys.exit(1)

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(batch, f, ensure_ascii=False, indent=2)

    tot = sum(x[1] for x in summary)
    tot_c = sum(x[2] for x in summary)
    tot_t = sum(x[3] for x in summary)
    print(f"Wrote {OUT_PATH}: 10 lessons, {tot} exercises ({tot_c} choose + {tot_t} tiles), 0 errors, {len(warnings)} warnings.")


if __name__ == "__main__":
    main()
