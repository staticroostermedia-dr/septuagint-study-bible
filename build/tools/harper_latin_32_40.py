#!/usr/bin/env python3
"""Generate pure Harper-style applied Latin exercises for Batch 4 (Lessons 32-40).

Outputs:
    build/tools/harper_latin_batches/batch_4.json

Pedagogy rules enforced:
- No grammar-jargon quizzing in prompts (no "What case/tense/mood...", "Classify", "Identify").
- No giveaway grammar hints in prompts; prompts give English meaning or ask for translation.
- Grammar terminology lives in `yes` and `no` explanations.
- Regular lessons (32-39): 9 exercises each (6 choose + 3 tiles).
- Review Lesson 40: 12 exercises (5 choose on unseen 1 John 3:1-15 Vulgate + 7 tiles covering John 5-9).
"""

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_PATH = ROOT / "build" / "tools" / "harper_latin_batches" / "batch_4.json"


def choose(ex_id, ref, latin, prompt, options, answer, yes, no):
    return {
        "id": ex_id,
        "kind": "choose",
        "ref": ref,
        "greek": latin,
        "prompt": prompt,
        "options": options,
        "answer": answer,
        "yes": yes,
        "no": no,
    }


def tiles(ex_id, ref, english, prompt, shuffled, target, yes, no):
    return {
        "id": ex_id,
        "kind": "tiles",
        "ref": ref,
        "english": english,
        "prompt": prompt,
        "tiles": shuffled,
        "target": target,
        "yes": yes,
        "no": no,
    }


