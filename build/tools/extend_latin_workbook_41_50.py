#!/usr/bin/env python3
"""
Extend workbook/data/latin_unit1.json with Batch 3: Lessons 41–50 (John 10:1–21:25 + Final Review).
Reuses the authentic Clementine Vulgate passage/gloss engine from extend_latin_workbook_21_31.py.
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from extend_latin_workbook_21_31 import (
    WB_PATH,
    load_latin_lex_helpers,
    build_passages,
    make_choose,
)


def make_tiles(eid, ref, english, prompt, tiles, target, yes, no):
    return {
        "id": eid, "kind": "tiles", "ref": ref, "english": english,
        "prompt": prompt, "tiles": list(tiles), "target": list(target), "yes": yes, "no": no,
    }


ROMAN = {
    41: "XLI", 42: "XLII", 43: "XLIII", 44: "XLIV", 45: "XLV",
    46: "XLVI", 47: "XLVII", 48: "XLVIII", 49: "XLIX", 50: "L",
}


def audit_lessons(data, expected_count):
    errors = []
    if len(data["johnLessons"]) != expected_count:
        errors.append(f"Expected {expected_count} johnLessons, got {len(data['johnLessons'])}")
    if len(data["unitMap"]) != expected_count:
        errors.append(f"Expected {expected_count} unitMap entries, got {len(data['unitMap'])}")
    seen_ids = set()
    total_ex = 0
    for k in data["johnLessons"]:
        les = data["lessons"].get(k)
        if not les:
            errors.append(f"Missing lesson {k}")
            continue
        if not les.get("passages"):
            errors.append(f"Lesson {k} has no passages")
        if not les.get("practice"):
            errors.append(f"Lesson {k} has no practice")
        for ex in les.get("practice", []):
            eid = ex["id"]
            if eid in seen_ids:
                errors.append(f"Duplicate exercise id {eid}")
            seen_ids.add(eid)
            total_ex += 1
            if ex["kind"] == "choose":
                if ex["answer"] not in ex["options"]:
                    errors.append(f"Answer missing in options for {eid}")
            elif ex["kind"] == "tiles":
                if sorted(ex["tiles"]) != sorted(ex["target"]):
                    errors.append(f"Tiles mismatch target in {eid}: {ex['tiles']} vs {ex['target']}")
    return errors, total_ex


LESSONS_SPEC = [
    # ------------------------------------------------------------------
    # LESSON 41: John 10:1–42 — Genitive Gerund, quisquam & 4th Decl. manus
    # ------------------------------------------------------------------
    {
        "id": "41",
        "verses": "John 10:1–42",
        "title": "Ego sum pastor bonus “I am the good shepherd”",
        "about": "Genitive Gerund (-ndi), Indefinite quisquam & 4th-Declension manus",
        "specs": [(10, [11, 14, 18, 27, 28, 30])],
        "words": [
            ["pastor, pastoris (m.)", "shepherd"],
            ["ovis, ovis (f.)", "sheep"],
            ["anima, -æ (f.)", "life, soul"],
            ["pono, -ere, posui, positum", "to lay down, place, put"],
            ["sumo, -ere, sumpsi, sumptum", "to take up, take"],
            ["rapio, -ere, rapui, raptum", "to snatch, seize"],
            ["manus, manus (f.)", "hand (4th declension)"],
        ],
        "chartExtra": [
            {
                "value": "gen-gerund",
                "label": "Genitive Gerund & 4th-Declension manus",
                "columns": ["Form", "Latin Example", "Meaning"],
                "rows": [
                    ["Gen. Gerund (-ndi)", "potestatem ponendi eam (10:18)", "power of laying it down"],
                    ["Gen. Gerund (-ndi)", "potestatem sumendi eam (10:18)", "power of taking it up"],
                    ["4th Decl. Nom. sg.", "manus", "hand (f.)"],
                    ["4th Decl. Abl. sg.", "de manu mea (10:28)", "out of my hand"],
                    ["Negative Indefinite", "non ... quisquam (10:28)", "not anyone / no one at all"],
                ],
                "note": "Just as ad + -ndum expresses purpose, a noun like potestas ('power') or tempus ('time') takes the genitive gerund (-ndi): potestatem ponendi ('power of laying down').",
            }
        ],
        "rules": [
            {
                "title": "Genitive Gerund After Nouns of Power/Time",
                "rule": "Latin uses the genitive gerund (-ndi) to define nouns like potestas ('power'): potestatem habeo ponendi eam, et potestatem habeo iterum sumendi eam ('I have power to lay it down, and I have power to take it up again', John 10:18).",
            },
            {
                "title": "quisquam in Negative Sentences",
                "rule": "Where English says 'no one will snatch', Latin pairs non with quisquam ('anyone at all'): et non rapiet eas quisquam de manu mea ('and no one shall snatch them out of my hand', John 10:28).",
            },
        ],
        "practiceTitle": "Practice: Genitive Gerund, quisquam & 4th Declension (John 10:1–42)",
        "practice": [
            make_choose(
                "l41_q1", "John 10:18",
                "potestatem habeo ponendi eam, et potestatem habeo iterum sumendi eam.",
                "What grammatical form are ponendi and sumendi?",
                ["Genitive singular gerunds ('of laying down' / 'of taking up')", "Nominative plural participles", "Perfect active indicative", "Present passive infinitives"],
                "Genitive singular gerunds ('of laying down' / 'of taking up')",
                "Correct! -ndi is the genitive singular gerund depending on potestatem ('power of laying down / taking up').",
                "Spot the -ndi ending depending on the noun potestatem: that is the genitive gerund.",
            ),
            make_choose(
                "l41_q2", "John 10:28",
                "et non rapiet eas quisquam de manu mea.",
                "Why does Latin use quisquam rather than aliquis here?",
                ["quisquam ('anyone at all') is the standard indefinite pronoun in negative clauses", "quisquam is plural", "quisquam is feminine", "quisquam means 'everyone'"],
                "quisquam ('anyone at all') is the standard indefinite pronoun in negative clauses",
                "Yes! non ... quisquam = 'not anyone at all' (i.e. 'no one').",
                "Remember: quisquam / quidquam belong in negative sentences ('not anyone / not anything').",
            ),
            make_choose(
                "l41_q3", "John 10:28",
                "de manu mea",
                "What declension, case, and gender is manu?",
                ["4th declension, ablative singular feminine", "2nd declension, dative singular masculine", "3rd declension, accusative plural neuter", "1st declension, ablative singular feminine"],
                "4th declension, ablative singular feminine",
                "Spot on! manus, manus is one of the few feminine 4th-declension nouns (notice feminine mea agreeing with manu!).",
                "Look at the feminine adjective mea agreeing with manu after de (+ abl.).",
            ),
            make_choose(
                "l41_q4", "John 10:28",
                "et non peribunt in æternum",
                "What tense and verb is peribunt?",
                ["Future active indicative (3rd pl.) of pereo ('they shall not perish')", "Imperfect indicative of pereo", "Present indicative of pereo", "Perfect indicative of pereo"],
                "Future active indicative (3rd pl.) of pereo ('they shall not perish')",
                "Right! Compound of eo, ire: per-ibo, per-ibis, per-ibit ... per-ibunt.",
                "Compounds of eo (pereo, transeo, abeo) use the -bo/-bi-/-bu- future.",
            ),
            make_choose(
                "l41_q5", "John 10:30",
                "Ego et Pater unum sumus.",
                "Why is unum neuter singular instead of masculine unus?",
                ["Neuter unum means 'one thing / one substance' (not one single person)", "It agrees with Pater", "It is a typo for unus", "It is accusative masculine"],
                "Neuter unum means 'one thing / one substance' (not one single person)",
                "Exactly! A famous theological and grammatical point in both Greek (hen) and Latin (unum): neuter 'one reality/essence', with plural verb sumus ('we are').",
                "Notice unum (neuter) vs. unus (masculine), paired with 1st-pl. sumus ('we are').",
            ),
            make_tiles(
                "l41_q6", "John 10:11",
                "I am the good shepherd.",
                "Assemble Jesus's self-revelation in John 10:11:",
                ["pastor", "Ego", "bonus.", "sum"],
                ["Ego", "sum", "pastor", "bonus."],
                "Well done! Ego sum pastor bonus.",
                "Subject Ego + sum + predicate noun pastor + adjective bonus.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 42: John 11:1–57 — Deponent Future Perfect, Vocative & Pluperfect Passive
    # ------------------------------------------------------------------
    {
        "id": "42",
        "verses": "John 11:1–57",
        "title": "Ego sum resurrectio et vita “I am the resurrection and the life”",
        "about": "Deponent Future Perfect (mortuus fuerit), Vocative & Pluperfect Passive",
        "specs": [(11, [25, 26, 35, 43, 44])],
        "words": [
            ["morior, mori, mortuus sum", "to die (3rd-io deponent)"],
            ["lacrimor, -ari, -atus sum", "to weep, shed tears (deponent)"],
            ["prodeo, -ire, -ii, -itum", "to come forth, step out"],
            ["ligo, -are, -avi, -atum", "to bind, tie"],
            ["instita, -æ (f.)", "band, burial strip"],
            ["sudarium, -ii (n.)", "napkin, face-cloth"],
            ["sino, -ere, sivi, situm", "to allow, let, permit"],
        ],
        "chartExtra": [
            {
                "value": "compound-perf",
                "label": "Compound Passive / Deponent Perfect System",
                "columns": ["Tense", "Form (morior)", "Vulgate Example"],
                "rows": [
                    ["Perfect", "mortuus est", "he died / has died"],
                    ["Pluperfect", "mortuus erat / fuerat", "qui fuerat mortuus (11:44, 'who had been dead')"],
                    ["Future Perfect", "mortuus erit / fuerit", "etiam si mortuus fuerit (11:25, 'even if he dies')"],
                ],
                "note": "In compound passives and deponents, the Vulgate often uses fuerat/fuerit alongside erat/erit to emphasize a completed state (mortuus fuerit, fuerat mortuus).",
            }
        ],
        "rules": [
            {
                "title": "Vocative Singular of 2nd-Declension -us Nouns (-e)",
                "rule": "2nd-declension nouns in -us change -us to -e in direct address (the Vocative case): Lazare, veni foras ('Lazarus, come forth!', John 11:43).",
            },
            {
                "title": "Deponent Future Perfect & Pluperfect Passive",
                "rule": "Deponent morior ('die') forms its future perfect with mortuus fuerit ('even if he shall have died', 11:25) and its pluperfect with fuerat mortuus ('who had been dead', 11:44). Note also the poetic/Greek accusative of respect in ligatus pedes ('bound as to his feet').",
            },
        ],
        "practiceTitle": "Practice: Deponent Perfects, Vocative & Pluperfect (John 11:1–57)",
        "practice": [
            make_choose(
                "l42_q1", "John 11:25",
                "qui credit in me, etiam si mortuus fuerit, vivet",
                "What tense and meaning is mortuus fuerit?",
                ["Future perfect of deponent morior ('even if he shall have died / dies')", "Imperfect passive ('was being killed')", "Present active ('is dying')", "Imperative ('die!')"],
                "Future perfect of deponent morior ('even if he shall have died / dies')",
                "Correct! mortuus + fuerit = future perfect of deponent morior, paired with future vivet ('he shall live').",
                "morior is deponent; mortuus fuerit is its future perfect before future vivet.",
            ),
            make_choose(
                "l42_q2", "John 11:26",
                "non morietur in æternum.",
                "What tense is morietur?",
                ["Future indicative (3rd sg.) of deponent morior ('shall not die')", "Present indicative of morior", "Imperfect indicative of morior", "Perfect indicative of morior"],
                "Future indicative (3rd sg.) of deponent morior ('shall not die')",
                "Yes! 3rd-io deponent morior has present moritur vs. future morietur ('shall die').",
                "Notice the -e- vowel in mori-e-tur: 3rd-io future indicative.",
            ),
            make_choose(
                "l42_q3", "John 11:43",
                "Lazare, veni foras.",
                "Why does Lazarus end in -e here?",
                ["Vocative singular of a 2nd-declension -us noun (direct address)", "Ablative singular", "Locative singular", "Adverbial ending"],
                "Vocative singular of a 2nd-declension -us noun (direct address)",
                "Spot on! 2nd-declension -us nouns take -e in the vocative: Dominus -> Domine, Lazarus -> Lazare.",
                "Direct address of a 2nd-declension -us name always changes -us to -e.",
            ),
            make_choose(
                "l42_q4", "John 11:44",
                "Et statim prodiit qui fuerat mortuus",
                "What tense is fuerat mortuus?",
                ["Pluperfect ('who had been dead')", "Future ('who will be dead')", "Present ('who is dead')", "Imperfect subjunctive"],
                "Pluperfect ('who had been dead')",
                "Right! fuerat (pluperfect of sum) + mortuus emphasizes the prior completed state of death before prodiit ('came forth').",
                "fuerat is the pluperfect indicative of sum ('had been').",
            ),
            make_choose(
                "l42_q5", "John 11:44",
                "Solvite eum et sinite abire.",
                "What construction is sinite abire?",
                ["2nd-pl. imperative sinite ('let / allow!') + complementary infinitive abire ('to go away')", "Two present indicatives", "Passive participle + noun", "Ablative absolute"],
                "2nd-pl. imperative sinite ('let / allow!') + complementary infinitive abire ('to go away')",
                "Exactly! Solvite ('untie!') and sinite ('let/allow!') are both 2nd-pl. imperatives; abire is the infinitive 'to go away'.",
                "-te marks 2nd-plural imperatives; -re marks the present infinitive abire.",
            ),
            make_tiles(
                "l42_q6", "John 11:43",
                "Lazarus, come forth.",
                "Assemble Jesus's command at the tomb in John 11:43:",
                ["foras.", "Lazare,", "veni"],
                ["Lazare,", "veni", "foras."],
                "Powerful! Lazare, veni foras.",
                "Vocative Lazare, + imperative veni + adverb foras.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 43: John 12:1–50 — Passive Fut. Perf., Defective odi & fero
    # ------------------------------------------------------------------
    {
        "id": "43",
        "verses": "John 12:1–50",
        "title": "nisi granum frumenti ... mortuum fuerit “unless a grain of wheat dies”",
        "about": "Passive Future Perfect (exaltatus fuero), Defective odi & Irregular fero",
        "specs": [(12, [24, 25, 32, 46])],
        "words": [
            ["granum, -i (n.)", "grain, seed"],
            ["frumentum, -i (n.)", "wheat, grain"],
            ["cado, -ere, cecidi, casum", "to fall"],
            ["affero, afferre, attuli, allatum", "to bring, bear, produce (ad + fero)"],
            ["fructus, -us (m.)", "fruit (4th declension)"],
            ["odi, odisse", "to hate (defective: perfect form = present meaning)"],
            ["exalto, -are, -avi, -atum", "to lift up, exalt"],
        ],
        "chartExtra": [
            {
                "value": "odi-fero",
                "label": "Defective odi & Irregular affero",
                "columns": ["Verb", "Form in John 12", "Grammar & Meaning"],
                "rows": [
                    ["odi, odisse", "qui odit animam suam (12:25)", "Perfect form, PRESENT meaning ('he who hates')"],
                    ["affero (< ad+fero)", "multum fructum affert (12:25)", "Athematic 3rd sg. (fert, not *ferit: 'bears')"],
                    ["exalto (pass. fut. perf.)", "si exaltatus fuero (12:32)", "1st sg. passive future perfect ('if I am lifted up')"],
                ],
                "note": "odi ('I hate') and memini ('I remember') only exist in the perfect system, so their perfect forms translate as present (odit = 'hates'), pluperfect as imperfect, and future perfect as future.",
            }
        ],
        "rules": [
            {
                "title": "Defective Verb odi (Perfect Form = Present Meaning)",
                "rule": "The verb odi, odisse has no present stem; its perfect form carries present meaning: qui amat animam suam, perdet eam; et qui odit animam suam in hoc mundo, in vitam æternam custodit eam ('he who hates his life...', John 12:25).",
            },
            {
                "title": "Irregular fero & Passive Future Perfect",
                "rule": "fero and its compounds drop the thematic vowel in 2nd/3rd sg. (fert / affert, 'bears'). In John 12:32, si exaltatus fuero a terra, omnia traham ad meipsum pairs 1st-sg. passive future perfect (exaltatus fuero) with 1st-sg. future (traham).",
            },
        ],
        "practiceTitle": "Practice: Passive Fut. Perf., odi & affero (John 12:1–50)",
        "practice": [
            make_choose(
                "l43_q1", "John 12:25",
                "et qui odit animam suam in hoc mundo",
                "Although odit looks like a perfect tense form, how must it be translated?",
                ["Present tense ('he who hates'), because odi is a defective verb", "Past tense ('he who hated')", "Future tense ('he who will hate')", "Passive ('he who is hated')"],
                "Present tense ('he who hates'), because odi is a defective verb",
                "Correct! Defective odi uses perfect forms for present meaning, parallel to present amat right before it.",
                "Notice the parallel in John 12:25: qui amat ... et qui odit — both translate as present!",
            ),
            make_choose(
                "l43_q2", "John 12:32",
                "Et ego, si exaltatus fuero a terra, omnia traham ad meipsum.",
                "What tense and voice is exaltatus fuero?",
                ["1st-person singular passive future perfect ('if I shall have been lifted up')", "1st-person singular active imperfect", "3rd-person singular passive perfect", "Present passive infinitive"],
                "1st-person singular passive future perfect ('if I shall have been lifted up')",
                "Yes! Perfect passive participle exaltatus + fuero (1st-sg. fut. perf. of sum) = passive future perfect.",
                "Break down exaltatus (pass. ptcp.) + fuero (1st-sg. fut. perf. of sum).",
            ),
            make_choose(
                "l43_q3", "John 12:25",
                "si autem mortuum fuerit, multum fructum affert.",
                "What irregular verb is affert?",
                ["3rd-sg. present active indicative of affero (ad + fero, 'brings / bears')", "Future indicative of affero", "Perfect indicative of affero", "Passive indicative of affero"],
                "3rd-sg. present active indicative of affero (ad + fero, 'brings / bears')",
                "Spot on! fero drops its connecting vowel in 2nd/3rd sg.: fero, fers, fert -> affert ('bears').",
                "Remember fero, fers, fert (athematic present) -> compound affert ('bears').",
            ),
            make_choose(
                "l43_q4", "John 12:24",
                "nisi granum frumenti cadens in terram, mortuum fuerit",
                "Why is mortuum neuter singular here?",
                ["It agrees with the neuter noun granum ('grain')", "It is an adverb", "It agrees with terram", "It is an accusative masculine"],
                "It agrees with the neuter noun granum ('grain')",
                "Right! granum, -i is neuter singular, so its participle mortuum is neuter singular.",
                "Participles in compound tenses always agree in gender, number, and case with their subject (granum, n. sg.).",
            ),
            make_choose(
                "l43_q5", "John 12:46",
                "Ego lux in mundum veni, ut omnis qui credit in me, in tenebris non maneat.",
                "Why is maneat in the present subjunctive?",
                ["Negative purpose clause (ut ... non + subjunctive: 'so that he may not remain')", "Indirect question", "Ablative absolute", "Present indicative of maneo"],
                "Negative purpose clause (ut ... non + subjunctive: 'so that he may not remain')",
                "Correct! maneo (2nd conj.) has present indicative manet vs. present subjunctive maneat ('may not remain').",
                "ut ... non maneat after veni ('I have come') expresses purpose with present subjunctive.",
            ),
            make_tiles(
                "l43_q6", "John 12:32",
                "if I be lifted up from the earth, I will draw all things to myself.",
                "Assemble Jesus's prophecy in John 12:32:",
                ["traham", "si", "a", "omnia", "exaltatus", "terra,", "fuero", "ad", "meipsum."],
                ["si", "exaltatus", "fuero", "a", "terra,", "omnia", "traham", "ad", "meipsum."],
                "Superb! si exaltatus fuero a terra, omnia traham ad meipsum.",
                "Condition si exaltatus fuero a terra, then main clause omnia traham ad meipsum.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 44: John 13:1–38 — Substantive ut-Clauses & Reciprocal Pronouns
    # ------------------------------------------------------------------
    {
        "id": "44",
        "verses": "John 13:1–38",
        "title": "Mandatum novum do vobis “a new commandment I give you”",
        "about": "Substantive ut-Clauses (Mandatum ... ut diligatis), debeo & Reciprocals",
        "specs": [(13, [14, 15, 34, 35])],
        "words": [
            ["lavo, -are, lavi, lautum", "to wash"],
            ["pes, pedis (m.)", "foot"],
            ["debeo, -ere, -ui, -itum", "ought, must, owe (+ infinitive)"],
            ["exemplum, -i (n.)", "example, pattern"],
            ["quemadmodum ... ita", "just as ... so"],
            ["invicem", "one another, mutually, in turn"],
            ["dilectio, -onis (f.)", "love, charity"],
        ],
        "chartExtra": [
            {
                "value": "subst-ut",
                "label": "Substantive ut-Clauses & Reciprocal Expressions",
                "columns": ["Expression", "Vulgate Example", "Meaning"],
                "rows": [
                    ["Mandatum ... ut + subj.", "Mandatum novum do vobis: ut diligatis invicem (13:34)", "a new commandment ... that you love one another"],
                    ["alter alterius", "alter alterius lavare pedes (13:14)", "to wash one another's feet (lit. 'the one of the other')"],
                    ["invicem / ad invicem", "diligatis invicem (13:34); ad invicem (13:35)", "one another / toward one another"],
                    ["debeo + inf.", "vos debetis ... lavare (13:14)", "you ought to wash"],
                ],
                "note": "In John 13:34, ut diligatis invicem is a substantive (noun) clause explaining the content of Mandatum novum ('namely, that you love one another').",
            }
        ],
        "rules": [
            {
                "title": "Substantive (Appositive) ut + Subjunctive",
                "rule": "After a noun like mandatum ('commandment') or exemplum ('example'), an ut + subjunctive clause spells out its content: Mandatum novum do vobis: ut diligatis invicem ('that you love one another', John 13:34).",
            },
            {
                "title": "Reciprocal 'One Another': alter alterius & invicem",
                "rule": "Latin expresses mutual action either with doubled alter (alter alterius lavare pedes, 'wash one another's feet', 13:14) or the adverb invicem ('mutually / one another', 13:34–35).",
            },
        ],
        "practiceTitle": "Practice: Substantive ut-Clauses & Reciprocals (John 13:1–38)",
        "practice": [
            make_choose(
                "l44_q1", "John 13:34",
                "Mandatum novum do vobis: ut diligatis invicem",
                "What mood and person is diligatis?",
                ["2nd-person plural present active subjunctive ('that you love')", "2nd-person plural present indicative", "2nd-person plural future indicative", "2nd-person plural imperfect indicative"],
                "2nd-person plural present active subjunctive ('that you love')",
                "Correct! diligo (3rd conj.) has indicative diligitis vs. present subjunctive diligatis (with -a-).",
                "In 3rd conjugation, -i- (diligitis) is indicative, while -a- (diligatis) is present subjunctive.",
            ),
            make_choose(
                "l44_q2", "John 13:14",
                "et vos debetis alter alterius lavare pedes.",
                "What does alter alterius literally mean here?",
                ["'The one [the feet] of the other' (i.e. 'one another's')", "'Another time'", "'Both of you'", "'Higher and higher'"],
                "'The one [the feet] of the other' (i.e. 'one another's')",
                "Yes! alter (nom. sg., 'one') + alterius (gen. sg., 'of the other') is classic Latin for reciprocal 'one another's'.",
                "Notice the case pair: alter (nominative) + alterius (genitive, -ius pronominal ending).",
            ),
            make_choose(
                "l44_q3", "John 13:15",
                "Exemplum enim dedi vobis, ut quemadmodum ego feci vobis, ita et vos faciatis.",
                "What correlative pair links the two halves of the ut-clause?",
                ["quemadmodum ... ita ('just as ... so')", "utrum ... an ('whether ... or')", "etiam ... si ('even ... if')", "nec ... nec ('neither ... nor')"],
                "quemadmodum ... ita ('just as ... so')",
                "Spot on! quemadmodum ('in what manner / just as') correlates with ita ('so / thus').",
                "Look for the pair framing ego feci and vos faciatis: quemadmodum ... ita.",
            ),
            make_choose(
                "l44_q4", "John 13:35",
                "In hoc cognoscent omnes quia discipuli mei estis, si dilectionem habueritis ad invicem.",
                "What tense is habueritis?",
                ["Future perfect indicative (2nd pl.) of habeo ('if you shall have / have love')", "Imperfect indicative of habeo", "Present subjunctive of habeo", "Pluperfect indicative of habeo"],
                "Future perfect indicative (2nd pl.) of habeo ('if you shall have / have love')",
                "Right! Perfect stem habu- + -eritis = future perfect 2nd pl., paired with future cognoscent ('all will know').",
                "habu- (perfect stem of habeo) + -eritis = future perfect 2nd plural.",
            ),
            make_choose(
                "l44_q5", "John 13:14",
                "Si ergo ego lavi pedes vestros ... et vos debetis ... lavare pedes.",
                "How do lavi and lavare differ in form?",
                ["lavi is 1st-sg. perfect active indicative ('I have washed'); lavare is present active infinitive ('to wash')", "lavi is imperative; lavare is imperfect", "Both are infinitives", "lavi is passive; lavare is active"],
                "lavi is 1st-sg. perfect active indicative ('I have washed'); lavare is present active infinitive ('to wash')",
                "Exactly! lavo, lavare, lavi -> lavi ('I have washed') vs. complementary infinitive lavare after debetis ('you ought to wash').",
                "-i marks 1st-sg. perfect indicative (lavi); -re marks present active infinitive (lavare).",
            ),
            make_tiles(
                "l44_q6", "John 13:34",
                "A new commandment I give to you: that you love one another.",
                "Assemble the New Commandment in John 13:34:",
                ["do", "Mandatum", "invicem.", "novum", "ut", "vobis:", "diligatis"],
                ["Mandatum", "novum", "do", "vobis:", "ut", "diligatis", "invicem."],
                "Beautiful! Mandatum novum do vobis: ut diligatis invicem.",
                "Main clause Mandatum novum do vobis: then substantive ut diligatis invicem.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 45: John 14:1–15:27 — Passive Jussive & Ablative of Comparison
    # ------------------------------------------------------------------
    {
        "id": "45",
        "verses": "John 14:1–15:27",
        "title": "Ego sum via, et veritas, et vita “I am the way, the truth, and the life”",
        "about": "Passive Jussive Subjunctive (Non turbetur) & Ablative of Comparison",
        "specs": [(14, [1, 6, 27]), (15, [1, 5, 13])],
        "words": [
            ["turbo, -are, -avi, -atum", "to trouble, disturb, agitate"],
            ["cor, cordis (n.)", "heart"],
            ["via, -æ (f.)", "way, road, path"],
            ["relinquo, -ere, reliqui, relictum", "to leave behind"],
            ["formido, -are, -avi", "to fear, be afraid"],
            ["vitis, vitis (f.)", "vine"],
            ["palmes, palmitis (m.)", "branch (of a vine)"],
        ],
        "chartExtra": [
            {
                "value": "comp-abl",
                "label": "Comparatives & Ablative of Comparison",
                "columns": ["Positive", "Comparative", "Vulgate Example"],
                "rows": [
                    ["magnus (great)", "major, majus (greater)", "Majorem hac dilectionem (15:13)"],
                    ["bonus (good)", "melior, melius (better)", "melius est"],
                    ["multus (much)", "plus, pluris (more)", "diligis me plus his? (21:15)"],
                ],
                "note": "Instead of quam ('than') + nominative/accusative, Latin often puts the thing compared directly into the ablative case: Majorem hac dilectionem ('love greater than this', 15:13) and plus his ('more than these', 21:15).",
            }
        ],
        "rules": [
            {
                "title": "Negative Jussive Subjunctive (Passive & Active)",
                "rule": "In Non turbetur cor vestrum, neque formidet ('Let not your heart be troubled, nor let it be afraid', John 14:27), turbetur is 3rd-sg. present passive subjunctive and formidet is 3rd-sg. present active subjunctive, both issuing gentle commands.",
            },
            {
                "title": "Ablative of Comparison (No quam Needed)",
                "rule": "With a comparative adjective like major ('greater'), the standard of comparison can appear in the bare ablative without quam: Majorem hac dilectionem nemo habet ('Greater love than this no one has', John 15:13; hac = abl. sg. f. 'than this').",
            },
        ],
        "practiceTitle": "Practice: Passive Jussive & Ablative of Comparison (John 14:1–15:27)",
        "practice": [
            make_choose(
                "l45_q1", "John 14:1",
                "Non turbetur cor vestrum.",
                "What mood and voice is turbetur?",
                ["3rd-person singular present passive subjunctive (jussive: 'let it not be troubled')", "3rd-person singular present active indicative", "3rd-person singular future passive", "3rd-person singular imperfect passive"],
                "3rd-person singular present passive subjunctive (jussive: 'let it not be troubled')",
                "Correct! 1st-conjugation turbo -> passive indicative turbatur vs. passive jussive subjunctive turbetur ('let it be troubled').",
                "In 1st conjugation, -e- (turbetur) replaces -a- (turbatur) to form the present subjunctive.",
            ),
            make_choose(
                "l45_q2", "John 15:13",
                "Majorem hac dilectionem nemo habet",
                "What case and function is hac ('than this')?",
                ["Ablative of comparison with the comparative adjective Majorem ('greater than this')", "Nominative singular feminine", "Accusative direct object", "Dative of indirect object"],
                "Ablative of comparison with the comparative adjective Majorem ('greater than this')",
                "Spot on! Comparative Majorem + bare ablative hac = 'greater than this' (no quam needed).",
                "Look at comparative Majorem paired with ablative feminine hac (agreeing in gender with dilectionem).",
            ),
            make_choose(
                "l45_q3", "John 14:1",
                "Creditis in Deum, et in me credite.",
                "How does the second verb (credite) differ from the first (Creditis)?",
                ["Creditis is 2nd-pl. present indicative ('you believe'); credite is 2nd-pl. imperative ('believe!')", "Both are imperatives", "credite is past tense", "Creditis is singular and credite is plural"],
                "Creditis is 2nd-pl. present indicative ('you believe'); credite is 2nd-pl. imperative ('believe!')",
                "Yes! -tis is 2nd-pl. indicative ('you believe'), while -te is 2nd-pl. imperative ('believe!').",
                "Compare the endings: -tis (indicative 'you believe') vs. -te (imperative 'believe!').",
            ),
            make_choose(
                "l45_q4", "John 15:5",
                "hic fert fructum multum, quia sine me nihil potestis facere.",
                "What tense and verb is fert?",
                ["3rd-sg. present active indicative of irregular fero ('bears / brings forth')", "Perfect indicative of fero", "Future indicative of fero", "Imperfect subjunctive of fero"],
                "3rd-sg. present active indicative of irregular fero ('bears / brings forth')",
                "Right! fero, fers, fert — one of Latin's core irregular verbs.",
                "fert is the 3rd-sg. present of fero, ferre ('to bear, carry').",
            ),
            make_choose(
                "l45_q5", "John 14:27",
                "Non turbetur cor vestrum, neque formidet.",
                "Why is cor paired with vestrum (neuter) instead of vester (masculine)?",
                ["cor, cordis ('heart') is a 3rd-declension neuter noun", "vestrum is accusative masculine", "cor is plural", "vestrum is an adverb"],
                "cor, cordis ('heart') is a 3rd-declension neuter noun",
                "Exactly! cor, cordis (n.) is neuter singular, so vestrum agrees in neuter nominative singular.",
                "3rd-declension cor, cordis is neuter, requiring neuter vestrum.",
            ),
            make_tiles(
                "l45_q6", "John 14:6",
                "I am the way, and the truth, and the life.",
                "Assemble Jesus's famous declaration in John 14:6:",
                ["veritas,", "Ego", "et", "via,", "vita.", "sum", "et"],
                ["Ego", "sum", "via,", "et", "veritas,", "et", "vita."],
                "Memorable! Ego sum via, et veritas, et vita.",
                "Start with Ego sum + via, et veritas, et vita.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 46: John 16:1–17:26 — Semi-Deponent confido & High Priestly Prayer
    # ------------------------------------------------------------------
    {
        "id": "46",
        "verses": "John 16:1–17:26",
        "title": "ego vici mundum “I have overcome the world”",
        "about": "Semi-Deponent confido, Perfect vici & Purpose/Epexegetical ut in John 17",
        "specs": [(16, [33]), (17, [3, 17, 21])],
        "words": [
            ["pressura, -æ (f.)", "tribulation, distress, pressure"],
            ["confido, -ere, confisus sum", "to trust, have confidence (semi-deponent)"],
            ["vinco, -ere, vici, victum", "to conquer, overcome, win"],
            ["solus, -a, -um", "alone, only (gen. solius, dat. soli)"],
            ["sanctifico, -are, -avi, -atum", "to sanctify, make holy"],
            ["verus, -a, -um", "true, genuine"],
            ["mitto, -ere, misi, missum", "to send"],
        ],
        "chartExtra": [
            {
                "value": "john17-ut",
                "label": "The Chain of ut-Clauses in John 16–17",
                "columns": ["Verse", "ut-Clause", "Function"],
                "rows": [
                    ["16:33", "ut in me pacem habeatis", "Purpose ('that in me you may have peace')"],
                    ["17:3", "Hæc est vita æterna: ut cognoscant te", "Epexegetical ('namely, that they may know you')"],
                    ["17:21", "ut omnes unum sint ... ut credat mundus", "Nested purpose ('that all may be one ... that the world may believe')"],
                ],
                "note": "Notice how John 17 stacks present subjunctives (cognoscant, sint, credat) under ut to express the ultimate purpose and definition of eternal life.",
            }
        ],
        "rules": [
            {
                "title": "Semi-Deponent Verbs (confido, confidere, confisus sum)",
                "rule": "A semi-deponent verb has active forms in the present system (confidite, 'take heart / have confidence!', John 16:33) but passive-looking forms in the perfect system (confisus sum, 'I trusted').",
            },
            {
                "title": "Vowel-Length Perfects (vinco -> vici)",
                "rule": "Many 3rd-conjugation verbs form the perfect by dropping a nasal (-n-) and lengthening the stem vowel: vinco ('conquer') -> vici ('I have conquered', John 16:33); relinquo -> reliqui (14:27).",
            },
        ],
        "practiceTitle": "Practice: Semi-Deponents, vinco & John 17 ut-Clauses (John 16–17)",
        "practice": [
            make_choose(
                "l46_q1", "John 16:33",
                "sed confidite, ego vici mundum.",
                "What tense and verb is vici?",
                ["1st-person singular perfect active indicative of vinco ('I have overcome')", "1st-person singular present indicative of vivo", "Imperative of video", "Perfect indicative of venio"],
                "1st-person singular perfect active indicative of vinco ('I have overcome')",
                "Correct! vinco, vincere, vici, victum ('conquer, overcome') — contrast vivo -> vixi ('I lived') and venio -> veni ('I came').",
                "Watch the three famous look-alike perfects: veni (venio), vidi (video), vici (vinco)!",
            ),
            make_choose(
                "l46_q2", "John 16:33",
                "In mundo pressuram habebitis: sed confidite",
                "What grammatical form is confidite?",
                ["2nd-person plural present active imperative ('be of good cheer / have confidence!')", "2nd-person plural future indicative", "3rd-person singular perfect indicative", "Present active infinitive"],
                "2nd-person plural present active imperative ('be of good cheer / have confidence!')",
                "Yes! Because confido is semi-deponent, its present system (including imperative confidite) is active in form.",
                "-ite is the 2nd-pl. imperative of 3rd-conjugation confido.",
            ),
            make_choose(
                "l46_q3", "John 17:3",
                "Hæc est autem vita æterna: ut cognoscant te, solum Deum verum",
                "How does the ut-clause function after Hæc est autem vita æterna?",
                ["Epexegetical / substantive clause defining what 'this' (Hæc) is ('namely, that they may know you')", "Temporal clause ('when they know')", "Concessive clause ('although they know')", "Indirect question"],
                "Epexegetical / substantive clause defining what 'this' (Hæc) is ('namely, that they may know you')",
                "Spot on! Hæc points forward to the substantive ut-clause defining eternal life.",
                "Look at Hæc est vita æterna: ut ... — the ut-clause explains what 'this' means.",
            ),
            make_choose(
                "l46_q4", "John 17:21",
                "ut omnes unum sint ... ut credat mundus, quia tu me misisti.",
                "What mood and tense are sint and credat?",
                ["Present active subjunctive (3rd pl. of sum; 3rd sg. of credo)", "Present indicative", "Imperfect subjunctive", "Future indicative"],
                "Present active subjunctive (3rd pl. of sum; 3rd sg. of credo)",
                "Right! sum -> sint (pres. subj. 3rd pl.), credo -> credat (pres. subj. 3rd sg.), both governed by ut.",
                "sint (from sum) and credat (from credo, with -a-) are present subjunctives after ut.",
            ),
            make_choose(
                "l46_q5", "John 17:17",
                "Sanctifica eos in veritate. Sermo tuus veritas est.",
                "What form is Sanctifica?",
                ["2nd-person singular present active imperative of sanctifico ('Sanctify!')", "3rd-person singular present indicative", "Perfect passive participle", "Nominative feminine noun"],
                "2nd-person singular present active imperative of sanctifico ('Sanctify!')",
                "Exactly! 1st-conjugation sanctifico, sanctificare -> bare stem Sanctifica ('Sanctify!').",
                "Strip -re from sanctificare to form the 2nd-sg. imperative Sanctifica.",
            ),
            make_tiles(
                "l46_q6", "John 16:33",
                "but have confidence, I have overcome the world.",
                "Assemble the triumphant close of John 16:33:",
                ["vici", "sed", "mundum.", "confidite,", "ego"],
                ["sed", "confidite,", "ego", "vici", "mundum."],
                "Triumphant! sed confidite, ego vici mundum.",
                "Start with sed confidite, then ego vici mundum.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 47: John 18:1–40 — Contrary-to-Fact Conditions & Imperfect Passive Subjunctive
    # ------------------------------------------------------------------
    {
        "id": "47",
        "verses": "John 18:1–40",
        "title": "Quid est veritas? “what is truth?”",
        "about": "Present Contrary-to-Fact Conditions (Si esset ... decertarent) & Passive Subjunctive",
        "specs": [(18, [36, 37, 38])],
        "words": [
            ["regnum, -i (n.)", "kingdom, kingship"],
            ["minister, ministri (m.)", "attendant, servant, officer"],
            ["utique", "certainly, surely, indeed"],
            ["decerto, -are, -avi", "to fight, contend earnestly"],
            ["trado, -ere, tradidi, traditum", "to hand over, deliver up, betray"],
            ["hinc", "from here, from this place"],
            ["causa, -æ (f.)", "cause, charge, legal case"],
        ],
        "chartExtra": [
            {
                "value": "ctf-cond",
                "label": "Contrary-to-Fact Conditions & Imperfect Passive Subjunctive",
                "columns": ["Clause", "Latin (John 18:36)", "Mood & Tense"],
                "rows": [
                    ["Protasis (If-clause)", "Si ex hoc mundo esset regnum meum", "Imperfect subjunctive (present CTF)"],
                    ["Apodosis (Then-clause)", "ministri mei utique decertarent", "Imperfect subjunctive ('would be fighting')"],
                    ["Negative Purpose", "ut non traderer Judæis", "1st-sg. imperfect passive subjunctive ('that I not be handed over')"],
                ],
                "note": "To form the imperfect passive subjunctive, take the present active infinitive and add passive endings: tradere + -r = traderer ('that I might be handed over').",
            }
        ],
        "rules": [
            {
                "title": "Present Contrary-to-Fact Condition (Si + Impf. Subj. ... Impf. Subj.)",
                "rule": "John 18:36 is a textbook present contrary-to-fact condition: Si ex hoc mundo esset regnum meum, ministri mei utique decertarent ('If my kingdom were of this world, my servants would surely be fighting'). Both halves use the imperfect subjunctive because the premise is false.",
            },
            {
                "title": "Imperfect Passive Subjunctive (Infinitive + -r, -ris, -tur)",
                "rule": "Adding passive endings (-r, -ris, -tur, -mur, -mini, -ntur) to the present active infinitive yields the imperfect passive subjunctive: tradere + -r = traderer ('so that I might not be handed over to the Jews', John 18:36).",
            },
        ],
        "practiceTitle": "Practice: Contrary-to-Fact Conditions & Passive Subjunctive (John 18)",
        "practice": [
            make_choose(
                "l47_q1", "John 18:36",
                "Si ex hoc mundo esset regnum meum, ministri mei utique decertarent",
                "What type of conditional sentence is Si ... esset ... decertarent?",
                ["Present contrary-to-fact condition ('If my kingdom were ..., my servants would fight')", "Future more vivid condition", "Simple present fact", "Past contrary-to-fact condition"],
                "Present contrary-to-fact condition ('If my kingdom were ..., my servants would fight')",
                "Correct! Imperfect subjunctive in both clauses (esset ... decertarent) signals a condition contrary to present fact.",
                "Imperfect subjunctive in both if-clause and then-clause = present contrary-to-fact.",
            ),
            make_choose(
                "l47_q2", "John 18:36",
                "ut non traderer Judæis",
                "What person, tense, mood, and voice is traderer?",
                ["1st-person singular imperfect passive subjunctive of trado ('that I might not be handed over')", "3rd-person singular present active indicative", "1st-person singular future active", "Present active infinitive"],
                "1st-person singular imperfect passive subjunctive of trado ('that I might not be handed over')",
                "Spot on! Present infinitive tradere + 1st-sg. passive ending -r = traderer.",
                "Look at tradere (infinitive) + -r (1st-sg. passive) = imperfect passive subjunctive.",
            ),
            make_choose(
                "l47_q3", "John 18:37",
                "Ego in hoc natus sum, et ad hoc veni in mundum, ut testimonium perhibeam veritati",
                "Why is veritati in the dative case?",
                ["Indirect object with testimonium perhibeam ('bear witness TO the truth')", "Ablative of means", "Genitive of possession", "Nominative subject"],
                "Indirect object with testimonium perhibeam ('bear witness TO the truth')",
                "Yes! 3rd-declension veritas, veritatis -> dative singular veritati ('to the truth').",
                "-i is the 3rd-declension dative singular ending: 'bear witness to the truth'.",
            ),
            make_choose(
                "l47_q4", "John 18:38",
                "Et cum hoc dixisset, iterum exivit ad Judæos",
                "What tense and mood is dixisset?",
                ["Pluperfect active subjunctive (3rd sg.) of dico ('when he had said this')", "Imperfect subjunctive of dico", "Future perfect indicative of dico", "Present subjunctive of dico"],
                "Pluperfect active subjunctive (3rd sg.) of dico ('when he had said this')",
                "Right! Perfect infinitive dixisse + -t = dixisset in a cum-circumstantial clause.",
                "Spot -isse- inside dixisset: pluperfect subjunctive.",
            ),
            make_choose(
                "l47_q5", "John 18:38",
                "Ego nullam invenio in eo causam.",
                "Why are nullam and causam separated by three words?",
                ["Latin word order freely separates adjective and noun (hyperbaton) for emphasis on nullam ('NO charge at all')", "nullam modifies Ego", "causam is a verb", "It is a printing error"],
                "Latin word order freely separates adjective and noun (hyperbaton) for emphasis on nullam ('NO charge at all')",
                "Exactly! Inflected endings (-am ... -am) let Latin place emphatic nullam early and causam at the end without ambiguity.",
                "Match the feminine accusative singular endings: nullam ... causam ('no charge').",
            ),
            make_tiles(
                "l47_q6", "John 18:36",
                "My kingdom is not of this world.",
                "Assemble Jesus's reply to Pilate in John 18:36:",
                ["non", "Regnum", "de", "meum", "mundo.", "est", "hoc"],
                ["Regnum", "meum", "non", "est", "de", "hoc", "mundo."],
                "Clear and exact! Regnum meum non est de hoc mundo.",
                "Subject Regnum meum + non est + prepositional phrase de hoc mundo.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 48: John 19:1–42 — Ablative Absolute (PPP), Consummatum est & Ecce
    # ------------------------------------------------------------------
    {
        "id": "48",
        "verses": "John 19:1–42",
        "title": "Consummatum est “it is finished”",
        "about": "Ablative Absolute with Perfect Passive Participle (inclinato capite) & Perfect Passive",
        "specs": [(19, [5, 19, 26, 27, 30])],
        "words": [
            ["ecce", "behold! look! (+ nominative)"],
            ["corona, -æ (f.)", "crown, wreath"],
            ["crux, crucis (f.)", "cross"],
            ["acetum, -i (n.)", "vinegar, sour wine"],
            ["consummo, -are, -avi, -atum", "to complete, finish, accomplish"],
            ["inclino, -are, -avi, -atum", "to bow, incline, bend down"],
            ["caput, capitis (n.)", "head"],
        ],
        "chartExtra": [
            {
                "value": "ppp-abl-abs",
                "label": "Two Types of Ablative Absolute in John",
                "columns": ["Participle Type", "Vulgate Example", "Time Relative to Main Verb"],
                "rows": [
                    ["Present Active Ptcp.", "die festo mediante (7:14)", "Same time ('while the feast was halfway through')"],
                    ["Perfect Passive Ptcp.", "inclinato capite (19:30)", "Prior action ('having bowed his head' / 'with his head bowed')"],
                ],
                "note": "Because Latin has no perfect active participle for non-deponent verbs, it uses a passive Ablative Absolute (inclinato capite, lit. 'with his head having been bowed') to express 'bowing his head, he gave up his spirit'!",
            }
        ],
        "rules": [
            {
                "title": "Ablative Absolute with a Perfect Passive Participle",
                "rule": "Latin lacks a perfect active participle ('having bowed'), so it turns the phrase into an Ablative Absolute using the perfect passive participle: Et inclinato capite tradidit spiritum ('And having bowed his head, he gave up his spirit', John 19:30).",
            },
            {
                "title": "Impersonal / Neuter Perfect Passive (Consummatum est)",
                "rule": "Consummatum est ('It has been accomplished / It is finished', John 19:30) and Erat autem scriptum ('Now it had been written', John 19:19) use the neuter singular perfect passive participle with sum.",
            },
        ],
        "practiceTitle": "Practice: Ablative Absolute (PPP) & Consummatum est (John 19)",
        "practice": [
            make_choose(
                "l48_q1", "John 19:30",
                "Et inclinato capite tradidit spiritum.",
                "What grammatical construction is inclinato capite?",
                ["Ablative absolute with a perfect passive participle ('having bowed his head')", "Dative of possession", "Accusative direct object", "Vocative address"],
                "Ablative absolute with a perfect passive participle ('having bowed his head')",
                "Correct! inclinato (abl. sg. n. PPP) + capite (abl. sg. n. of caput) = Ablative Absolute.",
                "Both inclinato (-o) and capite (-e, 3rd decl. abl. sg.) are in the ablative case.",
            ),
            make_choose(
                "l48_q2", "John 19:30",
                "Cum ergo accepisset Jesus acetum, dixit: Consummatum est.",
                "What tense and voice is Consummatum est?",
                ["Perfect passive indicative (neuter singular: 'It is finished / has been accomplished')", "Present active indicative", "Future passive indicative", "Imperfect active indicative"],
                "Perfect passive indicative (neuter singular: 'It is finished / has been accomplished')",
                "Yes! Perfect passive participle consummatum + est = perfect passive indicative, rendering Greek tetelestai.",
                "PPP (-tum) + present est = perfect passive indicative.",
            ),
            make_choose(
                "l48_q3", "John 19:19",
                "Erat autem scriptum: Jesus Nazarenus, Rex Judæorum.",
                "How does Erat scriptum differ in tense from Consummatum est?",
                ["Erat scriptum is pluperfect passive ('it had been written / stood written'); Consummatum est is perfect passive", "Erat scriptum is future passive", "Both are present passive", "Erat scriptum is active"],
                "Erat scriptum is pluperfect passive ('it had been written / stood written'); Consummatum est is perfect passive",
                "Spot on! PPP + est = perfect passive; PPP + erat = pluperfect passive.",
                "Compare the auxiliary: est (perfect passive) vs. erat (pluperfect passive).",
            ),
            make_choose(
                "l48_q4", "John 19:5",
                "Exivit ergo Jesus portans coronam spineam ... Et dicit eis: Ecce homo.",
                "What participle form is portans ('wearing / carrying')?",
                ["Present active participle (nom. sg. m.) agreeing with Jesus", "Perfect passive participle", "Future active participle", "Gerund"],
                "Present active participle (nom. sg. m.) agreeing with Jesus",
                "Right! porto -> portans ('carrying/wearing'), agreeing with the nominative subject Jesus.",
                "The -ns ending marks the nominative singular present active participle.",
            ),
            make_choose(
                "l48_q5", "John 19:30",
                "Cum ergo accepisset Jesus acetum",
                "What tense and mood is accepisset?",
                ["Pluperfect active subjunctive (3rd sg.) of accipio ('when he had received')", "Imperfect subjunctive of accipio", "Future perfect indicative", "Present indicative"],
                "Pluperfect active subjunctive (3rd sg.) of accipio ('when he had received')",
                "Exactly! accipio, accipere, accepi -> perfect infinitive accepisse + -t = accepisset.",
                "Spot the -isse- marker in accepisset: pluperfect subjunctive after cum.",
            ),
            make_tiles(
                "l48_q6", "John 19:30",
                "It is finished. And bowing his head, he gave up the spirit.",
                "Assemble the final words of Jesus in John 19:30:",
                ["capite", "Consummatum", "tradidit", "Et", "est.", "inclinato", "spiritum."],
                ["Consummatum", "est.", "Et", "inclinato", "capite", "tradidit", "spiritum."],
                "Reverent and exact! Consummatum est. Et inclinato capite tradidit spiritum.",
                "Start with Consummatum est., then Et + Ablative Absolute inclinato capite + tradidit spiritum.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 49: John 20:1–21:25 — Passive Periphrastic, Indirect Statement & Syncopated nosti
    # ------------------------------------------------------------------
    {
        "id": "49",
        "verses": "John 20:1–21:25",
        "title": "Dominus meus et Deus meus “my Lord and my God”",
        "about": "Passive Periphrastic (scribendi sunt), Indirect Statement (Acc.+Inf.) & Syncopated nosti",
        "specs": [(20, [17, 28, 29, 31]), (21, [15, 17, 25])],
        "words": [
            ["tango, -ere, tetigi, tactum", "to touch"],
            ["beatus, -a, -um", "blessed, happy"],
            ["pasco, -ere, pavi, pastum", "to feed, pasture, tend"],
            ["agnus, -i (m.)", "lamb"],
            ["nosco, -ere, novi, notum", "to come to know; (perf.) know (nosti = novisti)"],
            ["arbitror, -ari, -atus sum", "to think, suppose, judge (deponent)"],
            ["capio, -ere, cepi, captum", "to contain, hold, take"],
        ],
        "chartExtra": [
            {
                "value": "periphrastic-oratio",
                "label": "Master-Level Latin in John 21:25",
                "columns": ["Construction", "John 21:25 Phrase", "Grammar & Meaning"],
                "rows": [
                    ["Future Less Vivid", "quæ si scribantur", "Present passive subj. ('if they should be written')"],
                    ["Indirect Statement (Acc.+Inf.)", "arbitror mundum capere posse", "Deponent verb + acc. subject mundum + inf. capere posse ('I think the world could contain')"],
                    ["Passive Periphrastic", "eos, qui scribendi sunt, libros", "Gerundive (-ndus) + sum = obligation/destiny ('the books that would have to be written')"],
                ],
                "note": "John 21:25 packs three crowning Latin constructions into a single majestic sentence — and you can now parse every single one of them!",
            }
        ],
        "rules": [
            {
                "title": "Indirect Statement (Accusative Subject + Infinitive) & Passive Periphrastic",
                "rule": "In John 21:25, nec ipsum arbitror mundum capere posse eos, qui scribendi sunt, libros, the verb of thinking arbitror ('I suppose') takes an Accusative subject (ipsum mundum) + Infinitive (capere posse, 'could contain'), while qui scribendi sunt uses the gerundive + sum (Passive Periphrastic: 'which would have to be written').",
            },
            {
                "title": "Syncopated Perfect nosti & diligo vs. amo",
                "rule": "In John 21:17, tu omnia nosti contracts novisti ('you know', perfect of nosco with present meaning). Notice also how Jerome mirrors Greek agapao/phileo with diligo ('esteem/love', 21:15) and amo ('love affectionately', 21:15, 17).",
            },
        ],
        "practiceTitle": "Practice: Passive Periphrastic, Indirect Statement & nosti (John 20–21)",
        "practice": [
            make_choose(
                "l49_q1", "John 21:25",
                "nec ipsum arbitror mundum capere posse eos, qui scribendi sunt, libros.",
                "What grammatical construction is ipsum mundum capere posse after arbitror?",
                ["Indirect statement (Accusative subject + Infinitive: 'that the world itself could contain')", "Ablative absolute", "Purpose clause", "Direct command"],
                "Indirect statement (Accusative subject + Infinitive: 'that the world itself could contain')",
                "Correct! Verbs of thinking (arbitror) take an accusative subject (ipsum mundum) and infinitive (capere posse).",
                "Look at arbitror ('I suppose') + accusative subject mundum + infinitive capere posse.",
            ),
            make_choose(
                "l49_q2", "John 21:25",
                "eos, qui scribendi sunt, libros",
                "What construction is scribendi sunt (gerundive + sum)?",
                ["Passive periphrastic expressing necessity/destiny ('which would have to be written')", "Genitive gerund", "Perfect passive indicative", "Present active participle"],
                "Passive periphrastic expressing necessity/destiny ('which would have to be written')",
                "Spot on! Gerundive scribendi (nom. pl. m. agreeing with qui / libros) + sunt = Passive Periphrastic!",
                "Gerundive (-ndus, -nda, -ndum) + sum = Passive Periphrastic ('must be / to be written').",
            ),
            make_choose(
                "l49_q3", "John 21:17",
                "Domine, tu omnia nosti, tu scis quia amo te.",
                "What form is nosti?",
                ["Syncopated (shortened) form of novisti (2nd-sg. perfect of nosco = 'you know')", "Present indicative of noceo", "Imperative of nosco", "Future indicative of nosco"],
                "Syncopated (shortened) form of novisti (2nd-sg. perfect of nosco = 'you know')",
                "Yes! Latin frequently contracts -vi- in perfects: novisti -> nosti ('you have come to know' = 'you know').",
                "novisti drops -vi- to become nosti ('you know').",
            ),
            make_choose(
                "l49_q4", "John 20:17",
                "Noli me tangere, nondum enim ascendi ad Patrem meum",
                "What grammatical form is Noli me tangere?",
                ["Singular prohibition (Noli + present infinitive: 'Do not touch me')", "Plural prohibition", "Passive infinitive", "Indirect statement"],
                "Singular prohibition (Noli + present infinitive: 'Do not touch me')",
                "Right! Singular imperative noli + present infinitive tangere = direct singular prohibition.",
                "noli (sg.) + infinitive tangere ('to touch') = 'do not touch'.",
            ),
            make_choose(
                "l49_q5", "John 21:15",
                "Simon Joannis, diligis me plus his?",
                "What case and function is his?",
                ["Ablative of comparison ('more than these')", "Dative of indirect object", "Nominative plural", "Accusative plural"],
                "Ablative of comparison ('more than these')",
                "Exactly! Comparative adverb plus + ablative plural his = 'more than these'.",
                "Compare Majorem hac (15:13) and plus his (21:15): both use the Ablative of Comparison!",
            ),
            make_tiles(
                "l49_q6", "John 20:28",
                "My Lord and my God.",
                "Assemble Thomas's confession in John 20:28:",
                ["et", "Dominus", "meus.", "Deus", "meus"],
                ["Dominus", "meus", "et", "Deus", "meus."],
                "Glorious! Dominus meus et Deus meus.",
                "Pair Dominus meus + et + Deus meus.",
            ),
        ],
    },
    # ------------------------------------------------------------------
    # LESSON 50: Final Review of the Gospel of John (Lessons I–XLIX)
    # ------------------------------------------------------------------
    {
        "id": "50",
        "verses": "John 1:1–21:25",
        "title": "Review of the Gospel of John (Lessons I–XLIX)",
        "about": "Capstone Synthesis: Reading the Entire Clementine Vulgate Gospel of John",
        "specs": [(1, [1, 14]), (3, [16]), (8, [58]), (14, [6]), (19, [30]), (20, [28, 31])],
        "words": [
            ["Verbum, -i (n.)", "Word (John 1:1, 1:14)"],
            ["caro, carnis (f.)", "flesh (John 1:14, 6:53)"],
            ["diligo, -ere, dilexi, dilectum", "to love (John 3:16, 13:34, 21:15)"],
            ["fio, fieri, factus sum", "to become, be made (John 1:14, 8:58)"],
            ["veritas, veritatis (f.)", "truth (John 8:32, 14:6, 18:38)"],
            ["vita, -æ (f.)", "life (John 1:4, 3:16, 11:25, 20:31)"],
        ],
        "chartExtra": [
            {
                "value": "capstone-john",
                "label": "Complete Latin Grammar Map (Lessons I–L)",
                "columns": ["Unit", "Chapters", "Core Grammar Mastered"],
                "rows": [
                    ["Lessons I–XX", "John 1", "5 Declensions, Present/Imperfect/Perfect Active, Pronouns, Prepositions"],
                    ["Lessons XXI–XXXI", "John 2–4", "Perfect Passive, Imperatives & Prohibitions, Futures, Present/Imperfect Subjunctive, Deponents"],
                    ["Lessons XXXII–XL", "John 5–9", "Pluperfect Subjunctive, Cum-Clauses, Future Perfect, Gerunds, Ablative Absolute, Indirect Questions, Jussives"],
                    ["Lessons XLI–L", "John 10–21", "Genitive Gerund, Contrary-to-Fact Conditions, Passive Subjunctive, PPP Ablative Absolute, Indirect Statement & Passive Periphrastic"],
                ],
                "note": "Congratulations! You have worked through the complete grammar of the Latin Vulgate Gospel of John from In principio erat Verbum (1:1) to the Epilogue (21:25).",
            }
        ],
        "rules": [
            {
                "title": "From the Prologue to the Epilogue",
                "rule": "John 20:31 states the purpose of the whole Gospel in one clean sentence: Hæc autem scripta sunt ut credatis, quia Jesus est Christus Filius Dei: et ut credentes, vitam habeatis in nomine ejus ('these are written that you may believe ... and that believing, you may have life in his name').",
            },
            {
                "title": "Next Step: Read Directly in the Study Bible",
                "rule": "You now know every core noun declension, verb conjugation, participle, subjunctive clause, and special construction in Jerome's Vulgate. Open the Latin Vulgate reader in Gallicantus to read whole chapters fluently with tap-to-parse support whenever you need it!",
            },
        ],
        "practiceTitle": "Capstone Review: The Whole Gospel of John (John 1:1–21:25)",
        "practice": [
            make_choose(
                "l50_q1", "John 1:14",
                "Et Verbum caro factum est, et habitavit in nobis",
                "Why is factum neuter singular while caro is feminine?",
                ["factum agrees with the neuter subject Verbum ('the Word was made flesh')", "caro is neuter", "factum is an adverb", "factum is accusative masculine"],
                "factum agrees with the neuter subject Verbum ('the Word was made flesh')",
                "Correct! Verbum (neuter nom. sg.) is the subject, so the perfect participle factum agrees with Verbum.",
                "Identify the subject: Verbum (neuter) -> factum est (neuter).",
            ),
            make_choose(
                "l50_q2", "John 3:16",
                "ut Filium suum unigenitum daret: ut omnis qui credit in eum, non pereat, sed habeat vitam æternam.",
                "Why is daret imperfect subjunctive while pereat and habeat are present subjunctive?",
                ["daret follows past dilexit (secondary sequence); pereat and habeat shift to vivid present subjunctive for ongoing eternal results", "daret is indicative and pereat is future", "pereat is past tense", "habeat is an imperative"],
                "daret follows past dilexit (secondary sequence); pereat and habeat shift to vivid present subjunctive for ongoing eternal results",
                "Brilliant! Sequence of tenses in action: past dilexit -> imperfect subjunctive daret ('gave'), followed by present subjunctives pereat / habeat ('may not perish, but have').",
                "Notice the shift from -re- (imperfect subj. daret) to -a- (present subj. pereat, habeat).",
            ),
            make_choose(
                "l50_q3", "John 18:36",
                "Si ex hoc mundo esset regnum meum, ministri mei utique decertarent ut non traderer Judæis",
                "Which three constructions appear in this single sentence?",
                ["Present contrary-to-fact condition + negative purpose clause + imperfect passive subjunctive", "Ablative absolute + gerund + future perfect", "Indirect question + vocative + imperative", "Passive periphrastic + comparative ablative + deponent"],
                "Present contrary-to-fact condition + negative purpose clause + imperfect passive subjunctive",
                "Spot on! Si esset ... decertarent (present CTF) + ut non traderer (negative purpose with impf. pass. subj.).",
                "Match each piece: Si esset...decertarent (CTF), ut non (neg. purpose), traderer (impf. pass. subj.).",
            ),
            make_choose(
                "l50_q4", "John 19:30",
                "Et inclinato capite tradidit spiritum.",
                "How does Latin express the prior active idea 'having bowed his head' here?",
                ["By an Ablative Absolute using a perfect passive participle (inclinato capite)", "By a present active participle", "By an indirect statement", "By a jussive subjunctive"],
                "By an Ablative Absolute using a perfect passive participle (inclinato capite)",
                "Yes! inclinato capite (literally 'with his head having been bowed') is classic Latin syntax.",
                "Both words are ablative singular neuter: inclinato (PPP) + capite (noun).",
            ),
            make_choose(
                "l50_q5", "John 20:31",
                "Hæc autem scripta sunt ut credatis ... et ut credentes, vitam habeatis in nomine ejus.",
                "Identify the forms scripta sunt, credatis, and credentes in order:",
                ["Perfect passive indicative; present active subjunctive; present active participle", "Present indicative; future indicative; perfect participle", "Imperfect passive; imperative; gerund", "Pluperfect passive; imperfect subjunctive; infinitive"],
                "Perfect passive indicative; present active subjunctive; present active participle",
                "Masterful! scripta sunt (perf. pass.), credatis (pres. subj. after ut), credentes (nom. pl. pres. act. ptcp.).",
                "Check each marker: scripta sunt (PPP + sunt), credatis (-a- pres. subj.), credentes (-nt- pres. ptcp.).",
            ),
            make_tiles(
                "l50_q6", "John 20:31",
                "These are written that you may believe that Jesus is the Christ.",
                "Assemble the purpose statement of the Gospel in John 20:31:",
                ["ut", "Hæc", "quia", "scripta", "credatis,", "sunt", "Jesus", "est", "Christus."],
                ["Hæc", "scripta", "sunt", "ut", "credatis,", "quia", "Jesus", "est", "Christus."],
                "Congratulations — you have completed all 50 lessons of the Latin Gospel of John Workbook!",
                "Start with Hæc scripta sunt + ut credatis, + quia Jesus est Christus.",
            ),
        ],
    },
]


def main():
    latlex, latmorph, ls_map = load_latin_lex_helpers()
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))

    unit_map_by_lesson = {row["lesson"]: row for row in wb["unitMap"]}
    for spec in LESSONS_SPEC:
        lid = spec["id"]
        passages = build_passages(spec["specs"], latlex, latmorph, ls_map)
        wb["lessons"][lid] = {
            "id": lid,
            "title": spec["title"],
            "verses": spec["verses"],
            "passages": passages,
            "words": spec["words"],
            "chartExtra": spec["chartExtra"],
            "rules": spec["rules"],
            "practiceTitle": spec["practiceTitle"],
            "practice": spec["practice"],
        }
        if lid not in wb["johnLessons"]:
            wb["johnLessons"].append(lid)
        rom = ROMAN[int(lid)]
        entry = {
            "lesson": rom,
            "verses": spec["verses"],
            "about": spec["about"],
            "status": "Ready",
        }
        if rom in unit_map_by_lesson:
            unit_map_by_lesson[rom].update(entry)
        else:
            wb["unitMap"].append(entry)
            unit_map_by_lesson[rom] = entry

    wb["johnLessons"] = sorted(wb["johnLessons"], key=lambda x: int(x))
    wb["title"] = "Reading John · Latin"
    wb["summary"] = (
        "Lessons I–L: Complete Gospel of John (John 1:1–21:25) in the Clementine Vulgate, "
        "grounded in Allen & Greenough (1903) and H. P. V. Nunn (1922)."
    )
    if isinstance(wb.get("sources"), dict):
        wb["sources"]["text"] = (
            "Lessons I–L (John 1:1–21:25). Latin text: Sixto-Clementine Vulgate (1592, public domain) "
            "with Douay-Rheims (1899). Grammar grounded in Allen & Greenough’s New Latin Grammar (1903, "
            "public domain) and H. P. V. Nunn’s Introduction to Ecclesiastical Latin (1922, public domain). "
            "Vocabulary verified against Lewis & Short and Whitaker’s Words."
        )

    errors, total_ex = audit_lessons(wb, 50)
    if errors:
        print("AUDIT FAILED:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))
    print(f"AUDIT Batch 3 PASSED: 50 total Latin lessons (1..50), {total_ex} total verified exercises, 0 errors.")


if __name__ == "__main__":
    main()
