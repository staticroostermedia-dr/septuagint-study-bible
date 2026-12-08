#!/usr/bin/env python3
"""Generate Batch 5 (Latin Lessons 41-50) pure Harper-style applied Latin exercises.

Outputs:
    build/tools/harper_latin_batches/batch_5.json

Does NOT edit workbook/data/latin_unit1.json directly.
"""
import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "build", "tools", "harper_latin_batches")
OUT_PATH = os.path.join(OUT_DIR, "batch_5.json")

RNG = random.Random(4150)

JARGON_RE = re.compile(
    r"\b("
    r"what case|what tense|what mood|what grammatical|what declension|"
    r"what conjugation|what form|classify|identify|parse|gerund|gerundive|"
    r"periphrastic|subjunctive|indicative|imperative|infinitive|participle|"
    r"ablative|genitive|dative|accusative|nominative|vocative|deponent|"
    r"pluperfect|jussive|hortatory|syncopated|defective|apodosis|protasis"
    r")\b",
    re.IGNORECASE,
)


def choose(lid, idx, ref, lat, prompt, ans, distractors, yes, no):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4, f"Bad options in hl{lid}_{idx}: {opts}"
    RNG.shuffle(opts)
    return {
        "id": f"hl{lid}_{idx}",
        "kind": "choose",
        "ref": ref,
        "greek": lat,
        "prompt": prompt,
        "options": opts,
        "answer": ans,
        "yes": yes,
        "no": no,
    }


def tiles(lid, idx, ref, eng, target, yes, no, prompt="Assemble the Latin sentence:"):
    shuffled = list(target)
    if len(shuffled) > 1:
        for _ in range(20):
            RNG.shuffle(shuffled)
            if shuffled != target:
                break
        if shuffled == target:
            shuffled = shuffled[1:] + shuffled[:1]
    return {
        "id": f"hl{lid}_{idx}",
        "kind": "tiles",
        "ref": ref,
        "english": f"“{eng}”",
        "prompt": prompt,
        "tiles": shuffled,
        "target": list(target),
        "yes": yes,
        "no": no,
    }


