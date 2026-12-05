#!/usr/bin/env python3
"""
Build two 5-lesson 'Learn the Lord's Prayer' mini-workbooks for Gallicantus Study Bible:
  1. workbook/data/lords_prayer_greek.json — Matthew 6:9–13 (Koine Greek, Harper & Weidner / Machen)
  2. workbook/data/lords_prayer_latin.json — Pater Noster (Ecclesiastical Latin, H. P. V. Nunn 1922)
"""
import json

OUT_GRC = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook/workbook/data/lords_prayer_greek.json"
OUT_LAT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook/workbook/data/lords_prayer_latin.json"


def tok(ref, pairs):
    return {"ref": ref, "tokens": [{"word": w, "gloss": g, "after": a} for (w, g, a) in pairs]}


def choose(qid, ref, src, options, answer, lang_name):
    return {
        "id": qid,
        "kind": "choose",
        "ref": ref,
        "greek": src,
        "prompt": "Translate into English:",
        "options": options,
        "answer": answer,
        "yes": f"Yes. {src} = {answer}",
        "no": f"Check the {lang_name}: {src} = {answer}",
    }


def tiles(qid, ref, english, target, clauses, lang_name):
    nt = [w.lower() for w in target]
    joined = " ".join(target)
    return {
        "id": qid,
        "kind": "tiles",
        "ref": ref,
        "english": f"“{english}”",
        "prompt": f"Translate into {lang_name}:",
        "tiles": list(nt),
        "target": list(nt),
        "yes": f"Yes. {joined}.",
        "no": f"Order: {joined}.",
        "clauses": [[[w.lower() for w in grp] for grp in cl] for cl in clauses],
    }


