#!/usr/bin/env python3
"""
Replace the 10 remaining 'Translate into English:' items (l21_3 .. l30_3) in
workbook/data/latin_unit1.json with form-driven grammar drills so ALL 50 Latin
lessons have ZERO scripture-guessable translation multiple-choice questions.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WB_PATH = os.path.join(ROOT, "workbook", "data", "latin_unit1.json")


def ch(eid, ref, latin, prompt, options, answer, yes, no):
    assert answer in options and len(options) == 4 and len(set(options)) == 4
    return {
        "id": eid, "kind": "choose", "ref": ref, "greek": latin,
        "prompt": prompt, "options": options, "answer": answer, "yes": yes, "no": no,
    }


REPLACEMENTS = {
    "l21_3": ch(
        "l21_3", "John 2:5",
        "Quodcumque dixerit vobis, facite.",
        "What tense is dixerit, and what mood is facite?",
        ["dixerit = future perfect indicative ('shall have said'); facite = 2nd-pl. imperative ('do!')",
         "dixerit = imperfect subjunctive; facite = present indicative",
         "dixerit = present indicative; facite = infinitive",
         "dixerit = pluperfect indicative; facite = 2nd-sg. imperative"],
        "dixerit = future perfect indicative ('shall have said'); facite = 2nd-pl. imperative ('do!')",
        "Correct! Perfect stem dix- + -erit = future perfect; facite (-te) = 2nd-pl. imperative.",
        "Spot dix-erit (future perfect) and faci-te (2nd-pl. imperative).",
    ),
    "l22_3": ch(
        "l22_3", "John 2:11",
        "Hoc signum fecit Jesus, et discipuli crediderunt in eum.",
        "Compare fecit and crediderunt: what tense do they share, and how do they differ in number?",
        ["Both are PERFECT active indicative: fecit = 3rd singular, crediderunt = 3rd plural",
         "Both are PRESENT active indicative: fecit = 3rd sg., crediderunt = 3rd pl.",
         "fecit is perfect; crediderunt is imperfect",
         "fecit is active; crediderunt is passive"],
        "Both are PERFECT active indicative: fecit = 3rd singular, crediderunt = 3rd plural",
        "Yes! Perfect stem + -it (3rd sg. fecit) vs. -erunt (3rd pl. crediderunt).",
        "Look at the universal perfect endings: -it (3rd sg.) and -erunt (3rd pl.).",
    ),
    "l23_3": ch(
        "l23_3", "John 2:14–16",
        "invenit in templo vendentes oves ... Auferte ista hinc.",
        "Identify the grammatical forms of vendentes and Auferte:",
        ["vendentes = acc. pl. present participle ('those selling'); Auferte = 2nd-pl. imperative ('take away!')",
         "vendentes = nom. sg. noun; Auferte = 3rd-pl. indicative",
         "vendentes = perfect passive participle; Auferte = infinitive",
         "vendentes = imperfect indicative; Auferte = 2nd-sg. imperative"],
        "vendentes = acc. pl. present participle ('those selling'); Auferte = 2nd-pl. imperative ('take away!')",
        "Spot on! vendentes (-nt-es, acc. pl. object of invenit) + athematic imperative Aufer-te (from aufero).",
        "-ntes is accusative plural present participle; -te is 2nd-pl. imperative.",
    ),
    "l24_3": ch(
        "l24_3", "John 2:21",
        "Ille autem dicebat de templo corporis sui.",
        "What tense is dicebat, and what case is corporis sui?",
        ["dicebat = imperfect indicative ('was speaking'); corporis sui = genitive singular ('of his body')",
         "dicebat = perfect indicative; corporis sui = ablative singular",
         "dicebat = future indicative; corporis sui = dative singular",
         "dicebat = present indicative; corporis sui = nominative plural"],
        "dicebat = imperfect indicative ('was speaking'); corporis sui = genitive singular ('of his body')",
        "Correct! -ba- marks imperfect indicative (dice-ba-t); 3rd-declension corpus -> genitive singular corporis.",
        "Spot -ba- in dicebat (imperfect) and -is in corporis (3rd-decl. genitive singular).",
    ),
    "l25_3": ch(
        "l25_3", "John 3:6",
        "Quod natum est ex carne, caro est; et quod natum est ex Spiritu, spiritus est.",
        "Why is natum neuter singular here, and what case are carne and Spiritu after ex?",
        ["natum agrees with neuter singular Quod ('that which'); carne (3rd) and Spiritu (4th) are both ABLATIVE singular",
         "natum agrees with caro; carne and Spiritu are accusative",
         "natum is masculine singular; carne and Spiritu are genitive",
         "natum is an adverb; carne and Spiritu are nominative"],
        "natum agrees with neuter singular Quod ('that which'); carne (3rd) and Spiritu (4th) are both ABLATIVE singular",
        "Yes! Neuter Quod -> natum est; ex always takes the ablative (3rd decl. -e, 4th decl. -u).",
        "Match neuter Quod with natum, and remember ex + ablative (carn-e, Spirit-u).",
    ),
    "l26_3": ch(
        "l26_3", "John 3:17",
        "ut salvetur mundus per ipsum.",
        "What tense, mood, and voice is salvetur ('that the world might be saved')?",
        ["3rd-sg. PRESENT PASSIVE SUBJUNCTIVE of salvo, salvare",
         "3rd-sg. present ACTIVE indicative of salvo",
         "3rd-sg. imperfect passive indicative",
         "3rd-sg. future active indicative"],
        "3rd-sg. PRESENT PASSIVE SUBJUNCTIVE of salvo, salvare",
        "Spot on! 1st-conjugation salvo changes -a- (salvatur) to -e- (salvetur) for the present passive subjunctive after ut.",
        "In 1st conjugation, -e- + -tur = present passive subjunctive.",
    ),
    "l27_3": ch(
        "l27_3", "John 3:35",
        "Pater diligit Filium: et omnia dedit in manu ejus.",
        "What declension and case is manu, and how do diligit and dedit differ in tense?",
        ["manu = 4th-decl. ablative singular; diligit = PRESENT ('loves'), dedit = PERFECT ('has given')",
         "manu = 2nd-decl. dative; both verbs are present",
         "manu = 3rd-decl. accusative; diligit = perfect, dedit = present",
         "manu = 4th-decl. nominative; both verbs are future"],
        "manu = 4th-decl. ablative singular; diligit = PRESENT ('loves'), dedit = PERFECT ('has given')",
        "Correct! manus -> ablative singular manu (-u); diligit (pres., perf. would be dilexit) vs. dedit (perf. of do).",
        "Check manu (-u = 4th abl.) and contrast present diligit with reduplicated perfect dedit.",
    ),
    "l28_3": ch(
        "l28_3", "John 4:10",
        "Si scires donum Dei ... tu forsitan petisses ab eo, et dedisset tibi aquam vivam.",
        "How do the tenses of scires and dedisset work together in this contrary-to-fact condition?",
        ["scires = imperfect subjunctive (present CTF: 'if you knew'); dedisset = pluperfect subjunctive (past CTF: 'he would have given')",
         "Both are present indicative",
         "scires = future indicative; dedisset = imperfect indicative",
         "scires = pluperfect subjunctive; dedisset = present subjunctive"],
        "scires = imperfect subjunctive (present CTF: 'if you knew'); dedisset = pluperfect subjunctive (past CTF: 'he would have given')",
        "Masterful! Present infinitive scire + -s = scires (impf. subj.); perfect infinitive dedisse + -t = dedisset (plup. subj.).",
        "Compare scire-s (imperfect subjunctive) with dedisse-t (pluperfect subjunctive).",
    ),
    "l29_3": ch(
        "l29_3", "John 4:24",
        "eos qui adorant eum, in spiritu et veritate oportet adorare.",
        "Why is eos in the ACCUSATIVE case before oportet adorare?",
        ["eos is the accusative subject of the infinitive adorare with impersonal oportet ('those who worship him must worship')",
         "eos is the direct object of adorant",
         "eos is a nominative plural subject",
         "eos is ablative after in"],
        "eos is the accusative subject of the infinitive adorare with impersonal oportet ('those who worship him must worship')",
        "Right! Impersonal oportet ('it is necessary') takes an accusative subject (eos) + infinitive (adorare).",
        "Remember the oportet pattern: Accusative subject (eos) + oportet + Infinitive (adorare).",
    ),
    "l30_3": ch(
        "l30_3", "John 4:50",
        "Credidit homo sermoni quem dixit ei Jesus, et ibat.",
        "What case is sermoni after Credidit, and what tense is ibat?",
        ["sermoni = DATIVE singular (credo takes the dative of the thing/person believed); ibat = imperfect indicative of eo ('went / was going')",
         "sermoni = genitive singular; ibat = perfect indicative",
         "sermoni = ablative singular; ibat = future indicative",
         "sermoni = nominative plural; ibat = present indicative"],
        "sermoni = DATIVE singular (credo takes the dative of the thing/person believed); ibat = imperfect indicative of eo ('went / was going')",
        "Spot on! credo governs the dative (sermoni, 3rd decl. -i), and i-ba-t is the 3rd-sg. imperfect of eo, ire.",
        "3rd-declension -i = dative singular (after credo); -ba- in ibat = imperfect indicative of eo.",
    ),
}


def main():
    wb = json.load(open(WB_PATH, "r", encoding="utf-8"))
    replaced = 0
    for k in wb["johnLessons"]:
        prac = wb["lessons"][k]["practice"]
        for i, ex in enumerate(prac):
            if ex["id"] in REPLACEMENTS:
                prac[i] = REPLACEMENTS[ex["id"]]
                replaced += 1

    assert replaced == len(REPLACEMENTS), f"Expected {len(REPLACEMENTS)} replacements, did {replaced}"

    # Final full audit across ALL 50 lessons
    seen = set()
    leftover_trans = 0
    for k in wb["johnLessons"]:
        for ex in wb["lessons"][k]["practice"]:
            eid = ex["id"]
            assert eid not in seen, f"Duplicate ID: {eid}"
            seen.add(eid)
            if ex["kind"] == "choose":
                assert ex["answer"] in ex["options"], f"Bad answer in {eid}"
                if "translate into english" in ex["prompt"].lower():
                    leftover_trans += 1
            elif ex["kind"] == "tiles":
                assert sorted(ex["tiles"]) == sorted(ex["target"]), f"Tiles mismatch in {eid}"

    assert leftover_trans == 0, f"Found {leftover_trans} leftover Translate-into-English items!"
    with open(WB_PATH, "w", encoding="utf-8") as f:
        json.dump(wb, f, ensure_ascii=False, separators=(",", ":"))
    print(f"FINAL AUDIT ALL 50 LATIN LESSONS PASSED: 0 Translate-into-English items, {len(seen)} total verified form-driven exercises!")


if __name__ == "__main__":
    main()
