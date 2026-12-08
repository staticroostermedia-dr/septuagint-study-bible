#!/usr/bin/env python3
"""
Align all Latin chartExtra notes and rules in workbook/data/latin_unit1.json
with Harper & Weidner's spare, matter-of-fact grammatical style (no cheerleading,
no editorializing, no exclamation-mark pep talk).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WB_PATH = os.path.join(ROOT, "workbook", "data", "latin_unit1.json")

NOTE_FIXES = {
    "4": "Allen & Greenough §184; Nunn §135. Formed from the present active infinitive (crēdere, perhibēre) + personal endings (-m, -s, -t, -mus, -tis, -nt).",
    "7": "Allen & Greenough §181. All Latin verbs, regular and irregular, use these six perfect active endings.",
    "9": "Allen & Greenough §147. Forms occurring in John 1: quod (1:3), cui (1:6), quæ (1:9), quī (1:12, 13, 15, 18), and quem (1:15).",
    "10": "",
    "11": "Allen & Greenough §190. Deponent verbs have passive forms (-or, -us est) with active meaning.",
    "13": "1st-conjugation present active forms occurring in John 1: baptīzō (1:26), baptīzās (1:25), baptīzat (1:33).",
    "14": "The tense sign -ba- marks the imperfect indicative (nesciēbam, stābat).",
    "17": "Pluperfect indicative = perfect stem + -eram, -erās, -erat, -erāmus, -erātis, -erant.",
    "18": "Allen & Greenough §181. 1st/2nd-conjugation future: active -bō/-bis/-bit; passive -bor/-beris/-bitur.",
    "19": "Singular imperative drops -re from the present infinitive (vidēre → vidē); plural adds -te (vidēte).",
    "20": "",
    "22": "2nd-person plural present active imperative adds -te to the stem (implete, haurite, ferte).",
    "23": "Allen & Greenough §450. Prohibitions are formed with nōlī (sg.) or nōlīte (pl.) + present infinitive.",
    "24": "templum is neuter; accusative singular 'this temple' is templum hoc.",
    "26": "Present subjunctive vowel shift: 1st conj. a → e (iūdicet, salvētur); 2nd conj. e → ea (habeat).",
    "27": "Impersonal oportet takes an accusative subject with a present infinitive (illum … crescere, me … minui).",
    "28": "3rd and 4th conjugations form the future indicative with -am, -ēs, -et (e.g. non sitiet).",
    "29": "With personal and reflexive pronouns, cum is enclitic and attached to the ablative pronoun (tecum, nobiscum).",
    "30": "Imperfect subjunctive = present active infinitive + personal endings (dēscenderet, sānāret).",
    "31": "",
    "39": "cum + subjunctive is circumstantial ('when'), causal ('since'), or concessive ('although'), determined by context (e.g. contrast with modo or tamen).",
    "40": "",
    "48": "Because non-deponent Latin verbs lack a perfect active participle, a passive ablative absolute (inclinato capite) expresses prior action ('having bowed his head').",
    "49": "John 21:25 combines a present passive subjunctive condition (si scribantur), an accusative + infinitive indirect statement (arbitror mundum capere posse), and a passive periphrastic (qui scribendi sunt).",
    "50": "",
}


def main():
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))
    for lid, new_note in NOTE_FIXES.items():
        charts = wb["lessons"][lid].get("chartExtra", [])
        if charts:
            charts[0]["note"] = new_note

    # Clean L18 rule[1], L28 rule[0], and L50 rule[1]
    wb["lessons"]["18"]["rules"][1]["rule"] = (
        "Deponent singular imperatives end in -re, identical in form to active infinitives: "
        "sequere (“follow”) from sequor, distinguishable from the infinitive sequī."
    )
    wb["lessons"]["28"]["rules"][0]["rule"] = (
        "Sitiet (“will thirst”) is 4th-conjugation future active (-am, -ēs, -et), "
        "contrasting with 1st/2nd-conjugation -bō, -bis, -bit (dabit, “will give”)."
    )
    wb["lessons"]["50"]["rules"][1] = {
        "title": "Subordination and Inflection in the Vulgate",
        "rule": (
            "In extended Latin periods, identify the main indicative verb first, then trace each subordinate "
            "clause by its mood and conjunction (ut, cum, nisi, antequam, utrum … an) or participial phrase "
            "(ablative absolute, accusative + infinitive, passive periphrastic)."
        ),
    }

    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))

    # Audit: verify 0 exclamation marks in chartExtra notes
    bad = []
    for k in wb["johnLessons"]:
        for c in wb["lessons"][k].get("chartExtra", []):
            n = c.get("note", "")
            if "!" in n or any(w in n.lower() for w in ["master these", "congratulations", "you have now", "easy"]):
                bad.append((k, n))
    assert not bad, f"Remaining editorializing notes: {bad}"
    print("TONE AUDIT PASSED: 0 cheerleading/editorial notes across all 50 Latin lessons.")


if __name__ == "__main__":
    main()