def build_greek():
    lessons = {}

    lessons["1"] = {
        "id": "1",
        "title": "Πάτερ ἡμῶν ὁ ἐν τοῖς οὐρανοῖς “Our Father in heaven”",
        "verses": "Matthew 6:9a",
        "passages": [
            tok("Matthew 6:9a", [
                ("Πάτερ", "Father (voc. sg.)", " "), ("ἡμῶν", "of us / our (gen. pl.)", " "),
                ("ὁ", "the [One] (nom. sg. masc.)", " "), ("ἐν", "in (+ dat.)", " "),
                ("τοῖς", "the (dat. pl.)", " "), ("οὐρανοῖς", "heavens (dat. pl.)", "·"),
            ]),
        ],
        "words": [
            ["πατήρ, πατρός (voc. πάτερ)", "father"],
            ["ἡμῶν", "our, of us (gen. pl. of ἐγώ)"],
            ["ὁ, ἡ, τό", "the (here substantival: “the One who is”)"],
            ["ἐν (+ dat.)", "in, among"],
            ["οὐρανός, -οῦ (ὁ)", "heaven, sky (often plural in Matthew: τοῖς οὐρανοῖς)"],
        ],
        "chartExtra": [
            {
                "value": "pater_voc",
                "label": "Addressing God: Vocative Case (Πάτερ)",
                "columns": ["Case", "Form & Meaning"],
                "rows": [
                    ["Nominative", "ὁ πατήρ (“the father”)"],
                    ["Vocative", "πάτερ (“O Father!” — short ε, accent pulls back!)"],
                    ["Genitive", "τοῦ πατρός (“of the father”)"],
                ],
                "note": "In Greek, the vocative is the case of direct address. Notice how the accent pulls back from πατήρ to πάτερ!",
            }
        ],
        "rules": [
            {
                "title": "Vocative Direct Address (Πάτερ ἡμῶν)",
                "rule": "Πάτερ is the vocative singular of πατήρ (“Father!”). Possessive pronouns like ἡμῶν (“of us / our”) follow the noun in Greek.",
            },
            {
                "title": "The Article Without a Verb (ὁ ἐν τοῖς οὐρανοῖς)",
                "rule": "Literally “the [One] in the heavens” — Greek places the article ὁ right before a prepositional phrase (ἐν τοῖς οὐρανοῖς) to mean “who art in heaven.”",
            },
        ],
        "practiceTitle": "Matthew 6:9a",
        "practice": [
            choose("lpg1_1", "Exercise 1.1", "Πάτερ ἡμῶν ὁ ἐν τοῖς οὐρανοῖς.",
                   ["Our Father who art in heaven.",
                    "The Father of the heavens.",
                    "Our Father came from heaven.",
                    "Give thanks to our Father in heaven."],
                   "Our Father who art in heaven.", "Greek"),
            choose("lpg1_2", "Exercise 1.2", "ἐν τοῖς οὐρανοῖς",
                   ["in the heavens", "from heaven", "into heaven", "above the earth"],
                   "in the heavens", "Greek"),
            tiles("lpg1_3", "Exercise 2.1", "Our Father who art in heaven.",
                  ["πάτερ", "ἡμῶν", "ὁ", "ἐν", "τοῖς", "οὐρανοῖς"],
                  [[["πάτερ", "ἡμῶν"]], [["ὁ", "ἐν", "τοῖς", "οὐρανοῖς"]]], "Greek"),
        ],
    }

    lessons["2"] = {
        "id": "2",
        "title": "Ἁγιασθήτω · Ἐλθέτω · Γενηθήτω “Thy name, kingdom, and will”",
        "verses": "Matthew 6:9b–10",
        "passages": [
            tok("Matthew 6:9b–10", [
                ("ἁγιασθήτω", "let be hallowed / kept holy (3rd sg. aor. pass. impv.)", " "),
                ("τὸ", "the", " "), ("ὄνομά", "name (nom. sg. neut.)", " "), ("σου", "your", "· "),
                ("ἐλθέτω", "let come (3rd sg. aor. act. impv.)", " "),
                ("ἡ", "the", " "), ("βασιλεία", "kingdom (nom. sg. fem.)", " "), ("σου", "your", "· "),
                ("γενηθήτω", "let be done (3rd sg. aor. pass. impv.)", " "),
                ("τὸ", "the", " "), ("θέλημά", "will (nom. sg. neut.)", " "), ("σου", "your", ", "),
                ("ὡς", "as", " "), ("ἐν", "in", " "), ("οὐρανῷ", "heaven (dat. sg.)", " "),
                ("καὶ", "also / so", " "), ("ἐπὶ", "upon (+ gen.)", " "), ("γῆς", "earth (gen. sg.)", "·"),
            ]),
        ],
        "words": [
            ["ἁγιάζω (aor. pass. impv. ἁγιασθήτω)", "I make holy, hallow, sanctify"],
            ["ὄνομα, -ατος (τό)", "name"],
            ["ἔρχομαι (aor. impv. ἐλθέτω)", "I come"],
            ["βασιλεία, -ας (ἡ)", "kingdom, reign"],
            ["γίνομαι (aor. pass. impv. γενηθήτω)", "I become, happen, be done"],
            ["θέλημα, -ατος (τό)", "will, desire"],
            ["γῆ, γῆς (ἡ)", "earth, land"],
        ],
        "chartExtra": [
            {
                "value": "impv3_lp",
                "label": "Three Parallel 3rd-Person Imperatives (-τω)",
                "columns": ["Greek Verb", "Voice & Meaning"],
                "rows": [
                    ["ἁγιασθήτω", "Aorist Passive Impv. — “may [your name] be hallowed”"],
                    ["ἐλθέτω", "Aorist Active Impv. — “may [your kingdom] come”"],
                    ["γενηθήτω", "Aorist Passive Impv. — “may [your will] be done”"],
                ],
                "note": "Notice the crisp rhythmic symmetry: three 3rd-person aorist imperatives ending in -τω, each followed by [article + noun + σου]!",
            }
        ],
        "rules": [
            {
                "title": "Third-Person Imperative as Prayer (“May … / Let …”)",
                "rule": "Greek uses the 3rd-person singular aorist imperative (-τω / -θήτω) for solemn petitions to God: ἁγιασθήτω (“hallowed be”), ἐλθέτω (“come”), γενηθήτω (“be done”).",
            },
            {
                "title": "Ὡς … καί (“As … So Also”)",
                "rule": "Ὡς ἐν οὐρανῷ καὶ ἐπὶ γῆς literally reads “as in heaven, also upon earth” — notice how καί after ὡς means “so also.”",
            },
        ],
        "practiceTitle": "Matthew 6:9b–10",
        "practice": [
            choose("lpg2_1", "Exercise 1.1", "Ἁγιασθήτω τὸ ὄνομά σου· ἐλθέτω ἡ βασιλεία σου.",
                   ["Hallowed be your name; your kingdom come.",
                    "Your name is holy and your kingdom has come.",
                    "We hallow your name in your kingdom.",
                    "Let us enter your holy kingdom."],
                   "Hallowed be your name; your kingdom come.", "Greek"),
            choose("lpg2_2", "Exercise 1.2", "Γενηθήτω τὸ θέλημά σου, ὡς ἐν οὐρανῷ καὶ ἐπὶ γῆς.",
                   ["Your will be done, as in heaven, so also on earth.",
                    "Your will was done in heaven before the earth.",
                    "Do the will of God on earth.",
                    "As heaven is above the earth, so is your will."],
                   "Your will be done, as in heaven, so also on earth.", "Greek"),
            tiles("lpg2_3", "Exercise 2.1", "Hallowed be your name.",
                  ["ἁγιασθήτω", "τὸ", "ὄνομά", "σου"],
                  [[["ἁγιασθήτω"]], [["τὸ", "ὄνομά", "σου"]]], "Greek"),
            tiles("lpg2_4", "Exercise 2.2", "Your kingdom come.",
                  ["ἐλθέτω", "ἡ", "βασιλεία", "σου"],
                  [[["ἐλθέτω"]], [["ἡ", "βασιλεία", "σου"]]], "Greek"),
        ],
    }

    lessons["3"] = {
        "id": "3",
        "title": "Τὸν ἄρτον ἡμῶν τὸν ἐπιούσιον δὸς ἡμῖν σήμερον “Our daily bread”",
        "verses": "Matthew 6:11",
        "passages": [
            tok("Matthew 6:11", [
                ("τὸν", "the", " "), ("ἄρτον", "bread (acc. sg.)", " "), ("ἡμῶν", "our", " "),
                ("τὸν", "the", " "), ("ἐπιούσιον", "daily / for today (acc. sg.)", " "),
                ("δὸς", "give! (2nd sg. aor. impv. of δίδωμι)", " "),
                ("ἡμῖν", "to us (dat. pl.)", " "), ("σήμερον", "today (adv.)", "·"),
            ]),
        ],
        "words": [
            ["ἄρτος, -ου (ὁ)", "bread, loaf, food"],
            ["ἐπιούσιος, -ον", "daily, sufficient for today / the coming day"],
            ["δίδωμι (aor. impv. δός)", "I give"],
            ["ἡμῖν", "to us (dative plural of ἐγώ)"],
            ["σήμερον", "today, this day"],
        ],
        "chartExtra": [
            {
                "value": "ego_pl_lp",
                "label": "First-Person Plural Pronoun (“We / Us”)",
                "columns": ["Case", "Form in the Lord’s Prayer"],
                "rows": [
                    ["Nominative", "ἡμεῖς (“we” — 6:12)"],
                    ["Genitive", "ἡμῶν (“our / of us” — Πάτερ ἡμῶν)"],
                    ["Dative", "ἡμῖν (“to us” — δὸς ἡμῖν, ἄφες ἡμῖν)"],
                    ["Accusative", "ἡμᾶς (“us” — ῥῦσαι ἡμᾶς)"],
                ],
                "note": "All four cases of “we/us” appear right inside the 5 verses of the Lord’s Prayer!",
            }
        ],
        "rules": [
            {
                "title": "The Famous Word ἐπιούσιον",
                "rule": "Ἐπιούσιος appears in the entire Bible ONLY in the Lord’s Prayer (Matt 6:11 & Luke 11:3). Built from ἐπί + εἰμί / εἶμι, it means “for today’s sustenance” or “for the coming day” — rendered “daily” (and in Jerome’s Vulgate Matthew, supersubstantialem).",
            },
            {
                "title": "Repeated Article for Emphasis (τὸν ἄρτον ἡμῶν τὸν ἐπιούσιον)",
                "rule": "Repeating the article τόν before the adjective places the bread front-and-center in the sentence before the short punchy imperative δός (“give!”).",
            },
        ],
        "practiceTitle": "Matthew 6:11",
        "practice": [
            choose("lpg3_1", "Exercise 1.1", "Τὸν ἄρτον ἡμῶν τὸν ἐπιούσιον δὸς ἡμῖν σήμερον.",
                   ["Give us today our daily bread.",
                    "We give thanks for our daily bread today.",
                    "Our bread was given to us yesterday.",
                    "Do not worry about bread today."],
                   "Give us today our daily bread.", "Greek"),
            choose("lpg3_2", "Exercise 1.2", "δὸς ἡμῖν σήμερον",
                   ["give to us today", "forgive us today", "deliver us today", "you gave us today"],
                   "give to us today", "Greek"),
            tiles("lpg3_3", "Exercise 2.1", "Give us today our daily bread.",
                  ["τὸν", "ἄρτον", "ἡμῶν", "τὸν", "ἐπιούσιον", "δὸς", "ἡμῖν", "σήμερον"],
                  [[["τὸν", "ἄρτον", "ἡμῶν", "τὸν", "ἐπιούσιον"]], [["δὸς", "ἡμῖν", "σήμερον"]]], "Greek"),
        ],
    }

    lessons["4"] = {
        "id": "4",
        "title": "Ἄφες ἡμῖν τὰ ὀφειλήματα ἡμῶν “Forgive us our debts”",
        "verses": "Matthew 6:12",
        "passages": [
            tok("Matthew 6:12", [
                ("καὶ", "and", " "), ("ἄφες", "forgive! (2nd sg. aor. impv. of ἀφίημι)", " "),
                ("ἡμῖν", "to us (dat. pl.)", " "), ("τὰ", "the", " "),
                ("ὀφειλήματα", "debts (acc. pl. neut.)", " "), ("ἡμῶν", "our", ", "),
                ("ὡς", "as", " "), ("καὶ", "also", " "), ("ἡμεῖς", "we (nom. pl.)", " "),
                ("ἀφήκαμεν", "have forgiven (1st pl. aor. of ἀφίημι)", " "),
                ("τοῖς", "to the", " "), ("ὀφειλέταις", "debtors (dat. pl.)", " "),
                ("ἡμῶν", "our", "·"),
            ]),
        ],
        "words": [
            ["ἀφίημι (impv. ἄφες, aor. ἀφήκαμεν)", "I release, cancel (a debt), forgive"],
            ["ὀφείλημα, -ατος (τό)", "debt, obligation, sin"],
            ["ἡμεῖς", "we (nominative plural)"],
            ["ὀφειλέτης, -ου (ὁ)", "debtor (one who owes)"],
        ],
        "chartExtra": [
            {
                "value": "aphiemi_lp",
                "label": "The Verb ἀφίημι (“Release / Forgive”)",
                "columns": ["Form in 6:12", "Parsing & Meaning"],
                "rows": [
                    ["ἄφες", "2nd sg. aor. act. imperative — “forgive! / cancel!”"],
                    ["ἀφήκαμεν", "1st pl. aor. act. indicative — “we have forgiven”"],
                ],
                "note": "Notice the exact wordplay: ὀφειλήματα (“debts”) and ὀφειλέταις (“debtors”) share the same root, and ἀφίημι literally means “to release / cancel a debt.”",
            }
        ],
        "rules": [
            {
                "title": "Dative of the Person Forgiven",
                "rule": "Ἀφίημι takes the DATIVE of the person forgiven (ἡμῖν = “us”; τοῖς ὀφειλέταις ἡμῶν = “our debtors”) and the ACCUSATIVE of the debt cancelled (τὰ ὀφειλήματα).",
            },
            {
                "title": "Why Emphatic ἡμεῖς Is Included",
                "rule": "Since ἀφήκαμεν already means “we forgave,” adding the explicit pronoun ἡμεῖς highlights the parallel: “as WE ALSO have forgiven our debtors.”",
            },
        ],
        "practiceTitle": "Matthew 6:12",
        "practice": [
            choose("lpg4_1", "Exercise 1.1", "Καὶ ἄφες ἡμῖν τὰ ὀφειλήματα ἡμῶν.",
                   ["And forgive us our debts.",
                    "And remember our debts.",
                    "And pay our debts today.",
                    "And deliver us from our debtors."],
                   "And forgive us our debts.", "Greek"),
            choose("lpg4_2", "Exercise 1.2", "Ὡς καὶ ἡμεῖς ἀφήκαμεν τοῖς ὀφειλέταις ἡμῶν.",
                   ["As we also have forgiven our debtors.",
                    "As our debtors have forgiven us.",
                    "If we forgive our enemies.",
                    "Because we owe nothing to anyone."],
                   "As we also have forgiven our debtors.", "Greek"),
            tiles("lpg4_3", "Exercise 2.1", "And forgive us our debts.",
                  ["καὶ", "ἄφες", "ἡμῖν", "τὰ", "ὀφειλήματα", "ἡμῶν"],
                  [[["καὶ", "ἄφες", "ἡμῖν"]], [["τὰ", "ὀφειλήματα", "ἡμῶν"]]], "Greek"),
        ],
    }

    lessons["5"] = {
        "id": "5",
        "title": "Μὴ εἰσενέγκῃς · Ἀλλὰ ῥῦσαι ἡμᾶς “Deliver us from evil”",
        "verses": "Matthew 6:13",
        "passages": [
            tok("Matthew 6:13", [
                ("καὶ", "and", " "), ("μὴ", "not", " "),
                ("εἰσενέγκῃς", "lead / bring into (2nd sg. aor. subj.)", " "),
                ("ἡμᾶς", "us (acc. pl.)", " "), ("εἰς", "into (+ acc.)", " "),
                ("πειρασμόν", "temptation / testing (acc. sg.)", ", "),
                ("ἀλλὰ", "but", " "), ("ῥῦσαι", "deliver / rescue! (2nd sg. aor. mid. impv.)", " "),
                ("ἡμᾶς", "us (acc. pl.)", " "), ("ἀπὸ", "from (+ gen.)", " "),
                ("τοῦ", "the", " "), ("πονηροῦ", "evil [one] (gen. sg.)", "."),
            ]),
        ],
        "words": [
            ["εἰσφέρω (aor. subj. εἰσενέγκῃς)", "I bring into, lead into"],
            ["πειρασμός, -οῦ (ὁ)", "testing, trial, temptation"],
            ["ἀλλά", "but (strong contrast)"],
            ["ῥύομαι (aor. mid. impv. ῥῦσαι)", "I rescue, deliver (deponent)"],
            ["πονηρός, -ά, -όν", "evil, wicked (τοῦ πονηροῦ = “evil” or “the evil one”)"],
        ],
        "chartExtra": [
            {
                "value": "prohib_lp5",
                "label": "Prohibition vs. Positive Command in 6:13",
                "columns": ["Form", "Grammar & Meaning"],
                "rows": [
                    ["μὴ εἰσενέγκῃς", "μή + Aorist Subjunctive — “do not lead [us] into…”"],
                    ["ῥῦσαι", "Aorist Middle Imperative — “deliver [us]!”"],
                ],
                "note": "Congratulations! You can now read and understand every single word of the Lord’s Prayer in original Greek (Matthew 6:9–13).",
            }
        ],
        "rules": [
            {
                "title": "Prohibition: μή + Aorist Subjunctive (μὴ εἰσενέγκῃς)",
                "rule": "Greek does not negate an aorist imperative — to say “do not lead us,” it uses μή + the aorist subjunctive (εἰσενέγκῃς, from the irregular verb εἰσφέρω).",
            },
            {
                "title": "Ἀπὸ τοῦ πονηροῦ (“From Evil” or “From the Evil One”)",
                "rule": "Because masculine and neuter genitive singular are identical (τοῦ πονηροῦ), this closing phrase can mean either “from evil” (neuter) or “from the evil one” (masculine)!",
            },
        ],
        "practiceTitle": "Matthew 6:13",
        "practice": [
            choose("lpg5_1", "Exercise 1.1", "Καὶ μὴ εἰσενέγκῃς ἡμᾶς εἰς πειρασμόν.",
                   ["And lead us not into temptation.",
                    "And guard us during temptation.",
                    "And we did not enter into temptation.",
                    "And forgive us our temptations."],
                   "And lead us not into temptation.", "Greek"),
            choose("lpg5_2", "Exercise 1.2", "Ἀλλὰ ῥῦσαι ἡμᾶς ἀπὸ τοῦ πονηροῦ.",
                   ["But deliver us from evil.",
                    "And lead us away from the world.",
                    "For you delivered us from evil.",
                    "But keep us in the kingdom."],
                   "But deliver us from evil.", "Greek"),
            tiles("lpg5_3", "Exercise 2.1", "But deliver us from evil.",
                  ["ἀλλὰ", "ῥῦσαι", "ἡμᾶς", "ἀπὸ", "τοῦ", "πονηροῦ"],
                  [[["ἀλλὰ", "ῥῦσαι", "ἡμᾶς"]], [["ἀπὸ", "τοῦ", "πονηροῦ"]]], "Greek"),
        ],
    }

    data = {
        "version": 1,
        "lang": "greek",
        "langLabel": "Greek",
        "storageKey": "gallicantus-wb-lp-grc-v1",
        "title": "Learn the Lord’s Prayer (Greek)",
        "summary": "5-lesson inductive mini-course on the Lord’s Prayer in original Greek (Matthew 6:9–13).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": ["1", "2", "3", "4", "5"],
        "unitMap": [
            {"lesson": "I", "verses": "Matt 6:9a", "about": "Πάτερ ἡμῶν ὁ ἐν τοῖς οὐρανοῖς — vocative, possessive, article", "status": "Ready"},
            {"lesson": "II", "verses": "Matt 6:9b–10", "about": "Ἁγιασθήτω · Ἐλθέτω · Γενηθήτω — 3rd-person imperatives", "status": "Ready"},
            {"lesson": "III", "verses": "Matt 6:11", "about": "Τὸν ἄρτον τὸν ἐπιούσιον δὸς ἡμῖν — dative, ἐπιούσιος", "status": "Ready"},
            {"lesson": "IV", "verses": "Matt 6:12", "about": "Ἄφες ἡμῖν τὰ ὀφειλήματα — ἀφίημι, debts & debtors", "status": "Ready"},
            {"lesson": "V", "verses": "Matt 6:13", "about": "Μὴ εἰσενέγκῃς · ῥῦσαι ἡμᾶς — prohibition & deliverance", "status": "Ready"},
        ],
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Based on the Greek New Testament (Matthew 6:9–13) and classic inductive primers by Harper & Weidner (1889) and J. Gresham Machen (1923, public domain).",
            "links": [],
        },
    }
    json.dump(data, open(OUT_GRC, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_GRC}: 5 lessons, {sum(len(l['practice']) for l in lessons.values())} exercises.")


def build_latin():
    lessons = {}

    lessons["1"] = {
        "id": "1",
        "title": "Pater noster, qui es in caelis “Our Father in heaven”",
        "verses": "Pater Noster · Part 1",
        "passages": [
            tok("Pater Noster 1", [
                ("Pater", "Father (voc. sg.)", " "), ("noster", "our (voc. sg. masc.)", ", "),
                ("qui", "who (nom. sg. masc. rel.)", " "), ("es", "art / are (2nd sg. pres. of sum)", " "),
                ("in", "in (+ abl.)", " "), ("caelis", "heaven / the heavens (abl. pl.)", ","),
            ]),
        ],
        "words": [
            ["pater, patris (m.)", "father"],
            ["noster, nostra, nostrum", "our"],
            ["qui, quae, quod", "who, which, that (relative pronoun)"],
            ["sum, esse (2nd sg. es)", "to be (es = you are / thou art)"],
            ["caelum, -i (n., pl. caeli)", "heaven, sky (abl. pl. caelis)"],
        ],
        "chartExtra": [
            {
                "value": "sum_lp1",
                "label": "Present Tense of sum (“to be”)",
                "columns": ["Singular", "Plural"],
                "rows": [
                    ["1st sum (“I am”)", "sumus (“we are”)"],
                    ["2nd es (“you are” — qui es)", "estis (“you all are”)"],
                    ["3rd est (“he/she/it is”)", "sunt (“they are”)"],
                ],
                "note": "In Latin, qui es in caelis literally means “who are in the heavens.”",
            }
        ],
        "rules": [
            {
                "title": "Vocative Address & Possessive (Pater noster)",
                "rule": "For 3rd-declension nouns like pater, the vocative matches the nominative. Notice that Latin has no word for “the” — in caelis = “in the heavens.”",
            },
            {
                "title": "Ablative of Place Where (in caelis)",
                "rule": "The preposition in + ablative (plural -īs) means “in” (resting in a place), whereas in + accusative means “into” (motion, as in Lesson 5: in tentationem).",
            },
        ],
        "practiceTitle": "Pater Noster · Part 1",
        "practice": [
            choose("lpl1_1", "Exercise 1.1", "Pater noster, qui es in caelis.",
                   ["Our Father, who art in heaven.",
                    "Our Father came from heaven.",
                    "The Father of heaven and earth.",
                    "We pray to the Father in heaven."],
                   "Our Father, who art in heaven.", "Latin"),
            choose("lpl1_2", "Exercise 1.2", "qui es in caelis",
                   ["who art in heaven", "who was in heaven", "who is on earth", "into heaven"],
                   "who art in heaven", "Latin"),
            tiles("lpl1_3", "Exercise 2.1", "Our Father, who art in heaven.",
                  ["pater", "noster", "qui", "es", "in", "caelis"],
                  [[["pater", "noster"]], [["qui", "es", "in", "caelis"]]], "Latin"),
        ],
    }

    lessons["2"] = {
        "id": "2",
        "title": "Sanctificetur · Adveniat · Fiat “Thy name, kingdom, and will”",
        "verses": "Pater Noster · Part 2",
        "passages": [
            tok("Pater Noster 2", [
                ("sanctificetur", "may be hallowed (3rd sg. pres. pass. subj.)", " "),
                ("nomen", "name (nom. sg. neut.)", " "), ("tuum", "your (neut.)", "; "),
                ("adveniat", "may come (3rd sg. pres. act. subj.)", " "),
                ("regnum", "kingdom (nom. sg. neut.)", " "), ("tuum", "your (neut.)", "; "),
                ("fiat", "may be done (3rd sg. pres. subj. of fio)", " "),
                ("voluntas", "will (nom. sg. fem.)", " "), ("tua", "your (fem.)", ", "),
                ("sicut", "just as", " "), ("in", "in", " "), ("caelo", "heaven (abl. sg.)", " "),
                ("et", "so also / and", " "), ("in", "on", " "), ("terra", "earth (abl. sg.)", "."),
            ]),
        ],
        "words": [
            ["sanctifico, -are", "hallow, make holy, sanctify"],
            ["nomen, nominis (n.)", "name"],
            ["advenio, -ire", "come, arrive"],
            ["regnum, -i (n.)", "kingdom, reign"],
            ["fio, fieri (subj. fiat)", "be done, be made, happen"],
            ["voluntas, -tatis (f.)", "will, wish"],
            ["sicut … et", "just as … so also"],
            ["terra, -ae (f.)", "earth, land"],
        ],
        "chartExtra": [
            {
                "value": "subj_wish_lp2",
                "label": "Optative Subjunctive (Wishes & Prayers)",
                "columns": ["Latin Subjunctive", "Meaning"],
                "rows": [
                    ["sanctificetur (pass.)", "may [your name] be hallowed!"],
                    ["adveniat (act.)", "may [your kingdom] come!"],
                    ["fiat (irregular fio)", "may [your will] be done!"],
                ],
                "note": "Where Greek uses 3rd-person imperatives (-τω), Latin uses the present SUBJUNCTIVE to express solemn wishes and prayers (Nunn, Ecclesiastical Latin).",
            }
        ],
        "rules": [
            {
                "title": "Gender Agreement in Possessives (tuum vs. tua)",
                "rule": "Notice how “your” changes ending to match its noun’s gender: neuter nomen tuum and regnum tuum (-um), but feminine voluntas tua (-a)!",
            },
            {
                "title": "Sicut in caelo et in terra",
                "rule": "Both caelo (2nd declension -o) and terra (1st declension -ā) are ablative singular after in (“in heaven … on earth”).",
            },
        ],
        "practiceTitle": "Pater Noster · Part 2",
        "practice": [
            choose("lpl2_1", "Exercise 1.1", "Sanctificetur nomen tuum; adveniat regnum tuum.",
                   ["Hallowed be your name; your kingdom come.",
                    "Your name is holy in your kingdom.",
                    "We sanctify your name and kingdom.",
                    "Your kingdom has come in heaven."],
                   "Hallowed be your name; your kingdom come.", "Latin"),
            choose("lpl2_2", "Exercise 1.2", "Fiat voluntas tua, sicut in caelo et in terra.",
                   ["Your will be done, on earth as it is in heaven.",
                    "Your will was made in heaven and on earth.",
                    "We do your will on earth.",
                    "Heaven and earth obey your will."],
                   "Your will be done, on earth as it is in heaven.", "Latin"),
            tiles("lpl2_3", "Exercise 2.1", "Hallowed be your name.",
                  ["sanctificetur", "nomen", "tuum"],
                  [[["sanctificetur", "nomen", "tuum"]]], "Latin"),
            tiles("lpl2_4", "Exercise 2.2", "Your will be done.",
                  ["fiat", "voluntas", "tua"],
                  [[["fiat", "voluntas", "tua"]]], "Latin"),
        ],
    }

    lessons["3"] = {
        "id": "3",
        "title": "Panem nostrum quotidianum da nobis hodie “Our daily bread”",
        "verses": "Pater Noster · Part 3",
        "passages": [
            tok("Pater Noster 3", [
                ("Panem", "bread (acc. sg. masc.)", " "), ("nostrum", "our (acc. sg. masc.)", " "),
                ("quotidianum", "daily (acc. sg. masc.)", " "),
                ("da", "give! (2nd sg. pres. impv. of do)", " "),
                ("nobis", "to us (dat. pl.)", " "), ("hodie", "today / this day (adv.)", ";"),
            ]),
        ],
        "words": [
            ["panis, panis (m.)", "bread, loaf"],
            ["quotidianus, -a, -um", "daily, every day’s (from quot + dies)"],
            ["do, dare (impv. da)", "give"],
            ["nobis", "to us (dative plural of nos)"],
            ["hodie", "today (from hoc die = “on this day”)"],
        ],
        "chartExtra": [
            {
                "value": "nos_lp3",
                "label": "First-Person Plural Pronoun (nos, “we / us”)",
                "columns": ["Case", "Form in the Pater Noster"],
                "rows": [
                    ["Nominative", "nos (“we” — sicut et nos)"],
                    ["Dative", "nobis (“to us” — da nobis, dimitte nobis)"],
                    ["Accusative", "nos (“us” — ne nos inducas, libera nos)"],
                ],
                "note": "Notice that nobis is dative (“to us”), while nos is both nominative (“we”) and accusative (“us”).",
            }
        ],
        "rules": [
            {
                "title": "Accusative Object First, Imperative After",
                "rule": "Panem nostrum quotidianum sits at the very front of the clause in the accusative singular (-em / -um) as the direct object of the crisp 2-letter imperative da (“give!”).",
            },
            {
                "title": "Hodie = hoc die (“On This Day”)",
                "rule": "Hodie is a contraction of ablative hoc die (“on this day”) — which is why traditional English translates it “this day.”",
            },
        ],
        "practiceTitle": "Pater Noster · Part 3",
        "practice": [
            choose("lpl3_1", "Exercise 1.1", "Panem nostrum quotidianum da nobis hodie.",
                   ["Give us this day our daily bread.",
                    "We eat our daily bread today.",
                    "Our bread was given to us today.",
                    "Give bread to the poor today."],
                   "Give us this day our daily bread.", "Latin"),
            choose("lpl3_2", "Exercise 1.2", "da nobis hodie",
                   ["give to us today", "forgive us today", "deliver us today", "remain with us today"],
                   "give to us today", "Latin"),
            tiles("lpl3_3", "Exercise 2.1", "Give us this day our daily bread.",
                  ["panem", "nostrum", "quotidianum", "da", "nobis", "hodie"],
                  [[["panem", "nostrum", "quotidianum"]], [["da", "nobis", "hodie"]]], "Latin"),
        ],
    }

    lessons["4"] = {
        "id": "4",
        "title": "Et dimitte nobis debita nostra “Forgive us our debts”",
        "verses": "Pater Noster · Part 4",
        "passages": [
            tok("Pater Noster 4", [
                ("et", "and", " "), ("dimitte", "forgive / release! (2nd sg. pres. impv.)", " "),
                ("nobis", "to us (dat. pl.)", " "), ("debita", "debts (acc. pl. neut.)", " "),
                ("nostra", "our (acc. pl. neut.)", ", "), ("sicut", "as", " "),
                ("et", "also", " "), ("nos", "we (nom. pl.)", " "),
                ("dimittimus", "we forgive (1st pl. pres.)", " "),
                ("debitoribus", "to debtors (dat. pl.)", " "), ("nostris", "our (dat. pl.)", ";"),
            ]),
        ],
        "words": [
            ["dimitto, -ere (impv. dimitte)", "release, dismiss, forgive"],
            ["debitum, -i (n., pl. debita)", "debt, trespass, obligation"],
            ["debitor, -oris (m.)", "debtor (one who owes)"],
        ],
        "chartExtra": [
            {
                "value": "dimitto_lp4",
                "label": "Direct Object vs. Indirect Object in Part 4",
                "columns": ["Role", "Latin Form"],
                "rows": [
                    ["Direct object (Acc.)", "debita nostra (“our debts”)"],
                    ["Indirect object (Dat.)", "nobis (“to us”) · debitoribus nostris (“to our debtors”)"],
                ],
                "note": "Notice the 3rd-declension dative plural ending -ibus on debitoribus paired with 2nd-declension -is on nostris!",
            }
        ],
        "rules": [
            {
                "title": "Neuter Plural Ends in -a (debita nostra)",
                "rule": "Debit-um (“a debt”) is neuter, so its nominative and accusative plural end in -a: debita nostra (“our debts”).",
            },
            {
                "title": "Dimitte vs. Dimittimus",
                "rule": "Same verb stem (dimitt-): dimitte is the 2nd-person singular imperative (“forgive!”), and dimittimus is the 1st-person plural present (“we forgive”).",
            },
        ],
        "practiceTitle": "Pater Noster · Part 4",
        "practice": [
            choose("lpl4_1", "Exercise 1.1", "Et dimitte nobis debita nostra.",
                   ["And forgive us our debts.",
                    "And remember our debts.",
                    "And send away our debtors.",
                    "And pay our debts for us."],
                   "And forgive us our debts.", "Latin"),
            choose("lpl4_2", "Exercise 1.2", "Sicut et nos dimittimus debitoribus nostris.",
                   ["As we also forgive our debtors.",
                    "As our debtors forgive us.",
                    "Because we have no debtors.",
                    "So that our debtors may forgive us."],
                   "As we also forgive our debtors.", "Latin"),
            tiles("lpl4_3", "Exercise 2.1", "And forgive us our debts.",
                  ["et", "dimitte", "nobis", "debita", "nostra"],
                  [[["et", "dimitte", "nobis"]], [["debita", "nostra"]]], "Latin"),
        ],
    }

    lessons["5"] = {
        "id": "5",
        "title": "Et ne nos inducas · Sed libera nos a malo “Deliver us from evil”",
        "verses": "Pater Noster · Part 5",
        "passages": [
            tok("Pater Noster 5", [
                ("et", "and", " "), ("ne", "not (with subj. prohibition)", " "),
                ("nos", "us (acc. pl.)", " "), ("inducas", "lead into (2nd sg. pres. subj.)", " "),
                ("in", "into (+ acc.)", " "), ("tentationem", "temptation (acc. sg. fem.)", ", "),
                ("sed", "but", " "), ("libera", "deliver / free! (2nd sg. pres. impv.)", " "),
                ("nos", "us (acc. pl.)", " "), ("a", "from (+ abl.)", " "),
                ("malo", "evil (abl. sg.)", ". "), ("Amen", "Amen / so be it", "."),
            ]),
        ],
        "words": [
            ["ne (+ subjunctive)", "do not … (prohibition)"],
            ["induco, -ere (subj. inducas)", "lead in, bring into"],
            ["tentatio, -onis (f.)", "temptation, testing, trial"],
            ["sed", "but"],
            ["libero, -are (impv. libera)", "free, rescue, deliver"],
            ["malum, -i (n., abl. malo)", "evil, harm"],
        ],
        "chartExtra": [
            {
                "value": "in_cases_lp5",
                "label": "Preposition in: Ablative vs. Accusative",
                "columns": ["Case", "Example in Pater Noster"],
                "rows": [
                    ["in + Ablative (place where)", "in caelis (“in heaven”), in terra (“on earth”)"],
                    ["in + Accusative (motion into)", "in tentationem (“into temptation”)"],
                ],
                "note": "Congratulations! You can now read, understand, and pray the entire Pater Noster in original Latin.",
            }
        ],
        "rules": [
            {
                "title": "Prohibition: ne + Subjunctive (ne nos inducas)",
                "rule": "Just as Greek uses μή + subjunctive (μὴ εἰσενέγκῃς), Ecclesiastical Latin uses ne + present subjunctive (ne nos inducas = “lead us not”).",
            },
            {
                "title": "Ablative of Separation (a malo)",
                "rule": "Libera nos a malo (“deliver us from evil”) uses the preposition a + ablative singular (malō) to express separation from harm.",
            },
        ],
        "practiceTitle": "Pater Noster · Part 5",
        "practice": [
            choose("lpl5_1", "Exercise 1.1", "Et ne nos inducas in tentationem.",
                   ["And lead us not into temptation.",
                    "And guard us in temptation.",
                    "And forgive us our temptations.",
                    "And deliver us into peace."],
                   "And lead us not into temptation.", "Latin"),
            choose("lpl5_2", "Exercise 1.2", "Sed libera nos a malo. Amen.",
                   ["But deliver us from evil. Amen.",
                    "And keep us in the world. Amen.",
                    "For you freed us from evil. Amen.",
                    "But forgive us our evil. Amen."],
                   "But deliver us from evil. Amen.", "Latin"),
            tiles("lpl5_3", "Exercise 2.1", "But deliver us from evil.",
                  ["sed", "libera", "nos", "a", "malo"],
                  [[["sed", "libera", "nos"]], [["a", "malo"]]], "Latin"),
        ],
    }

    data = {
        "version": 1,
        "lang": "latin",
        "langLabel": "Latin",
        "storageKey": "gallicantus-wb-lp-lat-v1",
        "title": "Learn the Lord’s Prayer (Latin)",
        "summary": "5-lesson inductive mini-course on the Pater Noster in Ecclesiastical Latin (grounded in H. P. V. Nunn, 1922).",
        "lessonSteps": 1,
        "eimiSteps": 0,
        "lessonQuiz": [],
        "eimiQuiz": [],
        "johnLessons": ["1", "2", "3", "4", "5"],
        "unitMap": [
            {"lesson": "I", "verses": "Pater Noster 1", "about": "Pater noster, qui es in caelis — vocative, sum, ablative", "status": "Ready"},
            {"lesson": "II", "verses": "Pater Noster 2", "about": "Sanctificetur · Adveniat · Fiat — subjunctive wishes & gender", "status": "Ready"},
            {"lesson": "III", "verses": "Pater Noster 3", "about": "Panem nostrum quotidianum da nobis — imperative, dative, hodie", "status": "Ready"},
            {"lesson": "IV", "verses": "Pater Noster 4", "about": "Dimitte nobis debita nostra — neuter plural -a & dat. pl. -ibus", "status": "Ready"},
            {"lesson": "V", "verses": "Pater Noster 5", "about": "Ne nos inducas · Libera nos a malo — prohibition & separation", "status": "Ready"},
        ],
        "standingCharts": [],
        "standingChartTables": {},
        "glossParse": {},
        "lessons": lessons,
        "eimi": None,
        "sources": {
            "text": "Based on the traditional Ecclesiastical Latin Pater Noster and H. P. V. Nunn, An Introduction to Ecclesiastical Latin (1922, public domain).",
            "links": [],
        },
    }
    json.dump(data, open(OUT_LAT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_LAT}: 5 lessons, {sum(len(l['practice']) for l in lessons.values())} exercises.")


if __name__ == "__main__":
    build_greek()
    build_latin()