BATCH_4 = {
    "32": [
        choose(
            "hl32_1",
            "John 5:6 (applied)",
            "Cum ___ discipulus hominem jacentem, cucurrit ad eum.",
            'Complete the Latin for "When the disciple had seen the man lying there, he ran to him":',
            ["vidisset", "vidit", "videt", "videbit"],
            "vidisset",
            "Correct! cum + pluperfect subjunctive (vidisset = perfect infinitive vidisse + -t) expresses an action already completed before the main past verb.",
            "After narrative cum ('when'), a prior past action ('had seen') takes the pluperfect subjunctive vidisset, not indicative vidit, videt, or videbit.",
        ),
        choose(
            "hl32_2",
            "John 5:17 (applied)",
            "Pater meus usque modo ___, et ego in templo ambulo.",
            'Complete the Latin for "My Father is working until now, and I walk in the temple":',
            ["operatur", "operor", "operatus", "operari"],
            "operatur",
            "Correct! operor, operari is a 1st-conjugation deponent verb (passive endings, active meaning); 3rd-person singular present is operatur ('works / is working').",
            "With 3rd-singular subject Pater meus, the deponent verb operor takes the 3rd-singular passive ending -tur: operatur (operor is 1st sg., operari is infinitive).",
        ),
        choose(
            "hl32_3",
            "John 5:8 (applied)",
            "Dicit medicus homini: ___, tolle grabatum tuum et ambula.",
            'Complete the Latin for "Arise, take up your pallet, and walk":',
            ["Surge", "Surgit", "Surrexit", "Surgere"],
            "Surge",
            "Correct! Surge is the 2nd-person singular present active imperative of surgo, surgere, matching tolle and ambula.",
            "A direct singular command ('Arise!') uses the present active imperative Surge (present stem without -re), not indicative surgit/surrexit or infinitive surgere.",
        ),
        choose(
            "hl32_4",
            "Synthetic (John 5)",
            "Cum cognovisset puer quia pater suus sanus factus esset, statim surrexit.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "When the boy had learned that his father had been made well, he immediately arose.",
                "When the boy learns that his father is being made well, he immediately arises.",
                "Before the boy had learned that his father had been made well, he immediately arose.",
                "When the boy had learned that his father would be made well, he will immediately arise.",
            ],
            "When the boy had learned that his father had been made well, he immediately arose.",
            "Right! cum cognovisset (pluperfect subjunctive) and sanus factus esset (pluperfect passive subjunctive) set the completed past circumstance before perfect indicative surrexit.",
            "Check the verb tenses: cum cognovisset ('when he had learned') and factus esset ('had been made') are pluperfect subjunctive, and surrexit ('arose') is perfect indicative.",
        ),
        choose(
            "hl32_5",
            "Synthetic (John 5)",
            "Nos usque modo operamur in templo, et vos grabatos tollitis.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "We are working until now in the temple, and you are taking up the pallets.",
                "We are being worked until now in the temple, and you are taking up the pallets.",
                "We were working until now in the temple, and you took up the pallets.",
                "We worked until now in the temple, and you will take up the pallets.",
            ],
            "We are working until now in the temple, and you are taking up the pallets.",
            "Well done! operamur has a passive ending (-mur) because operor is deponent, so it translates actively ('we are working') alongside present indicative tollitis.",
            "operor is a deponent verb: passive in form (-mur), active in meaning ('we are working'), and both operamur and tollitis are present tense.",
        ),
        choose(
            "hl32_6",
            "Synthetic (John 5)",
            "Cum homo ille multum tempus in porticu haberet, medicus suscitavit eum.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "While that man was spending a long time in the portico, the physician raised him up.",
                "After that man had spent a long time in the portico, the physician will raise him up.",
                "Before that man spends a long time in the portico, the physician raises him up.",
                "Although that man will spend a long time in the portico, the physician was raising him up.",
            ],
            "While that man was spending a long time in the portico, the physician raised him up.",
            "Exact! cum + imperfect subjunctive (haberet) expresses an ongoing past circumstance contemporaneous with perfect indicative suscitavit ('raised up').",
            "Notice cum haberet (imperfect subjunctive = ongoing past state) paired with perfect indicative suscitavit ('raised up').",
        ),
        tiles(
            "hl32_7",
            "Synthetic (John 5)",
            "When the man had taken up his pallet, he walked in the temple.",
            "Build the Latin sentence from the tiles:",
            ["ambulavit.", "grabatum", "homo", "templo", "Cum", "sustulisset,", "suum", "in"],
            ["Cum", "homo", "grabatum", "suum", "sustulisset,", "in", "templo", "ambulavit."],
            "Excellent! Cum homo grabatum suum sustulisset (pluperfect subjunctive of tollo) sets the prior action before in templo ambulavit.",
            "Open with the cum-clause (Cum homo grabatum suum sustulisset,), then add the main clause (in templo ambulavit.).",
        ),
        tiles(
            "hl32_8",
            "John 5:17 (recombined)",
            "My Father works until now, and I work.",
            "Build the Latin sentence from the tiles:",
            ["operor.", "meus", "et", "operatur,", "Pater", "modo", "ego", "usque"],
            ["Pater", "meus", "usque", "modo", "operatur,", "et", "ego", "operor."],
            "Spot on! Deponent operor takes passive endings (-tur, -or) with active meaning in both clauses.",
            "Order the first clause Pater meus usque modo operatur, followed by et ego operor.",
        ),
        tiles(
            "hl32_9",
            "Synthetic (John 5)",
            "Arise, brother, take up your pallet and walk!",
            "Build the Latin sentence from the tiles:",
            ["ambula!", "tuum", "Surge,", "et", "grabatum", "frater,", "tolle"],
            ["Surge,", "frater,", "tolle", "grabatum", "tuum", "et", "ambula!"],
            "Well done! Three 2nd-singular imperatives (Surge, tolle, ambula) with vocative frater and accusative grabatum tuum.",
            "Start with Surge, frater, then tolle grabatum tuum, and finish with et ambula!",
        ),
    ],
    "33": [
        choose(
            "hl33_1",
            "John 5:25 (applied)",
            "Qui vocem magistri ___, statim ad eum venient.",
            'Complete the Latin for "Those who shall have heard the teacher\'s voice will immediately come to him":',
            ["audierint", "audiunt", "audiebant", "audire"],
            "audierint",
            "Correct! Latin uses the future perfect (audierint) for a subordinate action that finishes before the main future verb (venient).",
            "For an action completed prior to a future main verb (venient), Latin requires the future perfect audierint, not present audiunt or imperfect audiebant.",
        ),
        choose(
            "hl33_2",
            "John 5:39 (applied)",
            "___ Scripturas, fratres, quia testimonium de veritate perhibent!",
            'Complete the Latin for "Search the Scriptures, brothers, because they bear witness concerning the truth!":',
            ["Scrutamini", "Scrutatur", "Scrutabor", "Scrutari"],
            "Scrutamini",
            "Correct! Deponent verbs form their 2nd-person plural imperative in -mini: Scrutamini ('Search!').",
            "A plural command from the deponent verb scrutor uses the -mini imperative Scrutamini (not 3rd sg. scrutatur, future scrutabor, or infinitive scrutari).",
        ),
        choose(
            "hl33_3",
            "John 5:24 (applied)",
            "Qui verbum pacis audit, a morte in vitam ___.",
            'Complete the Latin for "He who hears the word of peace has passed from death into life":',
            ["transiit", "transit", "transibit", "transire"],
            "transiit",
            "Correct! transiit is the 3rd-person singular perfect active indicative of transeo, transire ('has passed over').",
            "For 'has passed', use the perfect indicative transiit (transit is present, transibit is future, transire is infinitive).",
        ),
        choose(
            "hl33_4",
            "Synthetic (John 5)",
            "Qui bona fecerint, in resurrectionem vitæ procedent.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Those who shall have done good will come forth into the resurrection of life.",
                "Those who were doing good came forth into the resurrection of life.",
                "Those who do good have come forth into the resurrection of life.",
                "Those who had done good were coming forth into the resurrection of life.",
            ],
            "Those who shall have done good will come forth into the resurrection of life.",
            "Right! Future perfect fecerint marks the prior condition before the 3rd-conjugation future procedent ('will come forth').",
            "Watch the tense pair: fecerint is future perfect ('shall have done') and procedent is future ('will come forth').",
        ),
        choose(
            "hl33_5",
            "Synthetic (John 5)",
            "Scrutamini litteras patrum, et testimonium verum perhibete.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Search the writings of the fathers, and bear true witness!",
                "You are being searched by the writings of the fathers, and you bear true witness.",
                "Search the writings of the fathers, and you will bear true witness.",
                "They are searching the writings of the fathers, and they bear true witness.",
            ],
            "Search the writings of the fathers, and bear true witness!",
            "Exactly! Both Scrutamini (deponent 2nd-pl. imperative) and perhibete (active 2nd-pl. imperative) are direct plural commands.",
            "Scrutamini is a deponent plural imperative (active meaning 'Search!'), paired with the active plural imperative perhibete ('bear!').",
        ),
        choose(
            "hl33_6",
            "Synthetic (John 5)",
            "Si patrem meum audiretis, vocem meam quoque crederetis.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "If you were listening to my father, you would also believe my voice.",
                "If you listen to my father, you will also believe my voice.",
                "When you listened to my father, you also believed my voice.",
                "If you shall have listened to my father, you will also believe my voice.",
            ],
            "If you were listening to my father, you would also believe my voice.",
            "Well done! Two imperfect subjunctives (audiretis ... crederetis) in a si-clause form a present contrary-to-fact condition ('were listening ... would believe').",
            "Imperfect subjunctives audiretis and crederetis express a present contrary-to-fact condition ('If you were ..., you would ...').",
        ),
        tiles(
            "hl33_7",
            "John 5:25 (recombined)",
            "Those who shall have heard the voice of the Son will live.",
            "Build the Latin sentence from the tiles:",
            ["vivent.", "Filii", "Qui", "audierint,", "vocem"],
            ["Qui", "vocem", "Filii", "audierint,", "vivent."],
            "Great! Future perfect audierint precedes future vivent, with genitive Filii modifying vocem.",
            "Start with Qui vocem Filii audierint, then close with the main future verb vivent.",
        ),
        tiles(
            "hl33_8",
            "Synthetic (John 5)",
            "Search the Scriptures, brothers, and believe the truth!",
            "Build the Latin sentence from the tiles:",
            ["credite!", "fratres,", "Scripturas,", "et", "Scrutamini", "veritati"],
            ["Scrutamini", "Scripturas,", "fratres,", "et", "veritati", "credite!"],
            "Correct! Deponent plural imperative Scrutamini pairs with active plural imperative credite (taking dative veritati).",
            "Begin with Scrutamini Scripturas, fratres, then add et veritati credite!",
        ),
        tiles(
            "hl33_9",
            "John 5:24 (recombined)",
            "He does not come into judgment, but has passed from death into life.",
            "Build the Latin sentence from the tiles:",
            ["vitam.", "judicium", "in", "transiit", "In", "non", "morte", "sed", "venit,", "a"],
            ["In", "judicium", "non", "venit,", "sed", "transiit", "a", "morte", "in", "vitam."],
            "Spot on! in + accusative (judicium, vitam) for motion into, and a + ablative (morte) for motion away from.",
            "Build In judicium non venit, then sed transiit a morte in vitam.",
        ),
    ],
    "34": [
        choose(
            "hl34_1",
            "John 6:11 (applied)",
            "Magister accepit panes et distribuit ___.",
            'Complete the Latin for "The teacher took the loaves and distributed them to those reclining":',
            ["discumbentibus", "discumbens", "discumbentes", "discumbentem"],
            "discumbentibus",
            "Correct! discumbentibus is the dative plural of the substantive present participle discumbens ('to those reclining').",
            "The indirect object after distribuit ('distributed to ...') requires the dative plural substantive participle discumbentibus.",
        ),
        choose(
            "hl34_2",
            "John 6:35 (applied)",
            "Qui panem vitæ accipit, non ___ umquam.",
            'Complete the Latin for "He who receives the bread of life will never hunger":',
            ["esuriet", "esurit", "esuriebat", "esurivit"],
            "esuriet",
            "Correct! 4th-conjugation esurio forms its future with -ie-: esuriet ('will hunger').",
            "4th-conjugation verbs form the 3rd-singular future in -iet (esuriet), not present esurit, imperfect esuriebat, or perfect esurivit.",
        ),
        choose(
            "hl34_3",
            "John 6:37 (applied)",
            "Eum qui ad domum meam venit, non ___ foras.",
            'Complete the Latin for "Him who comes to my house I will not cast outside":',
            ["ejiciam", "ejicio", "ejeci", "ejiciebam"],
            "ejiciam",
            "Correct! 3rd-conjugation -io verb ejicio forms the 1st-person singular future in -am: ejiciam ('I will cast out').",
            "3rd- and 4th-conjugation verbs form the 1st-singular future in -am (ejiciam), whereas ejicio is present, ejeci is perfect, and ejiciebam is imperfect.",
        ),
        choose(
            "hl34_4",
            "Synthetic (John 6)",
            "Puer dedit quinque panes et duos pisces esurientibus.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "The boy gave five loaves and two fish to those who were hungry.",
                "The hungry boy gave five loaves and two fish to them.",
                "The boy gave five loaves and two fish to the one who was hungry.",
                "The boy who was hungry will give five loaves and two fish.",
            ],
            "The boy gave five loaves and two fish to those who were hungry.",
            "Right! esurientibus is a dative plural substantive present participle ('to those who are/were hungry'), serving as the indirect object of dedit.",
            "esurientibus is dative plural ('to those hungering'), not nominative singular agreeing with puer nor dative singular.",
        ),
        choose(
            "hl34_5",
            "Synthetic (John 6)",
            "Qui aquam vivam bibit, non sitiet, neque in tenebris ambulabit.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "He who drinks living water will not thirst, nor will he walk in darkness.",
                "He who drank living water did not thirst, nor did he walk in darkness.",
                "He who drinks living water does not thirst, nor does he walk in darkness.",
                "He who will drink living water was not thirsting, nor was he walking in darkness.",
            ],
            "He who drinks living water will not thirst, nor will he walk in darkness.",
            "Exact! Notice both future systems side by side: 4th-conjugation sitiet (-iet) and 1st-conjugation ambulabit (-bit).",
            "Check the two future verbs: sitiet (4th conj. future, 'will thirst') and ambulabit (1st conj. future, 'will walk').",
        ),
        choose(
            "hl34_6",
            "Synthetic (John 6)",
            "Discipuli cum signum vidissent, panem discumbentibus dederunt.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "When the disciples had seen the sign, they gave bread to those reclining.",
                "When the disciples see the sign, they give bread to those reclining.",
                "Those reclining saw the sign and gave bread to the disciples.",
                "When the disciples had seen those reclining, they gave them a sign.",
            ],
            "When the disciples had seen the sign, they gave bread to those reclining.",
            "Well done! Nominative Discipuli is the subject of both cum vidissent (pluperfect subjunctive) and dederunt, while dative plural discumbentibus receives panem.",
            "Track the cases and tenses: Discipuli (nom.) is subject, signum (acc.) is object of pluperfect subjunctive vidissent, and discumbentibus (dat. pl.) is indirect object of dederunt.",
        ),
        tiles(
            "hl34_7",
            "John 6:35 (recombined)",
            "He who comes to me will never hunger nor thirst.",
            "Build the Latin sentence from the tiles:",
            ["umquam.", "ad", "non", "Qui", "sitiet", "venit", "me,", "esuriet", "neque"],
            ["Qui", "venit", "ad", "me,", "non", "esuriet", "neque", "sitiet", "umquam."],
            "Great! Both 4th-conjugation futures (esuriet, sitiet) take the -iet ending.",
            "Start with Qui venit ad me, then non esuriet neque sitiet umquam.",
        ),
        tiles(
            "hl34_8",
            "Synthetic (John 6)",
            "The teacher took the fish and gave them to those reclining.",
            "Build the Latin sentence from the tiles:",
            ["discumbentibus.", "pisces", "Magister", "dedit", "et", "accepit"],
            ["Magister", "accepit", "pisces", "et", "dedit", "discumbentibus."],
            "Excellent! Substantive dative plural participle discumbentibus stands cleanly for 'to those reclining'.",
            "Assemble Magister accepit pisces, then et dedit discumbentibus.",
        ),
        tiles(
            "hl34_9",
            "John 6:37 (recombined)",
            "I will not cast out the one who believes in me.",
            "Build the Latin sentence from the tiles:",
            ["foras.", "in", "ejiciam", "Credentem", "non", "me"],
            ["Credentem", "in", "me", "non", "ejiciam", "foras."],
            "Spot on! Accusative singular substantive participle Credentem ('the one believing') is the direct object of future ejiciam.",
            "Place the object phrase Credentem in me first, then non ejiciam foras.",
        ),
    ],
    "35": [
        choose(
            "hl35_1",
            "John 6:53 (applied)",
            "Pater dedit filiis suis panem et pisces ad ___.",
            'Complete the Latin for "The father gave his sons bread and fish to eat":',
            ["manducandum", "manducare", "manducavit", "manducans"],
            "manducandum",
            "Correct! ad + accusative gerund (ad manducandum) is Latin's standard idiom for expressing purpose ('to eat / for eating').",
            "After ad expressing purpose ('to eat'), Latin uses the accusative gerund in -ndum (manducandum), not an infinitive, finite verb, or participle.",
        ),
        choose(
            "hl35_2",
            "John 6:44 (applied)",
            "Nemo ad veritatem venire potest, nisi Pater eum ___.",
            'Complete the Latin for "No one can come to the truth unless the Father shall have drawn him":',
            ["traxerit", "trahit", "trahebat", "trahere"],
            "traxerit",
            "Correct! traxerit is the 3rd-singular future perfect of traho, trahere, traxi, marking the prior condition in the nisi-clause.",
            "Use the future perfect traxerit (perfect stem trax- + -erit) for 'shall have drawn', not present trahit, imperfect trahebat, or infinitive trahere.",
        ),
        choose(
            "hl35_3",
            "John 6:64 (applied)",
            "Spiritus est qui vivificat; caro autem nihil ___.",
            'Complete the Latin for "It is the Spirit who gives life; the flesh, however, profits nothing":',
            ["prodest", "prodesse", "profuit", "proderit"],
            "prodest",
            "Correct! prosum, prodesse inserts -d- before forms of sum beginning with e-: 3rd-singular present is prodest ('profits / benefits').",
            "For present tense 'profits', use prodest (prodesse is infinitive, profuit is perfect, proderit is future).",
        ),
        choose(
            "hl35_4",
            "Synthetic (John 6)",
            "Numquid et vos, fratres, ad civitatem vultis abire?",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Surely you do not also wish to go away to the city, brothers?",
                "Why do you also wish to go away to the city, brothers?",
                "You also wish to go away to the city, brothers.",
                "Do not go away to the city, brothers!",
            ],
            "Surely you do not also wish to go away to the city, brothers?",
            "Right! Numquid introduces a yes/no question expecting the answer 'No' ('Surely ... not?').",
            "Spot the opening interrogative particle Numquid: it signals a question expecting a negative answer ('Surely you do not ...?').",
        ),
        choose(
            "hl35_5",
            "Synthetic (John 6)",
            "Venerunt discipuli in templum ad audiendum verba vitæ.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "The disciples came into the temple to hear the words of life.",
                "The disciples came into the temple while hearing the words of life.",
                "The disciples came into the temple after they had heard the words of life.",
                "The disciples came into the temple because they heard the words of life.",
            ],
            "The disciples came into the temple to hear the words of life.",
            "Well done! ad audiendum (ad + accusative gerund) expresses purpose ('in order to hear / to hear'), taking verba vitæ as its object.",
            "ad + accusative gerund (ad audiendum) always expresses purpose ('to hear / for hearing'), not time or cause.",
        ),
        choose(
            "hl35_6",
            "Synthetic (John 6)",
            "Qui panem vivum manducat, non morietur, sed resuscitabitur in novissimo die.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "He who eats the living bread will not die, but will be raised up on the last day.",
                "He who ate the living bread did not die, but was raised up on the last day.",
                "He who eats the living bread does not die, but raises up others on the last day.",
                "He who will eat the living bread will not die, but will raise himself up on the last day.",
            ],
            "He who eats the living bread will not die, but will be raised up on the last day.",
            "Exact! manducat is present, morietur is deponent future ('will die'), and resuscitabitur is future passive ('will be raised up').",
            "Check the tenses and voice: manducat (pres.), morietur (fut. deponent, 'will die'), and resuscitabitur (fut. pass., 'will be raised up').",
        ),
        tiles(
            "hl35_7",
            "John 6:68 (recombined)",
            "Surely you do not also wish to go away?",
            "Build the Latin sentence from the tiles:",
            ["abire?", "vos", "Numquid", "vultis", "et"],
            ["Numquid", "et", "vos", "vultis", "abire?"],
            "Spot on! Numquid opens the question expecting 'No', followed by et vos vultis abire?",
            "Begin with Numquid et vos, then add vultis abire?",
        ),
        tiles(
            "hl35_8",
            "Synthetic (John 6)",
            "The father gave us bread to eat.",
            "Build the Latin sentence from the tiles:",
            ["manducandum.", "panem", "Pater", "ad", "nobis", "dedit"],
            ["Pater", "dedit", "nobis", "panem", "ad", "manducandum."],
            "Great! ad manducandum (ad + accusative gerund) expresses the purpose 'to eat'.",
            "Order Pater dedit nobis panem, then add the purpose phrase ad manducandum.",
        ),
        tiles(
            "hl35_9",
            "John 6:69 (recombined)",
            "Lord, to whom shall we go? You have the words of eternal life.",
            "Build the Latin sentence from the tiles:",
            ["habes.", "quem", "vitæ", "Domine,", "ibimus?", "æternæ", "ad", "Verba"],
            ["Domine,", "ad", "quem", "ibimus?", "Verba", "vitæ", "æternæ", "habes."],
            "Excellent! ad quem ibimus? (future of eo) followed by Verba vitæ æternæ habes.",
            "First build Domine, ad quem ibimus?, then Verba vitæ æternæ habes.",
        ),
    ],
    "36": [
        choose(
            "hl36_1",
            "John 7:14 (applied)",
            "Die festo ___, ascendit magister in templum et docebat.",
            'Complete the Latin for "When the feast day was halfway through, the teacher went up into the temple and was teaching":',
            ["mediante", "medians", "mediantem", "mediantes"],
            "mediante",
            "Correct! Die festo mediante is an ablative absolute: noun (die festo) + present participle (mediante), both in the ablative singular.",
            "In an ablative absolute with ablative singular die festo, the participle must also be ablative singular: mediante (-e).",
        ),
        choose(
            "hl36_2",
            "John 7:17 (applied)",
            "Cognoscet de doctrina, utrum ex Deo ___, an homo a seipso loquatur.",
            'Complete the Latin for "He will know concerning the teaching, whether it is from God or a man speaks from himself":',
            ["sit", "est", "erat", "erit"],
            "sit",
            "Correct! Indirect questions (utrum ... an) require the subjunctive in Latin: present subjunctive sit pairs with loquatur.",
            "An indirect question introduced by utrum ... an takes the subjunctive (sit), not indicative est, erat, or erit.",
        ),
        choose(
            "hl36_3",
            "John 7:15 (applied)",
            "Quomodo hic puer litteras scit, cum eas numquam ___?",
            'Complete the Latin for "How does this boy know letters, although he has never learned them?":',
            ["didicerit", "discit", "discebat", "discet"],
            "didicerit",
            "Correct! cum ('although') + perfect subjunctive didicerit (from disco, discere, didici) expresses a prior concessive fact under primary sequence (scit).",
            "After concessive cum under present scit, a completed past action ('has learned') takes the perfect subjunctive didicerit.",
        ),
        choose(
            "hl36_4",
            "Synthetic (John 7)",
            "Magistro in templo docente, turba verba doctrinæ audiebat.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "While the teacher was teaching in the temple, the crowd was hearing the words of his teaching.",
                "After the teacher had taught in the temple, the crowd heard the words of his teaching.",
                "The teacher who was teaching in the temple heard the words of the crowd.",
                "Before the teacher teaches in the temple, the crowd will hear the words of his teaching.",
            ],
            "While the teacher was teaching in the temple, the crowd was hearing the words of his teaching.",
            "Right! The ablative absolute Magistro ... docente uses a present participle to express an action going on at the same time as audiebat.",
            "Magistro in templo docente is an ablative absolute with a present participle ('While the teacher was teaching'), setting the simultaneous background for audiebat.",
        ),
        choose(
            "hl36_5",
            "Synthetic (John 7)",
            "Interrogaverunt judices utrum testis verax esset, an falsum loqueretur.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "The judges asked whether the witness was truthful or was speaking falsehood.",
                "The judges asked why the witness was truthful and was not speaking falsehood.",
                "The judges asked that the truthful witness not speak falsehood.",
                "The judges asked when the witness would be truthful or would speak falsehood.",
            ],
            "The judges asked whether the witness was truthful or was speaking falsehood.",
            "Exactly! utrum ... an introduces a double indirect question with imperfect subjunctives esset and loqueretur under past Interrogaverunt.",
            "utrum ... an means 'whether ... or' in a double indirect question, with imperfect subjunctives esset and loqueretur.",
        ),
        choose(
            "hl36_6",
            "Synthetic (John 7)",
            "Verbis magistri auditis, discipuli justum judicium judicaverunt.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "When the teacher's words had been heard, the disciples judged a just judgment.",
                "While the teacher was hearing the words, the disciples judged a just judgment.",
                "Because the disciples had not heard the teacher's words, they judged a just judgment.",
                "The teacher heard the words and judged a just judgment for the disciples.",
            ],
            "When the teacher's words had been heard, the disciples judged a just judgment.",
            "Well done! Verbis magistri auditis is an ablative absolute with a perfect passive participle ('with the teacher's words having been heard').",
            "Verbis ... auditis (ablative plural noun + perfect passive participle) is an ablative absolute expressing an action completed before judicaverunt.",
        ),
        tiles(
            "hl36_7",
            "John 7:14 (recombined)",
            "When the feast day was halfway through, Jesus went up into the temple.",
            "Build the Latin sentence from the tiles:",
            ["templum.", "ascendit", "Die", "in", "mediante,", "Jesus", "festo"],
            ["Die", "festo", "mediante,", "ascendit", "Jesus", "in", "templum."],
            "Spot on! Ablative absolute Die festo mediante opens the sentence, followed by ascendit Jesus in templum.",
            "Put the ablative absolute first (Die festo mediante,), then the main clause (ascendit Jesus in templum.).",
        ),
        tiles(
            "hl36_8",
            "John 7:17 (recombined)",
            "He will know whether the teaching is from God or from men.",
            "Build the Latin sentence from the tiles:",
            ["hominibus.", "ex", "doctrina", "an", "Cognoscet", "sit,", "Deo", "utrum", "ex"],
            ["Cognoscet", "utrum", "doctrina", "ex", "Deo", "sit,", "an", "ex", "hominibus."],
            "Great! Double indirect question utrum ... an with subjunctive sit.",
            "Start with Cognoscet utrum doctrina ex Deo sit, and finish with an ex hominibus.",
        ),
        tiles(
            "hl36_9",
            "John 7:24 (recombined)",
            "Do not judge according to appearance, but judge a just judgment.",
            "Build the Latin sentence from the tiles:",
            ["judicate.", "secundum", "justum", "Nolite", "sed", "judicium", "faciem,", "judicare"],
            ["Nolite", "judicare", "secundum", "faciem,", "sed", "justum", "judicium", "judicate."],
            "Excellent! Negative plural command Nolite + infinitive contrasts with positive plural imperative judicate.",
            "Build Nolite judicare secundum faciem, then sed justum judicium judicate.",
        ),
    ],
    "37": [
        choose(
            "hl37_1",
            "John 7:37 (applied)",
            "Si quis sitit, ___ ad fontem et aquam vivam bibat.",
            'Complete the Latin for "If anyone thirsts, let him come to the spring and drink living water":',
            ["veniat", "venit", "veniebat", "veniet"],
            "veniat",
            "Correct! veniat is a 3rd-person singular jussive subjunctive ('let him come'), parallel with bibat ('and let him drink').",
            "A 3rd-person command ('let him come') uses the present subjunctive veniat (jussive subjunctive), not indicative venit, veniebat, or veniet.",
        ),
        choose(
            "hl37_2",
            "John 8:7 (applied)",
            "Cum discipuli ___ interrogantes magistrum, ille respondit eis.",
            'Complete the Latin for "When the disciples kept on questioning the teacher, he answered them":',
            ["perseverarent", "perseverant", "perseveraverunt", "perseverabunt"],
            "perseverarent",
            "Correct! cum + imperfect subjunctive (perseverarent) describes an ongoing past action still in progress when the main verb (respondit) occurred.",
            "For an ongoing past action after narrative cum, Latin uses the imperfect subjunctive perseverarent (infinitive perseverare + -nt).",
        ),
        choose(
            "hl37_3",
            "John 8:7 (applied)",
            "Qui sine peccato est vestrum, primus lapidem ___.",
            'Complete the Latin for "He among you who is without sin, let him be the first to cast a stone":',
            ["mittat", "mittit", "misit", "mittet"],
            "mittat",
            "Correct! 3rd-conjugation mitto forms its 3rd-singular present subjunctive in -at: jussive mittat ('let him cast').",
            "To express 'let him cast', use the 3rd-singular jussive subjunctive mittat (mittit is present indicative, misit is perfect, mittet is future).",
        ),
        choose(
            "hl37_4",
            "Synthetic (John 7-8)",
            "Qui aures habet ad audiendum, audiat verbum et veniat ad me.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "He who has ears to hear, let him hear the word and come to me.",
                "He who has ears to hear hears the word and comes to me.",
                "He who has ears to hear heard the word and came to me.",
                "He who has ears to hear will hear the word and will come to me.",
            ],
            "He who has ears to hear, let him hear the word and come to me.",
            "Right! Independent 3rd-singular present subjunctives audiat and veniat are jussive ('let him hear ... and come').",
            "Spot the -a- subjunctive vowel in audiat and veniat: independent 3rd-person present subjunctives express a jussive command ('let him ...').",
        ),
        choose(
            "hl37_5",
            "Synthetic (John 8)",
            "Cum turba in templo clamaret, ministri non condemnaverunt hominem.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "While the crowd was shouting in the temple, the attendants did not condemn the man.",
                "After the crowd had shouted in the temple, the attendants did not condemn the man.",
                "When the crowd shouts in the temple, the attendants will not condemn the man.",
                "Let the crowd shout in the temple, so that the attendants do not condemn the man.",
            ],
            "While the crowd was shouting in the temple, the attendants did not condemn the man.",
            "Exact! cum + imperfect subjunctive (clamaret) marks an ongoing past action ('while the crowd was shouting') paired with perfect condemnaverunt.",
            "cum clamaret is imperfect subjunctive (ongoing past action, 'while ... was shouting'), not pluperfect ('after ... had shouted') or jussive.",
        ),
        choose(
            "hl37_6",
            "John 8:10-11 (applied)",
            "Nemo te condemnavit; nec ego te condemnabo.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "No one has condemned you; neither will I condemn you.",
                "No one condemns you; neither do I condemn you.",
                "No one will condemn you; neither did I condemn you.",
                "Let no one condemn you; neither let me condemn you.",
            ],
            "No one has condemned you; neither will I condemn you.",
            "Well done! Perfect indicative condemnavit ('has condemned') contrasts with 1st-conjugation future condemnabo ('will condemn').",
            "Check the two endings on condemno: -avit is perfect ('has condemned') and -abo is 1st-conjugation future ('will condemn').",
        ),
        tiles(
            "hl37_7",
            "John 7:37 (recombined)",
            "If anyone thirsts, let him come to me and drink.",
            "Build the Latin sentence from the tiles:",
            ["bibat.", "me", "quis", "veniat", "Si", "et", "sitit,", "ad"],
            ["Si", "quis", "sitit,", "veniat", "ad", "me", "et", "bibat."],
            "Spot on! Condition Si quis sitit followed by two jussive subjunctives: veniat ad me et bibat.",
            "Start with Si quis sitit, then assemble the jussive clause veniat ad me et bibat.",
        ),
        tiles(
            "hl37_8",
            "John 7:38 (recombined)",
            "Rivers of living water will flow from him.",
            "Build the Latin sentence from the tiles:",
            ["fluent.", "vivæ", "eo", "Flumina", "de", "aquæ"],
            ["Flumina", "aquæ", "vivæ", "de", "eo", "fluent."],
            "Great! 3rd-conjugation future fluent ('will flow') agrees with neuter plural subject Flumina.",
            "Group the subject phrase Flumina aquæ vivæ, then add de eo fluent.",
        ),
        tiles(
            "hl37_9",
            "Synthetic (John 8)",
            "While they kept on questioning him, no one cast a stone.",
            "Build the Latin sentence from the tiles:",
            ["misit.", "eum,", "Cum", "lapidem", "interrogantes", "nemo", "perseverarent"],
            ["Cum", "perseverarent", "interrogantes", "eum,", "nemo", "lapidem", "misit."],
            "Excellent! cum + imperfect subjunctive perseverarent sets the ongoing background before nemo lapidem misit.",
            "Open with Cum perseverarent interrogantes eum, then finish with nemo lapidem misit.",
        ),
    ],
    "38": [
        choose(
            "hl38_1",
            "John 8:58 (applied)",
            "Antequam sol ___, servi jam in agro laborabant.",
            'Complete the Latin for "Before the sun arose, the servants were already working in the field":',
            ["surgeret", "surgit", "surrexit", "surget"],
            "surgeret",
            "Correct! In past narrative, antequam ('before') takes the imperfect subjunctive: surgeret (infinitive surgere + -t).",
            "Temporal antequam in past narrative takes the imperfect subjunctive surgeret, not indicative surgit, surrexit, or surget.",
        ),
        choose(
            "hl38_2",
            "John 8:31 (applied)",
            "Si vos in sermone meo ___, vere discipuli mei eritis.",
            'Complete the Latin for "If you shall have abided in my word, you will truly be my disciples":',
            ["manseritis", "manetis", "manebatis", "manere"],
            "manseritis",
            "Correct! In a future more vivid condition, Latin uses the future perfect manseritis in the si-clause before future eritis.",
            "For the prior future condition ('shall have abided') paired with eritis, use the future perfect manseritis (perfect stem mans- + -eritis).",
        ),
        choose(
            "hl38_3",
            "John 8:12 (applied)",
            "Qui magistrum ___, non ambulat in tenebris, sed habebit lumen vitæ.",
            'Complete the Latin for "He who follows the teacher does not walk in darkness, but will have the light of life":',
            ["sequitur", "sequi", "secutus", "sequebatur"],
            "sequitur",
            "Correct! sequor, sequi is a 3rd-conjugation deponent verb; 3rd-singular present is sequitur ('follows').",
            "Use the 3rd-singular present deponent sequitur ('follows'); sequi is infinitive, secutus is participle, and sequebatur is imperfect.",
        ),
        choose(
            "hl38_4",
            "Synthetic (John 8)",
            "Antequam discipuli ex templo abirent, magister sermonem de veritate dixit.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Before the disciples departed from the temple, the teacher spoke a discourse about truth.",
                "After the disciples departed from the temple, the teacher spoke a discourse about truth.",
                "While the disciples were departing from the temple, the teacher spoke a discourse about truth.",
                "Because the disciples departed from the temple, the teacher spoke a discourse about truth.",
            ],
            "Before the disciples departed from the temple, the teacher spoke a discourse about truth.",
            "Right! antequam ('before') + imperfect subjunctive abirent places the departure after the teacher's discourse (dixit).",
            "antequam means 'before' (taking subjunctive abirent), not 'after', 'while', or 'because'.",
        ),
        choose(
            "hl38_5",
            "Synthetic (John 8)",
            "Si veritas servos liberaverit, vere liberi erunt.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "If the truth shall have set the servants free, they will truly be free.",
                "If the truth were setting the servants free, they would truly be free.",
                "Because the truth has set the servants free, they are truly free.",
                "When the truth had set the servants free, they were truly free.",
            ],
            "If the truth shall have set the servants free, they will truly be free.",
            "Exact! Future perfect liberaverit in the si-clause pairs with future erunt in a future more vivid condition.",
            "Notice the future more vivid pair: si + future perfect liberaverit ('shall have set free') with future erunt ('will be').",
        ),
        choose(
            "hl38_6",
            "Synthetic (John 8)",
            "Servus qui sermonem domini servaverit, mortem non videbit.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "The servant who shall have kept his master's word will not see death.",
                "The servant who kept his master's word did not see death.",
                "The servant who is keeping his master's word does not see death.",
                "Let the servant who keeps his master's word not see death.",
            ],
            "The servant who shall have kept his master's word will not see death.",
            "Well done! Future perfect servaverit marks the prior action before 2nd-conjugation future videbit ('will see').",
            "servaverit is future perfect ('shall have kept') and videbit is future indicative ('will see').",
        ),
        tiles(
            "hl38_7",
            "John 8:58 (recombined)",
            "Before Abraham came to be, I am.",
            "Build the Latin sentence from the tiles:",
            ["sum.", "Abraham", "Antequam", "ego", "fieret,"],
            ["Antequam", "Abraham", "fieret,", "ego", "sum."],
            "Spot on! antequam + imperfect subjunctive fieret (from fio, fieri) contrasts sharply with present indicative ego sum.",
            "Open with the temporal clause Antequam Abraham fieret, then close with ego sum.",
        ),
        tiles(
            "hl38_8",
            "John 8:32 (recombined)",
            "You will know the truth, and the truth will set you free.",
            "Build the Latin sentence from the tiles:",
            ["vos.", "et", "veritatem,", "liberabit", "Cognoscetis", "veritas"],
            ["Cognoscetis", "veritatem,", "et", "veritas", "liberabit", "vos."],
            "Great! Notice both future systems: 3rd-conjugation cognoscetis (-etis) and 1st-conjugation liberabit (-bit).",
            "Build Cognoscetis veritatem, then et veritas liberabit vos.",
        ),
        tiles(
            "hl38_9",
            "John 8:12 (recombined)",
            "He who follows me will have the light of life.",
            "Build the Latin sentence from the tiles:",
            ["vitæ.", "me,", "lumen", "Qui", "habebit", "sequitur"],
            ["Qui", "sequitur", "me,", "habebit", "lumen", "vitæ."],
            "Excellent! Deponent sequitur takes accusative me, followed by 2nd-conjugation future habebit lumen vitæ.",
            "Start with Qui sequitur me, then add habebit lumen vitæ.",
        ),
    ],
    "39": [
        choose(
            "hl39_1",
            "John 9:25 (applied)",
            "Unum scio: quia cæcus cum ___, modo video.",
            'Complete the Latin for "One thing I know: that though I was blind, now I see":',
            ["essem", "sum", "eram", "ero"],
            "essem",
            "Correct! Concessive cum ('though / although') takes the subjunctive: imperfect subjunctive essem ('though I was').",
            "Concessive cum ('though') requires the subjunctive essem (esse + -m), not indicative sum, eram, or ero.",
        ),
        choose(
            "hl39_2",
            "John 9:39 (applied)",
            "Venit lux in mundum, ut qui non vident ___.",
            'Complete the Latin for "The light came into the world, so that those who do not see may see":',
            ["videant", "vident", "videbant", "videre"],
            "videant",
            "Correct! ut + present subjunctive (videant) expresses purpose ('so that they may see').",
            "A purpose clause with ut ('so that ... may') requires the subjunctive videant, not indicative vident/videbant or infinitive videre.",
        ),
        choose(
            "hl39_3",
            "John 9:2 (applied)",
            "Quis peccavit, hic aut parentes ejus, ut cæcus ___?",
            'Complete the Latin for "Who sinned, this man or his parents, that he should be born blind?":',
            ["nasceretur", "nascitur", "natus", "nasci"],
            "nasceretur",
            "Correct! Deponent nascor, nasci forms its 3rd-singular imperfect subjunctive as nasceretur in the ut-clause after past peccavit.",
            "In a secondary-sequence ut-clause after peccavit, use the imperfect subjunctive nasceretur (not present nascitur, participle natus, or infinitive nasci).",
        ),
        choose(
            "hl39_4",
            "Synthetic (John 9)",
            "Pauper cum esset, panem suum cum fratribus divisit.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Although he was poor, he shared his bread with his brothers.",
                "Because he is poor, he shares his bread with his brothers.",
                "Before he became poor, he shared his bread with his brothers.",
                "So that he might not be poor, he shared his bread with his brothers.",
            ],
            "Although he was poor, he shared his bread with his brothers.",
            "Right! The contrast between Pauper and panem suum divisit marks cum esset as concessive ('Although he was poor'). Notice also the second cum + ablative (cum fratribus = 'with his brothers').",
            "Pauper cum esset contrasts with divisit: concessive cum + imperfect subjunctive means 'Although he was poor'.",
        ),
        choose(
            "hl39_5",
            "John 9:4 (applied)",
            "Nos oportet operari opera lucis, donec dies est.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "We must work the works of light while it is day.",
                "We worked the works of light after day had passed.",
                "We ought to be worked by the works of light until day comes.",
                "Let us work the works of light before it is day.",
            ],
            "We must work the works of light while it is day.",
            "Exact! Impersonal oportet takes accusative subject Nos + deponent infinitive operari ('We must work'), and donec dies est means 'while it is day'.",
            "oportet + accusative + infinitive means 'it is necessary for X to ...' ('We must work'), and donec with present est means 'while'.",
        ),
        choose(
            "hl39_6",
            "Synthetic (John 9)",
            "Homo ille procidens adoravit eum, ut opera Dei in se manifestarentur.",
            "Choose the accurate translation of this Latin sentence:",
            [
                "Falling down, that man worshiped him, so that the works of God might be manifested in him.",
                "That man fell down and worshiped him, although the works of God were manifested in him.",
                "When that man had fallen down, he worshiped him before the works of God were manifested.",
                "That man falls down and worships him, because the works of God are manifested in him.",
            ],
            "Falling down, that man worshiped him, so that the works of God might be manifested in him.",
            "Well done! Present participle procidens ('falling down') pairs with adoravit, and ut + imperfect passive subjunctive manifestarentur expresses purpose ('so that ... might be manifested').",
            "ut + imperfect passive subjunctive manifestarentur expresses purpose ('so that ... might be manifested'), not concession, time, or cause.",
        ),
        tiles(
            "hl39_7",
            "John 9:25 (recombined)",
            "Though I was blind, now I see.",
            "Build the Latin sentence from the tiles:",
            ["video.", "cum", "modo", "Cæcus", "essem,"],
            ["Cæcus", "cum", "essem,", "modo", "video."],
            "Spot on! Concessive cum essem ('though I was') with fronted predicate Cæcus, contrasting with modo video.",
            "Front Cæcus before cum essem, then close with modo video.",
        ),
        tiles(
            "hl39_8",
            "John 9:4 (recombined)",
            "We must work while it is day.",
            "Build the Latin sentence from the tiles:",
            ["est.", "operari", "dies", "Nos", "donec", "oportet"],
            ["Nos", "oportet", "operari", "donec", "dies", "est."],
            "Great! Accusative Nos + impersonal oportet + deponent infinitive operari, followed by donec dies est.",
            "Build Nos oportet operari first, then add donec dies est.",
        ),
        tiles(
            "hl39_9",
            "John 9:39 (recombined)",
            "I came into the world so that those who do not see may see.",
            "Build the Latin sentence from the tiles:",
            ["videant.", "mundum", "non", "In", "ut", "vident", "veni", "qui"],
            ["In", "mundum", "veni", "ut", "qui", "non", "vident", "videant."],
            "Excellent! Purpose clause ut ... videant (present subjunctive) paired with indicative relative clause qui non vident.",
            "Start with In mundum veni, then build the purpose clause ut qui non vident videant.",
        ),
    ],
    "40": [
        choose(
            "hl40_1",
            "1 John 3:2",
            "Scimus quoniam cum ___, similes ei erimus: quoniam videbimus eum sicuti est.",
            'Complete this unseen verse from 1 John for "We know that when he shall have appeared, we shall be like him":',
            ["apparuerit", "apparet", "apparuit", "apparebat"],
            "apparuerit",
            "Correct! Future perfect apparuerit marks the prior future event before the main future verbs erimus and videbimus.",
            "Before future erimus ('we shall be'), Latin uses the future perfect apparuerit ('when he shall have appeared'), not present apparet, perfect apparuit, or imperfect apparebat.",
        ),
        choose(
            "hl40_2",
            "1 John 3:5",
            "Et scitis quia ille apparuit ut peccata nostra ___.",
            'Complete this unseen verse from 1 John for "And you know that he appeared in order that he might take away our sins":',
            ["tolleret", "tollit", "sustulit", "tollet"],
            "tolleret",
            "Correct! After past apparuit, the ut purpose clause takes the imperfect subjunctive tolleret (infinitive tollere + -t).",
            "A purpose clause with ut after past apparuit requires the imperfect subjunctive tolleret, not indicative tollit, sustulit, or tollet.",
        ),
        choose(
            "hl40_3",
            "1 John 3:1",
            "Videte qualem caritatem dedit nobis Pater, ut filii Dei nominemur et simus.",
            "Read this unseen verse from 1 John and choose the accurate translation:",
            [
                "See what kind of love the Father has given us, that we should be called and should be children of God.",
                "See what kind of love the Father will give us, because we are called and are children of God.",
                "You saw what kind of love the Father had given us, before we were called children of God.",
                "See what kind of love the Father gave us, although we are not called children of God.",
            ],
            "See what kind of love the Father has given us, that we should be called and should be children of God.",
            "Right! Plural imperative Videte opens the verse, and ut + present subjunctives nominemur (passive) and simus express the purpose/result ('that we should be called and should be').",
            "Watch Videte (plural imperative), dedit (perfect, 'has given'), and ut nominemur et simus (present subjunctive purpose/result clause).",
        ),
        choose(
            "hl40_4",
            "1 John 3:7",
            "Filioli, nemo vos seducat. Qui facit justitiam, justus est.",
            "Read this unseen verse from 1 John and choose the accurate translation:",
            [
                "Little children, let no one deceive you. He who does righteousness is righteous.",
                "Little children, no one deceives you. He who does righteousness is righteous.",
                "Little children, no one has deceived you. He who did righteousness was righteous.",
                "Little children, no one will deceive you. He who will do righteousness will be righteous.",
            ],
            "Little children, let no one deceive you. He who does righteousness is righteous.",
            "Exact! seducat is a 3rd-person singular jussive subjunctive ('let no one deceive you'), followed by present indicative facit and est.",
            "Spot the subjunctive -a- in seducat (from seduco, 3rd conj.): nemo vos seducat is jussive ('let no one deceive you').",
        ),
        choose(
            "hl40_5",
            "1 John 3:15",
            "Et scitis quoniam omnis homicida non habet vitam æternam in semetipso manentem.",
            "Read this unseen verse from 1 John and choose the accurate translation:",
            [
                "And you know that no murderer has eternal life abiding in himself.",
                "And you know that every murderer had eternal life after abiding in himself.",
                "And you knew that no murderer will have eternal life to abide in himself.",
                "And you know that every murderer abides in himself without eternal life.",
            ],
            "And you know that no murderer has eternal life abiding in himself.",
            "Well done! Accusative present participle manentem agrees with vitam æternam ('eternal life abiding in himself'), and omnis ... non means 'no ...'.",
            "Note scitis (present, 'you know'), habet (present, 'has'), and the accusative present participle manentem modifying vitam æternam ('abiding').",
        ),
        tiles(
            "hl40_6",
            "John 5:6-8 (review)",
            "When Jesus had seen him lying there, he said to him: Arise!",
            "Build the Latin sentence from the tiles:",
            ["Surge!", "Jesus", "eum", "Cum", "ei:", "vidisset", "dixit", "jacentem,"],
            ["Cum", "vidisset", "eum", "Jesus", "jacentem,", "dixit", "ei:", "Surge!"],
            "Great! cum + pluperfect subjunctive vidisset with participle jacentem, followed by dixit ei: Surge!",
            "Open with Cum vidisset eum Jesus jacentem, then add dixit ei: Surge!",
        ),
        tiles(
            "hl40_7",
            "John 5:25, 39 (review)",
            "Search the Scriptures, and those who shall have heard will live.",
            "Build the Latin sentence from the tiles:",
            ["vivent.", "et", "Scripturas,", "audierint,", "Scrutamini", "qui"],
            ["Scrutamini", "Scripturas,", "et", "qui", "audierint,", "vivent."],
            "Spot on! Deponent plural imperative Scrutamini paired with future perfect audierint and future vivent.",
            "Start with Scrutamini Scripturas, then add et qui audierint, vivent.",
        ),
        tiles(
            "hl40_8",
            "John 6:11, 35 (review)",
            "He who comes to me will not hunger, and I will give bread to those reclining.",
            "Build the Latin sentence from the tiles:",
            ["dabo.", "me,", "esuriet,", "Qui", "discumbentibus", "et", "ad", "panem", "non", "venit"],
            ["Qui", "venit", "ad", "me,", "non", "esuriet,", "et", "panem", "discumbentibus", "dabo."],
            "Excellent! 4th-conjugation future esuriet, substantive dative participle discumbentibus, and 1st-conjugation future dabo.",
            "Build Qui venit ad me, non esuriet, then et panem discumbentibus dabo.",
        ),
        tiles(
            "hl40_9",
            "John 6:53, 68 (review)",
            "Surely this man cannot give us bread to eat?",
            "Build the Latin sentence from the tiles:",
            ["manducandum?", "hic", "dare", "Numquid", "ad", "panem", "potest", "nobis"],
            ["Numquid", "potest", "hic", "nobis", "panem", "dare", "ad", "manducandum?"],
            "Well done! Numquid expects 'No', and ad manducandum (ad + gerund) expresses purpose ('to eat').",
            "Begin with Numquid potest hic nobis, then add panem dare ad manducandum?",
        ),
        tiles(
            "hl40_10",
            "John 7:14, 17 (review)",
            "While the teacher was speaking, they asked whether the teaching was from God or from men.",
            "Build the Latin sentence from the tiles:",
            ["hominibus.", "doctrina", "Magistro", "ex", "an", "esset", "loquente,", "Deo", "interrogaverunt", "utrum", "ex"],
            ["Magistro", "loquente,", "interrogaverunt", "utrum", "doctrina", "ex", "Deo", "esset", "an", "ex", "hominibus."],
            "Brilliant! Ablative absolute Magistro loquente + double indirect question utrum ... an with imperfect subjunctive esset.",
            "Start with the ablative absolute Magistro loquente, then interrogaverunt utrum doctrina ex Deo esset an ex hominibus.",
        ),
        tiles(
            "hl40_11",
            "John 7:37, 8:58 (review)",
            "Before the night comes, let him who thirsts come and drink.",
            "Build the Latin sentence from the tiles:",
            ["bibat.", "sitit", "nox", "Antequam", "veniat", "et", "veniat,", "qui"],
            ["Antequam", "nox", "veniat,", "qui", "sitit", "veniat", "et", "bibat."],
            "Superb! antequam + present subjunctive veniat (anticipatory), followed by jussive subjunctives veniat et bibat.",
            "Build Antequam nox veniat, then qui sitit veniat et bibat.",
        ),
        tiles(
            "hl40_12",
            "John 9:3, 25 (review)",
            "Though I was blind, now I see, so that the works of God may be manifested.",
            "Build the Latin sentence from the tiles:",
            ["Dei.", "essem,", "manifestentur", "Cæcus", "modo", "ut", "cum", "opera", "video,"],
            ["Cæcus", "cum", "essem,", "modo", "video,", "ut", "manifestentur", "opera", "Dei."],
            "Masterful! Concessive cum essem ('though I was blind') + purpose clause ut manifestentur opera Dei — John 5–9 mastered!",
            "Open with Cæcus cum essem, modo video, then close with ut manifestentur opera Dei.",
        ),
    ],
}