BATCH_5 = {
    "41": [
        choose(
            41, 1, "Applied Practice 41.1",
            "Pastor bonus potestatem habet ___ animam suam pro ovibus.",
            'Complete the Latin for "The good shepherd has power to lay down his life for the sheep":',
            "ponendi",
            ["ponens", "posuit", "ponitur"],
            "Correct! ponendi is the genitive singular gerund ('of laying down') depending on potestatem ('power').",
            "After a noun of power like potestas, Latin uses the genitive gerund in -ndi: ponendi ('of laying down').",
        ),
        choose(
            41, 2, "Applied Practice 41.2",
            "Nemo rapiet oves nostras de ___ Patris.",
            'Complete the Latin for "No one will snatch our sheep out of the hand of the Father":',
            "manu",
            ["manus", "manum", "manibus"],
            "Correct! manu is the 4th-declension ablative singular feminine of manus, manus after the preposition de.",
            "The preposition de takes the ablative; the 4th-declension ablative singular of manus is manu ('hand').",
        ),
        choose(
            41, 3, "Applied Practice 41.3",
            "Non rapiet ___ ovem de manu pastoris.",
            'Complete the Latin for "No one at all will snatch a sheep out of the shepherd\'s hand":',
            "quisquam",
            ["quemquam", "cuiquam", "quidquam"],
            "Correct! quisquam is the masculine nominative singular indefinite pronoun used in negative sentences ('not anyone at all').",
            "The verb rapiet needs a nominative singular masculine subject in a negative clause: quisquam ('anyone at all').",
        ),
        choose(
            41, 4, "Applied Practice 41.4",
            "Potestatem sumendi vitam habemus, et non peribimus in æternum.",
            "Choose the most accurate English translation:",
            "We have power to take up life, and we shall not perish forever.",
            [
                "We have power to take up life, and we did not perish forever.",
                "They have power to take up life, and they shall not perish forever.",
                "We had power to take up life, and we are not perishing forever.",
            ],
            "Correct! sumendi is the genitive gerund ('of taking up'), habemus is present active indicative (1st pl.), and peribimus is future active indicative of pereo ('we shall perish').",
            "Check the verb endings: habemus ('we have', pres.) + genitive gerund sumendi ('of taking up') + future peribimus ('we shall perish').",
        ),
        choose(
            41, 5, "Applied Practice 41.5",
            "Non rapiet quisquam animam tuam de manu mea, quia nos unum sumus.",
            "Choose the most accurate English translation:",
            "No one will snatch your life out of my hand, because we are one.",
            [
                "No one snatched your life out of my hand, because we are one.",
                "No one will snatch your life out of my hands, because we were one.",
                "No one snatches your life out of my hand, because we are one.",
            ],
            "Correct! non ... quisquam ('no one') + future rapiet ('will snatch') + 4th-declension ablative singular feminine manu ('hand') + neuter predicate unum with sumus ('we are one').",
            "Notice future rapiet ('will snatch'), singular ablative manu mea ('my hand'), and present sumus ('we are').",
        ),
        tiles(
            41, 6, "Composition 41.6",
            "The good shepherd lays down his life for his sheep.",
            ["Pastor", "bonus", "ponit", "animam", "suam", "pro", "ovibus", "suis."],
            "Well done! Pastor bonus ponit animam suam pro ovibus suis. (pro + ablative plural ovibus suis).",
            "Order: Pastor bonus ponit animam suam pro ovibus suis.",
        ),
        tiles(
            41, 7, "Composition 41.7",
            "We have power to take up our life again.",
            ["Potestatem", "habemus", "iterum", "sumendi", "animam", "nostram."],
            "Well done! Potestatem habemus iterum sumendi animam nostram. (genitive gerund sumendi taking direct object animam nostram).",
            "Order: Potestatem habemus iterum sumendi animam nostram.",
        ),
        tiles(
            41, 8, "Composition 41.8",
            "No one will snatch them out of the hand of the Father.",
            ["Non", "rapiet", "eas", "quisquam", "de", "manu", "Patris."],
            "Well done! Non rapiet eas quisquam de manu Patris. (negative non ... quisquam + 4th-declension ablative singular manu).",
            "Order: Non rapiet eas quisquam de manu Patris.",
        ),
        tiles(
            41, 9, "Composition 41.9",
            "My sheep hear my voice and will not perish.",
            ["Oves", "meæ", "vocem", "meam", "audiunt", "et", "non", "peribunt."],
            "Well done! Oves meæ vocem meam audiunt et non peribunt. (future 3rd pl. peribunt from pereo).",
            "Order: Oves meæ vocem meam audiunt et non peribunt.",
        ),
    ],
    "42": [
        choose(
            42, 1, "Applied Practice 42.1",
            "___, veni foras et audi vocem meam!",
            'Complete the Latin for "Friend, come forth and hear my voice!":',
            "Amice",
            ["Amicus", "Amicum", "Amici"],
            "Correct! 2nd-declension nouns in -us change to -e in the vocative singular for direct address: Amice!",
            "Direct address uses the vocative singular: 2nd-declension -us becomes -e (Amice).",
        ),
        choose(
            42, 2, "Applied Practice 42.2",
            "Qui credit in Filium, etiam si ___, vivet.",
            'Complete the Latin for "He who believes in the Son, even if he shall have died, will live":',
            "mortuus fuerit",
            ["mortuus erat", "morietur", "moritur"],
            "Correct! Deponent morior forms its future perfect with the perfect participle + fuerit: mortuus fuerit ('shall have died').",
            "With future vivet in the main clause, Latin uses the deponent future perfect mortuus fuerit ('shall have died').",
        ),
        choose(
            42, 3, "Applied Practice 42.3",
            "Statim prodiit homo qui ___ ante quattuor dies.",
            'Complete the Latin for "Immediately the man who had been dead four days earlier came forth":',
            "fuerat mortuus",
            ["mortuus fuerit", "morietur", "moritur"],
            "Correct! fuerat mortuus is the deponent pluperfect of morior ('had been dead'), prior to the perfect prodiit ('came forth').",
            "Action already completed before past prodiit requires the deponent pluperfect: fuerat mortuus ('had been dead').",
        ),
        choose(
            42, 4, "Applied Practice 42.4",
            "Amice, frater tuus qui fuerat mortuus prodiit, et discipulus lacrimatus est.",
            "Choose the most accurate English translation:",
            "Friend, your brother who had died came forth, and the disciple wept.",
            [
                "Friend, your brother who will die came forth, and the disciple weeps.",
                "Friend, your brother who is dying comes forth, and the disciple weeps.",
                "Friend, your brother who had died will come forth, and the disciple will weep.",
            ],
            "Correct! Vocative Amice, deponent pluperfect fuerat mortuus ('had died'), perfect prodiit ('came forth'), and deponent perfect lacrimatus est ('wept').",
            "Check the tenses: fuerat mortuus (pluperfect), prodiit (perfect of prodeo), and lacrimatus est (deponent perfect of lacrimor).",
        ),
        choose(
            42, 5, "Applied Practice 42.5",
            "Omnis qui in me credit non morietur, et etiam si mortuus fuerit, vivet.",
            "Choose the most accurate English translation:",
            "Everyone who believes in me will not die, and even if he shall have died, he will live.",
            [
                "Everyone who believed in me did not die, and even if he had died, he lived.",
                "Everyone who believes in me does not die, and even if he is dying, he lives.",
                "Everyone who will believe in me did not die, and even if he shall have died, he lives.",
            ],
            "Correct! Present credit ('believes'), deponent future non morietur ('will not die'), deponent future perfect mortuus fuerit ('shall have died'), and future vivet ('will live').",
            "Watch the future tenses: morietur ('will die'), mortuus fuerit (future perfect, 'shall have died'), and vivet ('will live').",
        ),
        tiles(
            42, 6, "Composition 42.6",
            "Lazarus, come forth and hear the voice of the Lord.",
            ["Lazare,", "veni", "foras", "et", "audi", "vocem", "Domini."],
            "Well done! Lazare, veni foras et audi vocem Domini. (vocative singular Lazare + imperatives veni, audi).",
            "Order: Lazare, veni foras et audi vocem Domini.",
        ),
        tiles(
            42, 7, "Composition 42.7",
            "Unbind the man and let him go away.",
            ["Solvite", "hominem", "et", "sinite", "eum", "abire."],
            "Well done! Solvite hominem et sinite eum abire. (plural imperatives solvite, sinite + infinitive abire).",
            "Order: Solvite hominem et sinite eum abire.",
        ),
        tiles(
            42, 8, "Composition 42.8",
            "The disciple wept and came forth immediately.",
            ["Discipulus", "lacrimatus", "est", "et", "statim", "prodiit."],
            "Well done! Discipulus lacrimatus est et statim prodiit. (deponent perfect lacrimatus est + perfect prodiit).",
            "Order: Discipulus lacrimatus est et statim prodiit.",
        ),
        tiles(
            42, 9, "Composition 42.9",
            "He who believes in the Lord will not die forever.",
            ["Qui", "credit", "in", "Dominum", "non", "morietur", "in", "æternum."],
            "Well done! Qui credit in Dominum non morietur in æternum. (3rd-io deponent future morietur).",
            "Order: Qui credit in Dominum non morietur in æternum.",
        ),
    ],
    "43": [
        choose(
            43, 1, "Applied Practice 43.1",
            "Qui ___ animam suam in hoc mundo, in vitam æternam custodit eam.",
            'Complete the Latin for "He who hates his life in this world keeps it for eternal life":',
            "odit",
            ["oderat", "oderit", "oderunt"],
            "Correct! Defective odi, odisse uses its perfect form with present meaning: odit = 'hates' (3rd sg.).",
            "Remember that defective odi has perfect forms with present meaning: 3rd sg. odit = 'hates' (oderat = 'hated', oderit = 'will hate').",
        ),
        choose(
            43, 2, "Applied Practice 43.2",
            "Granum frumenti quod cadit in terram multum fructum ___.",
            'Complete the Latin for "A grain of wheat that falls into the earth bears much fruit":',
            "affert",
            ["attulit", "afferunt", "afferebat"],
            "Correct! Irregular affero (ad + fero) drops the thematic vowel in 3rd sg. present active indicative: affert ('bears').",
            "The subject granum is singular and the tense is present: irregular affero forms 3rd sg. affert ('bears').",
        ),
        choose(
            43, 3, "Applied Practice 43.3",
            "Si ___ a terra, omnes homines ad me traham.",
            'Complete the Latin for "If I shall have been lifted up from the earth, I will draw all people to myself":',
            "exaltatus fuero",
            ["exaltatus sum", "exaltabor", "exaltatus eram"],
            "Correct! exaltatus fuero is the 1st-sg. passive future perfect ('shall have been lifted up'), paired with future traham ('I will draw').",
            "Pair future traham with the 1st-sg. passive future perfect: exaltatus fuero ('I shall have been lifted up').",
        ),
        choose(
            43, 4, "Applied Practice 43.4",
            "Qui lucem odit in tenebris manet, sed granum quod cadit fructum affert.",
            "Choose the most accurate English translation:",
            "He who hates the light remains in darkness, but the grain that falls bears fruit.",
            [
                "He who hated the light remained in darkness, but the grain that fell bore fruit.",
                "He who hates the light will remain in darkness, but the grain that falls will bear fruit.",
                "He who will hate the light remains in darkness, but the grain that had fallen bears fruit.",
            ],
            "Correct! Defective odit carries present meaning ('hates'), alongside present manet ('remains'), cadit ('falls'), and irregular present affert ('bears').",
            "Every verb here has present meaning: defective odit ('hates'), manet ('remains'), cadit ('falls'), and affert ('bears').",
        ),
        choose(
            43, 5, "Applied Practice 43.5",
            "Nisi granum frumenti mortuum fuerit, solum manet; si autem exaltatus fuero, omnia traham.",
            "Choose the most accurate English translation:",
            "Unless a grain of wheat shall have died, it remains alone; but if I shall have been lifted up, I will draw all things.",
            [
                "Unless a grain of wheat died, it remained alone; but if I was lifted up, I drew all things.",
                "Unless a grain of wheat dies, it will remain alone; but if I lift up, I will draw all things.",
                "Unless a grain of wheat had died, it remained alone; but if I had been lifted up, I was drawing all things.",
            ],
            "Correct! mortuum fuerit is deponent future perfect (neuter with granum), manet is present, exaltatus fuero is 1st-sg. passive future perfect, and traham is 1st-sg. future.",
            "Spot the future perfects: mortuum fuerit ('shall have died') and passive exaltatus fuero ('shall have been lifted up'), followed by future traham ('I will draw').",
        ),
        tiles(
            43, 6, "Composition 43.6",
            "If a grain of wheat falls into the earth, it bears much fruit.",
            ["Si", "granum", "frumenti", "cadit", "in", "terram,", "multum", "fructum", "affert."],
            "Well done! Si granum frumenti cadit in terram, multum fructum affert. (4th-declension accusative fructum + irregular affert).",
            "Order: Si granum frumenti cadit in terram, multum fructum affert.",
        ),
        tiles(
            43, 7, "Composition 43.7",
            "He who hates the darkness walks in the light.",
            ["Qui", "odit", "tenebras", "in", "luce", "ambulat."],
            "Well done! Qui odit tenebras in luce ambulat. (defective odit with present meaning 'hates').",
            "Order: Qui odit tenebras in luce ambulat.",
        ),
        tiles(
            43, 8, "Composition 43.8",
            "If I shall have been lifted up, I will draw all things to myself.",
            ["Si", "exaltatus", "fuero,", "omnia", "traham", "ad", "meipsum."],
            "Well done! Si exaltatus fuero, omnia traham ad meipsum. (passive future perfect exaltatus fuero + future traham).",
            "Order: Si exaltatus fuero, omnia traham ad meipsum.",
        ),
        tiles(
            43, 9, "Composition 43.9",
            "I came as light into the world, so that we may not remain in darkness.",
            ["Ego", "lux", "in", "mundum", "veni,", "ut", "in", "tenebris", "non", "maneamus."],
            "Well done! Ego lux in mundum veni, ut in tenebris non maneamus. (purpose clause ut ... non + present subjunctive maneamus).",
            "Order: Ego lux in mundum veni, ut in tenebris non maneamus.",
        ),
    ],
    "44": [
        choose(
            44, 1, "Applied Practice 44.1",
            "Mandatum novum do vobis, ut ___ invicem.",
            'Complete the Latin for "I give you a new commandment, that you love one another":',
            "diligatis",
            ["diligitis", "dilexistis", "diligetis"],
            "Correct! A substantive (appositive) ut-clause explaining mandatum takes the present subjunctive: diligatis ('that you love').",
            "After mandatum ... ut, Latin requires the present subjunctive: 3rd-conjugation diligatis (not indicative diligitis).",
        ),
        choose(
            44, 2, "Applied Practice 44.2",
            "Exemplum dedi vobis, ut quemadmodum ego feci, ita et vos ___.",
            'Complete the Latin for "I have given you an example, that just as I have done, so you also should do":',
            "faciatis",
            ["facitis", "fecistis", "facietis"],
            "Correct! Substantive ut explaining exemplum takes the present subjunctive: faciatis (3rd-io of facio).",
            "The ut-clause spelling out exemplum requires the present subjunctive: faciatis (not indicative facitis).",
        ),
        choose(
            44, 3, "Applied Practice 44.3",
            "Vos debetis alter ___ lavare pedes.",
            'Complete the Latin for "You ought to wash one another\'s feet":',
            "alterius",
            ["alterum", "alteri", "altero"],
            "Correct! Latin expresses reciprocal possession with doubled alter: alter (nom.) alterius (gen., 'of the other') lavare pedes.",
            "In the reciprocal idiom 'one another's feet', the second alter is genitive singular: alterius ('the other's').",
        ),
        choose(
            44, 4, "Applied Practice 44.4",
            "Magister exemplum dedit discipulis, ut quemadmodum ipse lavit pedes eorum, ita et ipsi lavent pedes invicem.",
            "Choose the most accurate English translation:",
            "The Teacher gave an example to the disciples, that just as he washed their feet, so they also should wash one another's feet.",
            [
                "The Teacher gives an example to the disciples, that just as he washes their feet, so they also washed one another's feet.",
                "The Teacher gave an example to the disciples, because just as he washed their feet, so they also have washed one another's feet.",
                "The Teacher will give an example to the disciples, that just as he will wash their feet, so they also wash one another's feet.",
            ],
            "Correct! Perfect dedit ('gave') and lavit ('washed') pair with substantive ut ... lavent (present subjunctive, 'should wash') and reciprocal invicem ('one another').",
            "Check the tenses and mood: dedit and lavit are perfect indicative, while ut ... lavent is a substantive present subjunctive clause.",
        ),
        choose(
            44, 5, "Applied Practice 44.5",
            "In hoc cognoscent fratres quia veritatem audistis, si dilectionem habueritis ad invicem.",
            "Choose the most accurate English translation:",
            "By this the brothers will know that you have heard the truth, if you have love for one another.",
            [
                "By this the brothers knew that you hear the truth, if you had love for one another.",
                "By this the brothers know that you will hear the truth, if you have love for one another.",
                "By this the brothers will know that you were hearing the truth, if you had love for one another.",
            ],
            "Correct! Future cognoscent ('will know'), syncopated perfect audistis ('have heard'), and future perfect habueritis in the si-clause with reciprocal ad invicem ('for one another').",
            "Look closely at future cognoscent ('will know') and perfect audistis ('you have heard') with future perfect habueritis.",
        ),
        tiles(
            44, 6, "Composition 44.6",
            "I give you a new commandment, that you love one another.",
            ["Mandatum", "novum", "do", "vobis,", "ut", "diligatis", "invicem."],
            "Well done! Mandatum novum do vobis, ut diligatis invicem. (substantive ut + present subjunctive diligatis).",
            "Order: Mandatum novum do vobis, ut diligatis invicem.",
        ),
        tiles(
            44, 7, "Composition 44.7",
            "We ought to wash one another's feet.",
            ["Nos", "debemus", "alter", "alterius", "lavare", "pedes."],
            "Well done! Nos debemus alter alterius lavare pedes. (debeo + infinitive lavare + reciprocal alter alterius).",
            "Order: Nos debemus alter alterius lavare pedes.",
        ),
        tiles(
            44, 8, "Composition 44.8",
            "Just as the Master did for us, so let us also do.",
            ["Quemadmodum", "Magister", "fecit", "nobis,", "ita", "et", "nos", "faciamus."],
            "Well done! Quemadmodum Magister fecit nobis, ita et nos faciamus. (correlative quemadmodum ... ita + hortatory subjunctive faciamus).",
            "Order: Quemadmodum Magister fecit nobis, ita et nos faciamus.",
        ),
        tiles(
            44, 9, "Composition 44.9",
            "If you have love for one another, all will know.",
            ["Si", "dilectionem", "habueritis", "ad", "invicem,", "omnes", "cognoscent."],
            "Well done! Si dilectionem habueritis ad invicem, omnes cognoscent. (future perfect habueritis + future cognoscent).",
            "Order: Si dilectionem habueritis ad invicem, omnes cognoscent.",
        ),
    ],
    "45": [
        choose(
            45, 1, "Applied Practice 45.1",
            "Non ___ cor tuum, neque timeas.",
            'Complete the Latin for "Let not your heart be troubled, nor be afraid":',
            "turbetur",
            ["turbatur", "turbet", "turbabitur"],
            "Correct! turbetur is the 3rd-sg. present passive subjunctive of turbo used as a negative jussive ('let it not be troubled').",
            "A negative passive jussive command uses the present passive subjunctive: 1st-conjugation turbo -> turbetur ('let it be troubled').",
        ),
        choose(
            45, 2, "Applied Practice 45.2",
            "Pacem meam relinquo vobis: non turbetur cor vestrum, neque ___.",
            'Complete the Latin for "I leave my peace with you: let not your heart be troubled, nor let it be afraid":',
            "formidet",
            ["formidat", "formidabit", "formidavit"],
            "Correct! formidet is the 3rd-sg. present active subjunctive of 1st-conjugation formido, issuing a negative jussive ('nor let it be afraid').",
            "1st-conjugation present subjunctive shifts -a- to -e-: formidet ('let it be afraid', matching jussive turbetur).",
        ),
        choose(
            45, 3, "Applied Practice 45.3",
            "Majorem ___ pacem mundus dare non potest.",
            'Complete the Latin for "Greater peace than this the world cannot give":',
            "hac",
            ["hanc", "hujus", "hæc"],
            "Correct! After comparative majorem, Latin uses the ablative of comparison without quam: hac (abl. sg. f., 'than this').",
            "With a comparative like majorem, 'than this' is expressed by the ablative of comparison: feminine ablative singular hac.",
        ),
        choose(
            45, 4, "Applied Practice 45.4",
            "Non turbetur cor discipuli, quia majorem hac pace Dominus relinquit ei.",
            "Choose the most accurate English translation:",
            "Let not the disciple's heart be troubled, because the Lord leaves him a peace greater than this.",
            [
                "The disciple's heart is not troubled, because the Lord left him a peace greater than this.",
                "The disciple's heart was not troubled, because the Lord leaves him a peace greater than this.",
                "Let not the disciple's heart be troubled, because the Lord will leave him a peace greater than this.",
            ],
            "Correct! Passive jussive subjunctive non turbetur ('let not ... be troubled'), ablative of comparison hac pace ('than this peace'), and present indicative relinquit ('leaves').",
            "Watch the mood and tense: turbetur is a passive jussive subjunctive ('let ... be troubled') and relinquit is present indicative ('leaves').",
        ),
        choose(
            45, 5, "Applied Practice 45.5",
            "Palmes qui in vite manet fructum multum fert, nec relinquitur a Patre.",
            "Choose the most accurate English translation:",
            "The branch that remains in the vine bears much fruit, and is not left behind by the Father.",
            [
                "The branch that remained in the vine bore much fruit, and was not left behind by the Father.",
                "The branch that remains in the vine bears much fruit, and does not leave the Father behind.",
                "The branch that will remain in the vine will bear much fruit, and is not left behind by the Father.",
            ],
            "Correct! Present manet ('remains'), present fert ('bears'), and present passive relinquitur a Patre ('is left behind by the Father').",
            "Note the present passive ending -tur in relinquitur with ablative of agent a Patre ('is left behind by the Father').",
        ),
        tiles(
            45, 6, "Composition 45.6",
            "Let not your heart be troubled, nor let it be afraid.",
            ["Non", "turbetur", "cor", "vestrum,", "neque", "formidet."],
            "Well done! Non turbetur cor vestrum, neque formidet. (passive jussive turbetur + active jussive formidet).",
            "Order: Non turbetur cor vestrum, neque formidet.",
        ),
        tiles(
            45, 7, "Composition 45.7",
            "No one has greater love than this.",
            ["Majorem", "hac", "dilectionem", "nemo", "habet."],
            "Well done! Majorem hac dilectionem nemo habet. (ablative of comparison hac without quam).",
            "Order: Majorem hac dilectionem nemo habet.",
        ),
        tiles(
            45, 8, "Composition 45.8",
            "I leave peace with you, and I give my peace to you.",
            ["Pacem", "relinquo", "vobis,", "et", "pacem", "meam", "do", "vobis."],
            "Well done! Pacem relinquo vobis, et pacem meam do vobis.",
            "Order: Pacem relinquo vobis, et pacem meam do vobis.",
        ),
        tiles(
            45, 9, "Composition 45.9",
            "The branch cannot bear fruit without the vine.",
            ["Palmes", "sine", "vite", "fructum", "ferre", "non", "potest."],
            "Well done! Palmes sine vite fructum ferre non potest. (sine + ablative vite + complementary infinitive ferre).",
            "Order: Palmes sine vite fructum ferre non potest.",
        ),
    ],
    "46": [
        choose(
            46, 1, "Applied Practice 46.1",
            "In pressura discipuli in Domino ___ et pacem habuerunt.",
            'Complete the Latin for "In distress the disciples trusted in the Lord and had peace":',
            "confisi sunt",
            ["confidunt", "confidite", "confident"],
            "Correct! confido, confidere, confisus sum is semi-deponent: passive in form in the perfect system (confisi sunt), active in meaning ('trusted').",
            "Semi-deponent confido uses passive-looking forms in the perfect: 3rd pl. confisi sunt ('trusted', matching past habuerunt).",
        ),
        choose(
            46, 2, "Applied Practice 46.2",
            "Nolite timere: ego ___ mundum et pacem do vobis.",
            'Complete the Latin for "Do not fear: I have overcome the world and I give you peace":',
            "vici",
            ["vinco", "vincam", "vincebam"],
            "Correct! vinco forms its perfect by dropping the nasal -n- and lengthening the stem vowel: vici ('I have overcome').",
            "The perfect active indicative of vinco drops the -n- and lengthens the vowel: vici ('I have overcome').",
        ),
        choose(
            46, 3, "Applied Practice 46.3",
            "Hæc locutus sum vobis, ut in me pacem ___.",
            'Complete the Latin for "I have spoken these things to you, that in me you may have peace":',
            "habeatis",
            ["habetis", "habebitis", "habuistis"],
            "Correct! Purpose ut takes the present subjunctive: 2nd-conjugation habeo -> habeatis ('you may have').",
            "In a purpose clause after ut, 2nd-conjugation habeo adds -a- for the present subjunctive: habeatis ('you may have').",
        ),
        choose(
            46, 4, "Applied Practice 46.4",
            "In mundo pressuram habemus, sed pastor confisus est in Patre et vicit tenebras.",
            "Choose the most accurate English translation:",
            "In the world we have distress, but the shepherd trusted in the Father and overcame the darkness.",
            [
                "In the world we had distress, but the shepherd trusts in the Father and overcomes the darkness.",
                "In the world we will have distress, but the shepherd was trusted by the Father and overcame the darkness.",
                "In the world we have distress, but the shepherd will trust in the Father and will overcome the darkness.",
            ],
            "Correct! Present habemus ('we have'), semi-deponent perfect confisus est ('trusted'—active in meaning!), and vowel-length perfect vicit ('overcame').",
            "Remember that semi-deponent confisus est has active meaning ('trusted'), and vicit is the perfect of vinco ('overcame').",
        ),
        choose(
            46, 5, "Applied Practice 46.5",
            "Sanctifica discipulos in veritate, ut cognoscant te, solum Deum verum, et unum sint.",
            "Choose the most accurate English translation:",
            "Sanctify the disciples in truth, that they may know you, the only true God, and may be one.",
            [
                "You sanctified the disciples in truth, so that they knew you, the only true God, and were one.",
                "Sanctify the disciples in truth, because they know you, the only true God, and are one.",
                "He sanctifies the disciples in truth, that they may know you, the only true God, and may be one.",
            ],
            "Correct! Present imperative Sanctifica ('Sanctify!') + purpose ut with present subjunctives cognoscant ('may know') and sint ('may be').",
            "Sanctifica is the 2nd-sg. imperative ('Sanctify!'), followed by purpose ut + present subjunctive cognoscant and sint.",
        ),
        tiles(
            46, 6, "Composition 46.6",
            "In the world you will have distress, but take heart!",
            ["In", "mundo", "pressuram", "habebitis,", "sed", "confidite!"],
            "Well done! In mundo pressuram habebitis, sed confidite! (future habebitis + active imperative confidite of semi-deponent confido).",
            "Order: In mundo pressuram habebitis, sed confidite!",
        ),
        tiles(
            46, 7, "Composition 46.7",
            "Sanctify them in truth; your word is truth.",
            ["Sanctifica", "eos", "in", "veritate;", "sermo", "tuus", "veritas", "est."],
            "Well done! Sanctifica eos in veritate; sermo tuus veritas est.",
            "Order: Sanctifica eos in veritate; sermo tuus veritas est.",
        ),
        tiles(
            46, 8, "Composition 46.8",
            "We have trusted in the only true God and have overcome the world.",
            ["In", "solo", "Deo", "vero", "confisi", "sumus", "et", "mundum", "vicimus."],
            "Well done! In solo Deo vero confisi sumus et mundum vicimus. (semi-deponent perfect confisi sumus + perfect vicimus).",
            "Order: In solo Deo vero confisi sumus et mundum vicimus.",
        ),
        tiles(
            46, 9, "Composition 46.9",
            "He spoke these things so that all might be one.",
            ["Hæc", "locutus", "est", "ut", "omnes", "unum", "sint."],
            "Well done! Hæc locutus est ut omnes unum sint. (deponent perfect locutus est + purpose ut + present subjunctive sint).",
            "Order: Hæc locutus est ut omnes unum sint.",
        ),
    ],
    "47": [
        choose(
            47, 1, "Applied Practice 47.1",
            "Si ex hoc mundo ___ regnum meum, ministri mei decertarent.",
            'Complete the Latin for "If my kingdom were of this world, my servants would be fighting":',
            "esset",
            ["est", "erat", "erit"],
            "Correct! A present contrary-to-fact condition uses the imperfect subjunctive in both clauses: Si ... esset ... decertarent.",
            "When the condition is contrary to present fact ('If it were...'), Latin uses the imperfect subjunctive: esset.",
        ),
        choose(
            47, 2, "Applied Practice 47.2",
            "Si rex de hoc mundo esset, ministri ejus utique ___.",
            'Complete the Latin for "If the king were of this world, his servants would surely be fighting":',
            "decertarent",
            ["decertant", "decertabant", "decertaverunt"],
            "Correct! decertarent is the 3rd-pl. imperfect active subjunctive (infinitive decertare + -nt), completing the present contrary-to-fact condition.",
            "Pair imperfect subjunctive esset in the si-clause with imperfect subjunctive decertarent ('would be fighting') in the main clause.",
        ),
        choose(
            47, 3, "Applied Practice 47.3",
            "Ministri decertarent ut rex non ___ inimicis.",
            'Complete the Latin for "The servants would fight so that the king might not be handed over to enemies":',
            "traderetur",
            ["traditur", "traderet", "traditus est"],
            "Correct! Adding passive -tur to the infinitive tradere forms the imperfect passive subjunctive traderetur ('might be handed over').",
            "Imperfect passive subjunctive = present infinitive + passive endings: tradere + -tur = traderetur ('might be handed over').",
        ),
        choose(
            47, 4, "Applied Practice 47.4",
            "Si regnum nostrum hinc esset, fratres utique decertarent ut non traderemur.",
            "Choose the most accurate English translation:",
            "If our kingdom were from here, the brothers would surely fight so that we might not be handed over.",
            [
                "If our kingdom is from here, the brothers surely fight so that we are not handed over.",
                "If our kingdom were from here, the brothers would surely fight so that they might not hand us over.",
                "If our kingdom was from here, the brothers surely fought so that we were not handed over.",
            ],
            "Correct! Present contrary-to-fact esset ... decertarent ('were ... would fight') + 1st-pl. imperfect passive subjunctive traderemur ('we might be handed over').",
            "Notice the imperfect subjunctives esset and decertarent (contrary-to-fact) and the passive ending -mur in traderemur ('we might be handed over').",
        ),
        choose(
            47, 5, "Applied Practice 47.5",
            "Ad hoc veni in mundum, ut testimonium perhibeam veritati, nec ullam in me invenitis causam.",
            "Choose the most accurate English translation:",
            "For this I came into the world, that I might bear witness to the truth, and you find no charge in me.",
            [
                "For this I come into the world, because I bear witness to the truth, and you found no charge in me.",
                "For this I came into the world, that I might bear witness to the truth, and you will find no charge in me.",
                "For this I will come into the world, that I might bear witness to the truth, and you were finding no charge in me.",
            ],
            "Correct! Perfect veni ('I came'), purpose ut + present subjunctive perhibeam with dative veritati ('to the truth'), and present indicative invenitis ('you find').",
            "Check the tenses: perfect veni ('I came'), purpose subjunctive perhibeam ('might bear witness'), and present indicative invenitis ('you find').",
        ),
        tiles(
            47, 6, "Composition 47.6",
            "My kingdom is not of this world.",
            ["Regnum", "meum", "non", "est", "de", "hoc", "mundo."],
            "Well done! Regnum meum non est de hoc mundo. (de + ablative hoc mundo).",
            "Order: Regnum meum non est de hoc mundo.",
        ),
        tiles(
            47, 7, "Composition 47.7",
            "If my kingdom were from here, my servants would surely fight.",
            ["Si", "regnum", "meum", "hinc", "esset,", "ministri", "mei", "utique", "decertarent."],
            "Well done! Si regnum meum hinc esset, ministri mei utique decertarent. (present contrary-to-fact condition).",
            "Order: Si regnum meum hinc esset, ministri mei utique decertarent.",
        ),
        tiles(
            47, 8, "Composition 47.8",
            "I find no charge in this man.",
            ["Ego", "nullam", "invenio", "in", "hoc", "homine", "causam."],
            "Well done! Ego nullam invenio in hoc homine causam. (accusative nullam ... causam + ablative in hoc homine).",
            "Order: Ego nullam invenio in hoc homine causam.",
        ),
        tiles(
            47, 9, "Composition 47.9",
            "Everyone who is of the truth hears my voice.",
            ["Omnis", "qui", "est", "ex", "veritate", "audit", "vocem", "meam."],
            "Well done! Omnis qui est ex veritate audit vocem meam.",
            "Order: Omnis qui est ex veritate audit vocem meam.",
        ),
    ],
    "48": [
        choose(
            48, 1, "Applied Practice 48.1",
            "___ capite, servus pacifice tradidit spiritum.",
            'Complete the Latin for "Having bowed his head, the servant peacefully gave up his spirit":',
            "Inclinato",
            ["Inclinatum", "Inclinatus", "Inclinata"],
            "Correct! Inclinato capite is an ablative absolute with a perfect passive participle agreeing with neuter ablative singular capite ('with his head bowed').",
            "An ablative absolute puts both noun and participle in the ablative: neuter singular capite requires ablative Inclinato.",
        ),
        choose(
            48, 2, "Applied Practice 48.2",
            "Scripto ___, Pilatus posuit eum super crucem.",
            'Complete the Latin for "When the title had been written, Pilate placed it upon the cross":',
            "titulo",
            ["titulum", "titulus", "tituli"],
            "Correct! Scripto titulo is an ablative absolute ('with the title having been written'), both in the masculine ablative singular.",
            "To complete the ablative absolute with ablative participle Scripto, titulus must also be ablative singular: titulo.",
        ),
        choose(
            48, 3, "Applied Practice 48.3",
            "Opus Patris tandem ___ est.",
            'Complete the Latin for "The work of the Father has at last been finished":',
            "consummatum",
            ["consummatus", "consummata", "consummati"],
            "Correct! Neuter singular opus ('work') takes the neuter singular perfect passive participle: consummatum est ('has been finished').",
            "The subject opus is neuter singular, so the perfect passive participle must be neuter singular: consummatum est.",
        ),
        choose(
            48, 4, "Applied Practice 48.4",
            "Aceto accepto et capite inclinato, opus Patris consummatum est.",
            "Choose the most accurate English translation:",
            "When the vinegar had been received and his head had been bowed, the work of the Father was finished.",
            [
                "While receiving the vinegar and bowing his head, the work of the Father is being finished.",
                "After the vinegar will be received and his head bowed, the work of the Father will be finished.",
                "When the vinegar had been received and his head had been bowed, the Father finished the work.",
            ],
            "Correct! Two ablative absolutes with perfect passive participles (Aceto accepto, capite inclinato) precede the neuter perfect passive consummatum est ('was finished').",
            "Both ablative absolutes use perfect passive participles (completed prior action), and consummatum est is perfect passive ('was finished').",
        ),
        choose(
            48, 5, "Applied Practice 48.5",
            "Cum vidisset matrem stantem juxta crucem, recordatus est quid erat scriptum.",
            "Choose the most accurate English translation:",
            "When he had seen his mother standing near the cross, he remembered what had been written.",
            [
                "When he sees his mother standing near the cross, he remembers what is written.",
                "When he had seen his mother standing near the cross, he remembered what he had written.",
                "When he saw his mother standing near the cross, he will remember what had been written.",
            ],
            "Correct! Cum + pluperfect subjunctive vidisset ('when he had seen'), deponent perfect recordatus est ('remembered'), and neuter pluperfect passive erat scriptum ('had been written').",
            "Notice pluperfect subjunctive vidisset ('had seen'), perfect recordatus est ('remembered'), and passive erat scriptum ('had been written').",
        ),
        tiles(
            48, 6, "Composition 48.6",
            "Having bowed his head, he gave up his spirit.",
            ["Inclinato", "capite,", "tradidit", "spiritum."],
            "Well done! Inclinato capite, tradidit spiritum. (classic ablative absolute with perfect passive participle).",
            "Order: Inclinato capite, tradidit spiritum.",
        ),
        tiles(
            48, 7, "Composition 48.7",
            "Behold the man wearing a crown upon his head.",
            ["Ecce", "homo", "portans", "coronam", "super", "caput", "suum."],
            "Well done! Ecce homo portans coronam super caput suum. (ecce + nominative homo + present participle portans).",
            "Order: Ecce homo portans coronam super caput suum.",
        ),
        tiles(
            48, 8, "Composition 48.8",
            "When he had received the vinegar, he said: It is finished.",
            ["Cum", "accepisset", "acetum,", "dixit:", "Consummatum", "est."],
            "Well done! Cum accepisset acetum, dixit: Consummatum est. (cum + pluperfect subjunctive + impersonal neuter perfect passive).",
            "Order: Cum accepisset acetum, dixit: Consummatum est.",
        ),
        tiles(
            48, 9, "Composition 48.9",
            "Now the title had been written and placed upon the cross.",
            ["Titulus", "autem", "erat", "scriptus", "et", "positus", "super", "crucem."],
            "Well done! Titulus autem erat scriptus et positus super crucem. (pluperfect passive erat scriptus et positus).",
            "Order: Titulus autem erat scriptus et positus super crucem.",
        ),
    ],
    "49": [
        choose(
            49, 1, "Applied Practice 49.1",
            "Multa sunt opera quæ in libris ___ sunt.",
            'Complete the Latin for "Many are the works which must be written in books":',
            "scribenda",
            ["scribendi", "scribendum", "scribendæ"],
            "Correct! The passive periphrastic (gerundive + sum) expresses obligation, and scribenda agrees with neuter plural opera ('works which must be written').",
            "Match the gerundive to neuter plural opera: scribenda sunt ('must be written', passive periphrastic).",
        ),
        choose(
            49, 2, "Applied Practice 49.2",
            "Arbitror ___ ipsum non posse capere omnes libros.",
            'Complete the Latin for "I suppose that the world itself cannot contain all the books":',
            "mundum",
            ["mundus", "mundo", "mundi"],
            "Correct! After a verb of thinking (arbitror), indirect statement puts its subject in the accusative (mundum ipsum) with an infinitive (posse capere).",
            "Indirect statement after arbitror requires an accusative subject (mundum, matching ipsum) + infinitive (posse capere).",
        ),
        choose(
            49, 3, "Applied Practice 49.3",
            "Domine, tu omnia ___, et scis quia amo te.",
            'Complete the Latin for "Lord, you know all things, and you know that I love you":',
            "nosti",
            ["novit", "noscitis", "noverant"],
            "Correct! nosti is the syncopated 2nd-sg. perfect of nosco (= novisti), carrying present meaning ('you know').",
            "With singular tu ('you'), the syncopated perfect of nosco is nosti (= novisti, 'you know').",
        ),
        choose(
            49, 4, "Applied Practice 49.4",
            "Arbitror hunc mundum non posse capere libros qui scribendi sunt.",
            "Choose the most accurate English translation:",
            "I suppose that this world cannot contain the books that must be written.",
            [
                "I suppose that this world could not contain the books that have been written.",
                "I supposed that this world cannot contain the books that will be written.",
                "He supposes that this world cannot contain the books that must be written.",
            ],
            "Correct! Present deponent arbitror ('I suppose') + accusative-infinitive indirect statement (hunc mundum non posse capere) + passive periphrastic qui scribendi sunt ('that must be written').",
            "Check arbitror (1st sg. present), indirect statement (hunc mundum non posse capere), and passive periphrastic scribendi sunt ('must be written').",
        ),
        choose(
            49, 5, "Applied Practice 49.5",
            "Noli me tangere, sed vade ad fratres et pasce agnos meos; beati qui crediderunt.",
            "Choose the most accurate English translation:",
            "Do not touch me, but go to the brothers and feed my lambs; blessed are those who have believed.",
            [
                "You do not touch me, but you go to the brothers and feed my lambs; blessed are those who believe.",
                "Do not touch me, but go to the brothers and feed my lambs; blessed are those who will believe.",
                "He did not touch me, but went to the brothers and fed my lambs; blessed are those who have believed.",
            ],
            "Correct! Negative command noli + infinitive tangere ('do not touch'), imperatives vade ('go') and pasce ('feed'), and perfect crediderunt ('have believed').",
            "Spot the imperatives (noli tangere, vade, pasce) and the 3rd-pl. perfect indicative crediderunt ('have believed').",
        ),
        tiles(
            49, 6, "Composition 49.6",
            "Do not touch me, for I have not yet ascended to my Father.",
            ["Noli", "me", "tangere,", "nondum", "enim", "ascendi", "ad", "Patrem", "meum."],
            "Well done! Noli me tangere, nondum enim ascendi ad Patrem meum. (noli + infinitive prohibition).",
            "Order: Noli me tangere, nondum enim ascendi ad Patrem meum.",
        ),
        tiles(
            49, 7, "Composition 49.7",
            "Lord, you know all things; feed my lambs.",
            ["Domine,", "tu", "omnia", "nosti;", "pasce", "agnos", "meos."],
            "Well done! Domine, tu omnia nosti; pasce agnos meos. (vocative Domine + syncopated perfect nosti + imperative pasce).",
            "Order: Domine, tu omnia nosti; pasce agnos meos.",
        ),
        tiles(
            49, 8, "Composition 49.8",
            "Blessed are those who have not seen and have believed.",
            ["Beati", "qui", "non", "viderunt", "et", "crediderunt."],
            "Well done! Beati qui non viderunt et crediderunt.",
            "Order: Beati qui non viderunt et crediderunt.",
        ),
        tiles(
            49, 9, "Composition 49.9",
            "I suppose that the world cannot contain these books.",
            ["Arbitror", "mundum", "non", "posse", "capere", "hos", "libros."],
            "Well done! Arbitror mundum non posse capere hos libros. (indirect statement: accusative subject mundum + infinitive posse capere).",
            "Order: Arbitror mundum non posse capere hos libros.",
        ),
    ],
    "50": [
        choose(
            50, 1, "1 John 4:1",
            "Carissimi, nolite omni spiritui credere, sed probate spiritus si ex Deo sint.",
            "Read this unseen verse from 1 John 4:1 and choose the most accurate translation:",
            "Beloved, do not believe every spirit, but test the spirits to see whether they are from God.",
            [
                "Beloved, you do not believe every spirit, but you test the spirits because they are from God.",
                "Beloved, do not believe every spirit, but test the spirits to see whether they were from God.",
                "Beloved, we did not believe every spirit, but we tested the spirits to see whether they are from God.",
            ],
            "Correct! Negative command nolite + infinitive credere (with dative omni spiritui), plural imperative probate ('test!'), and indirect question si ex Deo sint (present subjunctive).",
            "Notice nolite credere ('do not believe!'), imperative probate ('test!'), and present subjunctive sint ('whether they are from God').",
        ),
        choose(
            50, 2, "1 John 4:7",
            "Carissimi, ___ nos invicem: quia caritas ex Deo est.",
            'Complete 1 John 4:7 for "Beloved, let us love one another, because love is from God":',
            "diligamus",
            ["diligimus", "dileximus", "diligemus"],
            "Correct! diligamus is the 1st-pl. present active subjunctive used as a hortatory subjunctive ('let us love').",
            "A 1st-plural exhortation ('let us love') uses the hortatory present subjunctive: 3rd-conjugation diligamus (not indicative diligimus).",
        ),
        choose(
            50, 3, "1 John 4:15",
            "Quisquis confessus fuerit quoniam Jesus est Filius Dei, Deus in eo manet, et ipse in Deo.",
            "Read this unseen verse from 1 John 4:15 and choose the most accurate translation:",
            "Whoever shall have confessed that Jesus is the Son of God, God abides in him, and he in God.",
            [
                "Whoever confesses that Jesus was the Son of God, God abode in him, and he in God.",
                "Whoever had confessed that Jesus is the Son of God, God will abide in him, and he in God.",
                "Whoever shall have confessed that Jesus is the Son of God, God will abide in him, and he in God.",
            ],
            "Correct! Deponent future perfect confessus fuerit ('shall have confessed') from confiteor, present est ('is'), and present manet ('abides').",
            "Watch the tenses: deponent future perfect confessus fuerit ('shall have confessed') paired with present est ('is') and present manet ('abides').",
        ),
        choose(
            50, 4, "1 John 4:20",
            "Si quis dixerit: Quoniam diligo Deum, et fratrem suum ___, mendax est.",
            'Complete 1 John 4:20 for "If anyone says, \'I love God,\' and hates his brother, he is a liar":',
            "oderit",
            ["odit", "oderat", "oderunt"],
            "Correct! Defective odi uses its future perfect oderit to match dixerit in a general condition ('if anyone says ... and hates').",
            "To match 3rd-sg. future perfect dixerit in the si-clause, defective odi takes 3rd-sg. future perfect oderit.",
        ),
        choose(
            50, 5, "1 John 5:4",
            "Quoniam omne quod natum est ex Deo, vincit mundum: et hæc est victoria, quæ vincit mundum, fides nostra.",
            "Read this unseen verse from 1 John 5:4 and choose the most accurate translation:",
            "Because everything that has been born of God overcomes the world; and this is the victory that overcomes the world, our faith.",
            [
                "Because everything that will be born of God overcame the world; and this was the victory that overcame the world, our faith.",
                "Because everyone who is born of God will overcome the world; and this is the victory that will overcome the world, our faith.",
                "Because everything that had been born of God was overcoming the world; and this is the victory that overcame the world, our faith.",
            ],
            "Correct! Neuter omne quod ('everything that'), deponent perfect natum est ('has been born'), and present vincit ('overcomes') with feminine hæc ... victoria ... fides nostra.",
            "Check neuter omne quod natum est ('everything that has been born') and present indicative vincit ('overcomes') and est ('is').",
        ),
        tiles(
            50, 6, "Capstone Composition 50.6",
            "In the beginning was the Word, and the Word was with God.",
            ["In", "principio", "erat", "Verbum,", "et", "Verbum", "erat", "apud", "Deum."],
            "Well done! In principio erat Verbum, et Verbum erat apud Deum. (John 1:1 — imperfect erat + apud + accusative).",
            "Order: In principio erat Verbum, et Verbum erat apud Deum.",
        ),
        tiles(
            50, 7, "Capstone Composition 50.7",
            "And the Word became flesh and dwelt among us.",
            ["Et", "Verbum", "caro", "factum", "est", "et", "habitavit", "in", "nobis."],
            "Well done! Et Verbum caro factum est et habitavit in nobis. (John 1:14 — irregular fio perfect factum est).",
            "Order: Et Verbum caro factum est et habitavit in nobis.",
        ),
        tiles(
            50, 8, "Capstone Composition 50.8",
            "God so loved the world that he gave his only-begotten Son.",
            ["Sic", "Deus", "dilexit", "mundum,", "ut", "Filium", "suum", "unigenitum", "daret."],
            "Well done! Sic Deus dilexit mundum, ut Filium suum unigenitum daret. (John 3:16 — result clause ut + imperfect subjunctive daret).",
            "Order: Sic Deus dilexit mundum, ut Filium suum unigenitum daret.",
        ),
        tiles(
            50, 9, "Capstone Composition 50.9",
            "Before Abraham came to be, I am.",
            ["Antequam", "Abraham", "fieret,", "ego", "sum."],
            "Well done! Antequam Abraham fieret, ego sum. (John 8:58 — antequam + imperfect subjunctive fieret vs. timeless present ego sum).",
            "Order: Antequam Abraham fieret, ego sum.",
        ),
        tiles(
            50, 10, "Capstone Composition 50.10",
            "I am the way, and the truth, and the life; no one comes to the Father except through me.",
            ["Ego", "sum", "via,", "et", "veritas,", "et", "vita;", "nemo", "venit", "ad", "Patrem,", "nisi", "per", "me."],
            "Well done! Ego sum via, et veritas, et vita; nemo venit ad Patrem, nisi per me. (John 14:6).",
            "Order: Ego sum via, et veritas, et vita; nemo venit ad Patrem, nisi per me.",
        ),
        tiles(
            50, 11, "Capstone Composition 50.11",
            "Having bowed his head, he said: It is finished.",
            ["Inclinato", "capite,", "dixit:", "Consummatum", "est."],
            "Well done! Inclinato capite, dixit: Consummatum est. (John 19:30 — ablative absolute + neuter perfect passive).",
            "Order: Inclinato capite, dixit: Consummatum est.",
        ),
        tiles(
            50, 12, "Capstone Composition 50.12",
            "These things have been written so that believing, you may have life in his name.",
            ["Hæc", "scripta", "sunt", "ut", "credentes", "vitam", "habeatis", "in", "nomine", "ejus."],
            "Well done! Hæc scripta sunt ut credentes vitam habeatis in nomine ejus. (John 20:31 — perfect passive + purpose ut + present participle credentes + subjunctive habeatis).",
            "Order: Hæc scripta sunt ut credentes vitam habeatis in nomine ejus.",
        ),
    ],
}


def verify(batch):
    seen_ids = set()
    counts = {}
    for lid in range(41, 51):
        key = str(lid)
        assert key in batch, f"Missing lesson {key}"
        exs = batch[key]
        choose_n = sum(1 for e in exs if e["kind"] == "choose")
        tiles_n = sum(1 for e in exs if e["kind"] == "tiles")
        if lid == 50:
            assert len(exs) == 12 and choose_n == 5 and tiles_n == 7, (
                f"Lesson 50 count mismatch: total={len(exs)}, choose={choose_n}, tiles={tiles_n}"
            )
        else:
            assert 8 <= len(exs) <= 10 and 5 <= choose_n <= 6 and 3 <= tiles_n <= 4, (
                f"Lesson {lid} count mismatch: total={len(exs)}, choose={choose_n}, tiles={tiles_n}"
            )
        counts[key] = (len(exs), choose_n, tiles_n)

        for i, ex in enumerate(exs, 1):
            eid = ex["id"]
            assert eid == f"hl{lid}_{i}", f"Unexpected ID {eid}"
            assert eid not in seen_ids, f"Duplicate ID {eid}"
            seen_ids.add(eid)

            m = JARGON_RE.search(ex["prompt"])
            assert not m, f"Jargon in prompt of {eid}: {m.group(0)!r} -> {ex['prompt']}"

            if ex["kind"] == "choose":
                opts = ex["options"]
                assert len(opts) == 4, f"{eid}: expected 4 options"
                assert len(set(opts)) == 4, f"{eid}: duplicate options {opts}"
                assert ex["answer"] in opts, f"{eid}: answer not in options"
                assert ex["greek"].strip(), f"{eid}: empty greek/latin text"
            elif ex["kind"] == "tiles":
                assert sorted(ex["tiles"]) == sorted(ex["target"]), (
                    f"{eid}: tiles != target permutation"
                )
                if len(ex["target"]) > 1:
                    assert ex["tiles"] != ex["target"], f"{eid}: tiles not shuffled"
            else:
                raise AssertionError(f"Unknown kind in {eid}: {ex['kind']}")

    return counts


def main():
    counts = verify(BATCH_5)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(BATCH_5, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_PATH}")
    total = 0
    for k, (tot, ch, ti) in counts.items():
        total += tot
        print(f"  Lesson {k}: {tot} total ({ch} choose, {ti} tiles)")
    print(f"Total exercises: {total} | All verification checks PASSED.")


if __name__ == "__main__":
    main()