FORBIDDEN_PROMPT_PATTERNS = [
    r"\bwhat\s+(case|tense|mood|voice|person|number|form|grammatical|conjugation|declension)\b",
    r"\bclassify\b",
    r"\bidentify\b",
    r"\bwhich\s+(case|tense|mood|voice|form|grammatical)\b",
    r"\((pluperfect|imperfect|subjunctive|indicative|gerund|ablative|dative|accusative|nominative|genitive|jussive|deponent|future\s+perfect|imperative|participle)",
]


def validate(batch):
    seen_ids = set()
    errors = []
    counts = {}

    for lesson_num in range(32, 41):
        key = str(lesson_num)
        if key not in batch:
            errors.append(f"Missing lesson {key}")
            continue
        exs = batch[key]
        n_choose = sum(1 for e in exs if e["kind"] == "choose")
        n_tiles = sum(1 for e in exs if e["kind"] == "tiles")
        counts[key] = (len(exs), n_choose, n_tiles)

        if lesson_num < 40:
            if not (8 <= len(exs) <= 10):
                errors.append(f"Lesson {key}: total {len(exs)} not in 8..10")
            if not (5 <= n_choose <= 6):
                errors.append(f"Lesson {key}: choose {n_choose} not in 5..6")
            if not (3 <= n_tiles <= 4):
                errors.append(f"Lesson {key}: tiles {n_tiles} not in 3..4")
        else:
            if len(exs) != 12 or n_choose != 5 or n_tiles != 7:
                errors.append(
                    f"Lesson 40: expected 12 (5 choose + 7 tiles), got {len(exs)} ({n_choose} + {n_tiles})"
                )

        for idx, ex in enumerate(exs, 1):
            ex_id = ex["id"]
            expected_id = f"hl{key}_{idx}"
            if ex_id != expected_id:
                errors.append(f"{ex_id}: expected {expected_id}")
            if ex_id in seen_ids:
                errors.append(f"Duplicate ID: {ex_id}")
            seen_ids.add(ex_id)

            prompt_low = ex["prompt"].lower()
            for pat in FORBIDDEN_PROMPT_PATTERNS:
                if re.search(pat, prompt_low):
                    errors.append(f"{ex_id}: forbidden prompt pattern {pat!r} in {ex['prompt']!r}")

            if ex["kind"] == "choose":
                opts = ex["options"]
                if len(opts) != 4 or len(set(opts)) != 4:
                    errors.append(f"{ex_id}: options must be 4 unique strings")
                if ex["answer"] not in opts:
                    errors.append(f"{ex_id}: answer not in options")
            elif ex["kind"] == "tiles":
                t_shuf = ex["tiles"]
                t_targ = ex["target"]
                if sorted(t_shuf) != sorted(t_targ):
                    errors.append(f"{ex_id}: sorted(tiles) != sorted(target)")
                if t_shuf == t_targ:
                    errors.append(f"{ex_id}: tiles are not shuffled")
            else:
                errors.append(f"{ex_id}: unknown kind {ex['kind']}")

    return counts, errors


def main():
    counts, errors = validate(BATCH_4)
    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print("  -", e)
        raise SystemExit(1)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(BATCH_4, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Wrote {OUT_PATH}")
    total = 0
    for k, (tot, c, t) in counts.items():
        total += tot
        print(f"  Lesson {k}: {tot} exercises ({c} choose, {t} tiles)")
    print(f"Total: {total} exercises. All checks passed!")


if __name__ == "__main__":
    main()
