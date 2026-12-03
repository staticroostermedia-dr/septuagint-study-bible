#!/usr/bin/env python3
"""
Harper & Weidner (1889) Audit & Alignment for Workbook Lessons 31–40 (John 1–9).
Strictly follows ~/.gemini/config/skills/harper-audit/SKILL.md:
  1. chartExtra: [] for all Lessons 31–40 (Harper prints NO tables/paradigms in XXXI–XL).
  2. words: Clean, accurate key vocabulary from each lesson's John passage (Harper directs
     students from Lesson XXXII onward to collect new words from the Gospel vocabulary).
  3. rules: 3–4 crisp rules from Harper's Observations & Principles of Syntax (32–45).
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


VOCAB = {
    "31": [
        ["ἀγαπάω, -ῶ", "I love"],
        ["ἀποθνῄσκω", "I die"],
        ["βασιλεία, -ας, ἡ", "kingdom"],
        ["δεῖ", "it is necessary"],
        ["ἐγείρω", "I raise up"],
        ["ἔχω", "I have"],
        ["ζάω, -ῶ", "I live"],
        ["κρίνω", "I judge"],
        ["ποιέω, -ῶ", "I do, make"],
        ["πορεύομαι", "I go, depart"],
        ["προσκυνέω, -ῶ", "I worship"],
        ["σῴζω", "I save"],
    ],
    "32": [
        ["ἀμαρτάνω", "I sin"],
        ["ἀποκτείνω", "I kill"],
        ["δείκνυμι", "I show"],
        ["διώκω", "I persecute, pursue"],
        ["ζῳοποιέω, -ῶ", "I make alive"],
        ["θεραπεύω", "I heal"],
        ["κατάκειμαι", "I lie down"],
        ["κολυμβήθρα, -ας, ἡ", "pool"],
        ["κράβαττος, -ου, ὁ", "bed, mat"],
        ["σάββατον, -ου, τό", "Sabbath"],
        ["ταράσσω", "I stir up, trouble"],
        ["τιμάω, -ῶ", "I honor"],
        ["τυφλός, -ή, -όν", "blind"],
        ["ὑγιής, -ής, -ές", "sound, whole"],
        ["χωλός, -ή, -όν", "lame"],
    ],
    "33": [
        ["ἀγαλλιάω, -ῶ", "I rejoice greatly"],
        ["ἀνάστασις, -εως, ἡ", "resurrection"],
        ["γνώμη / γράμμα, -τος, τό", "writing, letter"],
        ["δίκαιος, -α, -ον", "righteous, just"],
        ["δοκέω, -ῶ", "I think, seem"],
        ["ἐλπίζω", "I hope"],
        ["ἐραυνάω, -ῶ", "I search"],
        ["θάνατος, -ου, ὁ", "death"],
        ["καίω", "I burn, light"],
        ["κατηγορέω, -ῶ", "I accuse"],
        ["λύχνος, -ου, ὁ", "lamp"],
        ["μεταβαίνω", "I pass over, depart"],
        ["μνημεῖον, -ου, τό", "tomb, grave"],
    ],
    "34": [
        ["ἀναπίπτω", "I recline, sit down"],
        ["ἀνίστημι", "I raise up, rise"],
        ["ἀρκέω, -ῶ", "I suffice"],
        ["ἄρτος, -ου, ὁ", "bread, loaf"],
        ["βραχύς, -εῖα, -ύ", "short, little"],
        ["δηνάριον, -ου, τό", "denarius"],
        ["διαδίδωμι", "I distribute"],
        ["ἐλαύνω", "I row, drive"],
        ["ἐμπίπλημι", "I fill"],
        ["εὐχαριστέω, -ῶ", "I give thanks"],
        ["θάλασσα, -ης, ἡ", "sea"],
        ["κλάσμα, -τος, τό", "fragment"],
        ["κόφινος, -ου, ὁ", "basket"],
        ["ὄχλος, -ου, ὁ", "crowd"],
        ["παιδάριον, -ου, τό", "little boy"],
        ["πλοῖον, -ου, τό", "boat"],
        ["φοβέομαι, -οῦμαι", "I fear"],
        ["χορτάζω", "I fill, satisfy"],
    ],
    "35": [
        ["γογγύζω", "I murmur"],
        ["διδάσκω", "I teach"],
        ["ἐκλέγομαι", "I choose"],
        ["ἑλκύω", "I draw"],
        ["μανθάνω", "I learn"],
        ["μάχομαι", "I quarrel, fight"],
        ["παραδίδωμι", "I deliver up, betray"],
        ["πόσις, -εως, ἡ", "drink"],
        ["πρότερον (adv.)", "before, formerly"],
        ["σκληρός, -ά, -όν", "hard"],
        ["συναγωγή, -ῆς, ἡ", "synagogue"],
        ["τρώγω", "I eat"],
        ["ὠφελέω, -ῶ", "I profit, help"],
    ],
    "36": [
        ["διδαχή, -ῆς, ἡ", "teaching"],
        ["ἐπιβάλλω", "I lay upon"],
        ["ἕτοιμος, -η, -ον", "ready"],
        ["καιρός, -οῦ, ὁ", "time, season"],
        ["κρυπτός, -ή, -όν", "hidden, secret"],
        ["μεσόω, -ῶ", "I am midway"],
        ["πάρειμι", "I am present"],
        ["παρρησία, -ας, ἡ", "openness, boldness"],
        ["πιάζω", "I seize, take"],
        ["πλανάω, -ῶ", "I lead astray, deceive"],
        ["πότερον … ἤ", "whether … or"],
        ["χολάω, -ῶ", "I am angry"],
    ],
    "37": [
        ["ἀναμάρτητος, -ος, -ον", "sinless"],
        ["ἀρχιερεύς, -έως, ὁ", "chief priest"],
        ["ἄρχω", "I rule; mid., begin"],
        ["δάκτυλος, -ου, ὁ", "finger"],
        ["δοξάζω", "I glorify"],
        ["ἐντέλλομαι", "I command"],
        ["καθίζω", "I sit down"],
        ["κατακρίνω", "I condemn"],
        ["καταλείπω", "I leave behind"],
        ["κύπτω", "I stoop down"],
        ["λίθος, -ου, ὁ", "stone"],
        ["ὄρθρος, -ου, ὁ", "daybreak"],
        ["ποταμός, -οῦ, ὁ", "river"],
        ["ῥέω", "I flow"],
        ["σχίσμα, -τος, τό", "division"],
        ["ὑπηρέτης, -ου, ὁ", "officer, attendant"],
    ],
    "38": [
        ["ἀρεστός, -ή, -όν", "pleasing"],
        ["δουλεύω", "I serve as a slave"],
        ["ἐλεύθερος, -α, -ον", "free"],
        ["ἐλευθερόω, -ῶ", "I set free"],
        ["κρύπτω", "I hide"],
        ["ὄντως (adv.)", "truly, indeed"],
        ["σπέρμα, -τος, τό", "seed, offspring"],
        ["ψεύδομαι", "I lie"],
        ["ψεύστης, -ου, ὁ", "liar"],
    ],
    "39": [
        ["ἀμαρτωλός, -οῦ, ὁ", "sinner"],
        ["ἀναβλέπω", "I look up, recover sight"],
        ["γενετή, -ῆς, ἡ", "birth"],
        ["γονεύς, -έως, ὁ", "parent"],
        ["ἐπιτίθημι", "I put upon"],
        ["νίπτω", "I wash"],
        ["πηλός, -οῦ, ὁ", "clay, mud"],
        ["πτύω", "I spit"],
        ["συντίθεμαι", "I agree"],
    ],
    "40": [
        ["ἀνάστασις, -εως, ἡ", "resurrection"],
        ["ἀποκτείνω", "I kill"],
        ["ἄρτος, -ου, ὁ", "bread, loaf"],
        ["διδάσκω", "I teach"],
        ["δοξάζω", "I glorify"],
        ["ἐλευθερόω, -ῶ", "I set free"],
        ["θεραπεύω", "I heal"],
        ["θάνατος, -ου, ὁ", "death"],
        ["καιρός, -οῦ, ὁ", "time, season"],
        ["ὄχλος, -ου, ὁ", "crowd"],
        ["παραδίδωμι", "I betray, deliver up"],
        ["τυφλός, -ή, -όν", "blind"],
    ],
}

RULES = {
    "31": [
        {
            "title": "Chapters 1–4 Review: Cases & Prepositions",
            "rule": "Master which cases each preposition governs: genitive only (ἐκ, ἀπό, πρό, χωρίς), dative only (ἐν), accusative only (εἰς), gen./acc. (διά, μετά, ὑπέρ), and gen./dat./acc. (παρά, ἐπί, πρός).",
        },
        {
            "title": "Chapters 1–4 Review: Pronouns & Demonstratives",
            "rule": "Keep distinct: intensive αὐτός (nom. 'himself') vs. oblique 3rd person ('him'); οὗτος/ἐκεῖνος standing outside the article-noun pair; relative ὅς agreeing in gender/number with its antecedent.",
        },
        {
            "title": "Chapters 1–4 Review: Verb Systems & Syntax (Principles 1–31)",
            "rule": "Review all six tense stems (present, imperfect, future, 1st/2nd aorist, perfect), contract verbs, verbs in -μι (δίδωμι, τίθημι, ἵστημι), μή with imperative/subjunctive, and ἵνα + subjunctive.",
        },
    ],
    "32": [
        {
            "title": "Comparative Degree: Genitive or ἤ (Principle 32)",
            "rule": "A comparative takes either the genitive of comparison (μείζονα τούτων ἔργα, greater works than these) or ἤ ('than') with the two items in the same case (μᾶλλον τὸ σκότος ἢ τὸ φῶς).",
        },
        {
            "title": "Clauses with ἄν Take the Subjunctive (Principle 33)",
            "rule": "Relative, conditional (ἐάν = εἰ ἄν), and temporal (ὅταν = ὅτε ἄν) clauses containing ἄν are regularly followed by the subjunctive (ὅ τι ἂν λέγῃ; ὅταν ταραχθῇ τὸ ὕδωρ).",
        },
        {
            "title": "Repeated & Attempted Action in the Imperfect",
            "rule": "The imperfect (ἐδίωκον, ἐζήτουν, ἔλυεν, ἔλεγεν) often denotes repeated past action or an attempted action ('they were seeking to kill him').",
        },
        {
            "title": "Participles in -ούς & -είς (γνούς, ἰαθείς)",
            "rule": "Root 2nd aorists in -ο- form active participles in -ούς (γνούς, having known; δούς, having given), while 1st aorist passive participles end in -θείς (ἰαθείς, having been healed).",
        },
    ],
    "33": [
        {
            "title": "Four Conditional Sentence Patterns (Principle 34)",
            "rule": "Watch the mood and particles: (1) εἰ + ind. (particular fact); (2) ἐάν + subj. → pres. ind. (general); (3) εἰ + past ind. → past ind. + ἄν (contrary to fact: εἰ ἐπιστεύετε Μωϋσεῖ, ἐπιστεύετε ἂν ἐμοί); (4) ἐάν + subj. → fut. ind. (future possibility).",
        },
        {
            "title": "Protasis (Condition) vs. Apodosis (Conclusion)",
            "rule": "The 'if'-clause (introduced by εἰ or ἐάν) is the protasis, and the main result clause is the apodosis.",
        },
        {
            "title": "παρά with Persons: Genitive vs. Dative",
            "rule": "Used with persons, παρά + genitive means 'from beside' (παρὰ ἀνθρώπων, from men), while παρά + dative means 'beside / with' (παρʼ αὐτῷ, with him).",
        },
        {
            "title": "Future Middle λήμψεσθε & Liquid/Mute Stems",
            "rule": "Many verbs use a middle form for the future with active meaning (λαμβάνω → λήμψεσθε, ye will receive). Note stem shifts in perfects: ἀποστέλλω → ἀπεστάλκατε; γινώσκω → ἔγνωκα.",
        },
    ],
    "34": [
        {
            "title": "Complementary Infinitive & Its Case (Principles 35–36)",
            "rule": "The infinitive stands as the object of verbs of purpose, intention, or ability (ἤμελλεν ποιεῖν, ἤθελον λαβεῖν, ἔδωκεν φαγεῖν) and governs the same case as the finite verb.",
        },
        {
            "title": "Dative of Precise Time (Principle 37)",
            "rule": "The specific point of time when something happens is expressed by the dative: τῇ ἡμέρᾳ τῇ τρίτῃ (on the third day), τῇ ἐσχάτῃ ἡμέρᾳ (at the last day).",
        },
        {
            "title": "Deliberative Subjunctive & Emphatic οὐ μή",
            "rule": "In questions of deliberation, Greek uses the subjunctive (τί ποιῶμεν; πόθεν ἀγοράσωμεν;). Double negative οὐ μή + subjunctive or future indicative expresses emphatic future denial ('shall never hunger').",
        },
        {
            "title": "Diminutives in -άριον",
            "rule": "The neuter suffix -άριον forms diminutives: παιδάριον (little boy), ὀψάρια (small fish), πλοιάριον (small boat).",
        },
    ],
    "35": [
        {
            "title": "Apposition Shares the Same Case (Principle 38)",
            "rule": "A noun explaining or renaming another noun stands in the same case: τὸ πάσχα, ἡ ἑορτὴ τῶν Ἰουδαίων; Ἰησοῦς ὁ υἱὸς Ἰωσήφ.",
        },
        {
            "title": "Predicate Position of πᾶς (Principle 39)",
            "rule": "πᾶς ('all, every') normally stands in the predicate position outside the article-noun group: τὴν κρίσιν πᾶσαν; πᾶς ὁ ἀκούσας.",
        },
        {
            "title": "οὐ (Fact) vs. μή (Thought / Will)",
            "rule": "οὐ (and οὐδέ, οὐδείς) denies something as a matter of fact, whereas μή (and μηδέ, μηδείς) denies something as a matter of thought, wish, condition, or command.",
        },
        {
            "title": "διά + Accusative & Omitted Kindred Word",
            "rule": "διά with the accusative states the reason ('because of the Father', διὰ τὸν πατέρα). Greek often omits 'son' before a father's name in the genitive (Ἰούδαν Σίμωνος, Judas [son] of Simon).",
        },
    ],
    "36": [
        {
            "title": "Genitive Absolute (Principle 40)",
            "rule": "A noun and participle in the genitive, grammatically independent of the main clause, express time or cause: τῆς ἑορτῆς μεσούσης (when the feast was half over); ἀνέμου μεγάλου πνέοντος (because a strong wind was blowing).",
        },
        {
            "title": "Possessive Pronouns Take the Article (Principle 41)",
            "rule": "An attributive possessive pronoun (ἐμός, σός, ὑμέτερος) always takes the article: ὁ καιρὸς ὁ ἐμός (my time); τὸ θέλημα τὸ ἐμόν (my will).",
        },
        {
            "title": "Sentence Questions: οὐ ('Yes') vs. μή ('No')",
            "rule": "In direct yes/no questions, οὐ / οὐχί expects an affirmative answer ('yes'), whereas μή / μήποτε expects a negative answer ('no').",
        },
        {
            "title": "δέ vs. ἀλλά and μέν … δέ Contrast",
            "rule": "Postpositive δέ marks a mild contrast or transition, while ἀλλά marks a sharp contrast; μέν … δέ balances two sides ('some indeed … but others').",
        },
    ],
    "37": [
        {
            "title": "Partitive Genitive (Principle 42)",
            "rule": "The whole from which a part is taken stands in the genitive: πλῆθος τῶν ἀσθενούντων; ὁ ἀναμάρτητος ὑμῶν; ἐκ τοῦ ὄχλου (some of the crowd, with τινές understood).",
        },
        {
            "title": "Genitive of General Time & Judicial Accusation",
            "rule": "The genitive expresses general time-within-which (ὄρθρου, at daybreak; νυκτός, by night) and the person accused after κατηγορέω (κατηγορεῖν αὐτοῦ).",
        },
        {
            "title": "Collective Singular with Plural Agreement",
            "rule": "A collective singular noun like ὁ ὄχλος (the crowd) can take a plural predicate adjective or verb by sense (7:49).",
        },
        {
            "title": "Third-Person Imperative (-τω)",
            "rule": "Third-person imperatives end in -τω / -σθω: ἐρχέσθω (let him come), πινέτω (let him drink), βαλέτω (let him cast).",
        },
    ],
    "38": [
        {
            "title": "Strong Denial: οὐ μή + Aorist Subjunctive (Principle 43)",
            "rule": "Emphatic denial of a future possibility uses οὐ μή with the aorist subjunctive: οὐ μὴ περιπατήσῃ ἐν τῇ σκοτίᾳ; θάνατον οὐ μὴ θεωρήσῃ εἰς τὸν αἰῶνα.",
        },
        {
            "title": "Second Aorist Passive (-ην, -ης, -η)",
            "rule": "Some verbs form a 2nd aorist passive without -θ-, adding -η- directly to the stem: ἐχάρη (he rejoiced, from χαίρω), ἐκρύβη (he hid himself, from κρύπτω).",
        },
        {
            "title": "Suspended Nominative for Emphasis",
            "rule": "A nominative occasionally stands at the head of a sentence outside the main grammar for emphasis before the sentence resumes (7:38; 8:40).",
        },
        {
            "title": "Case Governance of ἐν and περί",
            "rule": "ἐν always governs the dative (103 times so far in John), and περί in John always governs the genitive ('concerning').",
        },
    ],
    "39": [
        {
            "title": "τοιοῦτος With and Without the Article (Principle 44)",
            "rule": "Without the article, τοιοῦτος is general ('any such signs', τοιαῦτα σημεῖα); with the article, it characterizes a specific class ('such worshipers').",
        },
        {
            "title": "Contrary-to-Fact Conditions: Imperfect vs. Aorist (Principle 45)",
            "rule": "In εἰ + past ind. … past ind. + ἄν, the imperfect with ἄν points to present time (εἰ τυφλοὶ ἦτε, οὐκ ἂν εἴχετε ἁμαρτίαν, if you were blind now, you would not have sin), while the aorist with ἄν points to past time.",
        },
        {
            "title": "Word Questions vs. Sentence Questions",
            "rule": "Word questions ask who/what/how with interrogative pronouns or adverbs (τίς, πῶς, ποῦ); sentence questions expect yes (οὐ) or no (μή).",
        },
        {
            "title": "Triple-Augmented ἀνοίγω & Double-Augmented δύναμαι",
            "rule": "ἀνοίγω appears with irregular augments in John 9 (ἠνεῴχθησαν, ἀνέῳξεν, ἠνέῳξεν, ἤνοιξεν); δύναμαι takes ἠδύνατο.",
        },
    ],
    "40": [
        {
            "title": "Chapters 5–9 Review: Conditionals & Emphatic Negation",
            "rule": "Review all 4 conditional patterns (Principle 34), contrary-to-fact imperfect vs. aorist with ἄν (Principle 45), and emphatic denial with οὐ μή + aorist subjunctive (Principle 43).",
        },
        {
            "title": "Chapters 5–9 Review: Genitives, Datives & Infinitives",
            "rule": "Review the genitive of comparison (Principle 32), genitive absolute (Principle 40), partitive genitive (Principle 42), dative of time (Principle 37), and complementary infinitives (Principles 35–36).",
        },
        {
            "title": "Chapters 5–9 Review: Pronouns, Position & Verb Systems",
            "rule": "Review apposition (Principle 38), predicate position of πᾶς (Principle 39), possessive pronouns with the article (Principle 41), τοιοῦτος (Principle 44), and 2nd aorist passives.",
        },
    ],
}

PRACTICE = {
    "31": [
        gk_en("h31_1", "Review 5.2 (L21)", "Ἐν τούτῳ γινώσκομεν ὅτι ἐν αὐτῷ ἐσμέν.", "In this we know that we are in him.", ["In this we know that he is in us.", "We know that the truth is in us.", "By this all know that we are his disciples."]),
        gk_en("h31_2", "Review 5.2 (L22)", "Ὁ λέγων ἐν τῷ φωτὶ εἶναι, ἐν τῇ σκοτίᾳ ἐστὶν ἕως ἄρτι.", "He who says he is in the light is in the darkness until now.", ["He who walks in the light is not in darkness.", "The light shines in the darkness until now.", "He who knows the truth abides in the light."]),
        gk_en("h31_3", "Review 5.2 (L24)", "Ὁ ὁμολογῶν τὸν υἱὸν καὶ τὸν πατέρα ἔχει.", "He who confesses the Son has the Father also.", ["He who denies the Son does not have the Father.", "He who sees the Son has seen the Father.", "He who believes on the Son has eternal life."]),
        gk_en("h31_4", "Review 5.2 (L25)", "Πᾶς ὁ γεγεννημένος ἐκ τοῦ θεοῦ ἁμαρτίαν οὐ ποιεῖ.", "Every one who has been born of God does not commit sin.", ["Every one who believes on God is born of God.", "That which is born of the Spirit is spirit.", "No one who commits sin knows God."]),
        gk_en("h31_5", "Review 5.2 (L27)", "Τὴν κρίσιν πᾶσαν δέδωκεν τῷ υἱῷ.", "He has given all judgment to the Son.", ["He has given all things into the hand of the Son.", "The Son did not come to judge the world.", "This is the judgment that the light has come."]),
        en_gk("h31_6", "Review 5.3 (L21)", "On the third day the disciples came to the feast.", ["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ", "οἱ", "μαθηταὶ", "ἦλθον", "εἰς", "τὸν", "γάμον"], clauses=[[["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ"], ["οἱ", "μαθηταὶ"], ["ἦλθον"], ["εἰς", "τὸν", "γάμον"]]]),
        en_gk("h31_7", "Review 5.3 (L23)", "After this he went up into Jerusalem.", ["μετὰ", "τοῦτο", "ἀνέβη", "εἰς", "Ἱεροσόλυμα"], clauses=[[["μετὰ", "τοῦτο"], ["ἀνέβη"], ["εἰς", "Ἱεροσόλυμα"]]]),
        en_gk("h31_8", "Review 5.3 (L24)", "He built these temples.", ["ᾠκοδόμησεν", "τούτους", "τοὺς", "ναούς"], clauses=[[["ᾠκοδόμησεν"], ["τούτους", "τοὺς", "ναούς"]]]),
        en_gk("h31_9", "Review 5.3 (L26)", "The Son of man ascended into heaven.", ["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου", "ἀνέβη", "εἰς", "τὸν", "οὐρανόν"], clauses=[[["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου"], ["ἀνέβη"], ["εἰς", "τὸν", "οὐρανόν"]]]),
        en_gk("h31_10", "Review 5.3 (L28)", "It is necessary for me to go through Samaria.", ["δεῖ", "με", "διέρχεσθαι", "διὰ", "τῆς", "Σαμαρείας"], clauses=[[["δεῖ"], ["με"], ["διέρχεσθαι"], ["διὰ", "τῆς", "Σαμαρείας"]]]),
        en_gk("h31_11", "Review 5.3 (L29)", "I will worship God in this temple.", ["προσκυνήσω", "τῷ", "θεῷ", "ἐν", "τούτῳ", "τῷ", "ναῷ"], clauses=[[["προσκυνήσω"], ["τῷ", "θεῷ"], ["ἐν", "τούτῳ", "τῷ", "ναῷ"]]]),
        en_gk("h31_12", "Review 5.3 (L30)", "This did Jesus as a second miracle.", ["τοῦτο", "δεύτερον", "σημεῖον", "ἐποίησεν", "ὁ", "Ἰησοῦς"], clauses=[[["τοῦτο"], ["δεύτερον", "σημεῖον"], ["ἐποίησεν"], ["ὁ", "Ἰησοῦς"]]]),
    ],
    "32": [
        gk_en("h32_1", "Exercise 6(c).1", "Τεκνία μου, ταῦτα γράφω ὑμῖν ἵνα μὴ ἁμάρτητε.", "My little children, these things I write to you that ye may not sin.", ["My little children, sin no more lest something worse happen.", "These things I write to you that your joy may be fulfilled.", "I write to you because your sins have been forgiven."]),
        gk_en("h32_2", "Exercise 6(c).2", "Καὶ ἐάν τις ἁμάρτῃ, παράκλητον ἔχομεν πρὸς τὸν πατέρα Ἰησοῦν Χριστὸν δίκαιον, καὶ αὐτὸς ἱλασμός ἐστιν περὶ τῶν ἁμαρτιῶν ἡμῶν, οὐ περὶ τῶν ἡμετέρων δὲ μόνον ἀλλὰ καὶ περὶ ὅλου τοῦ κόσμου.", "And if anyone sins, we have an Advocate with the Father, Jesus Christ the righteous; and he is the propitiation for our sins, and not for ours only but also for the whole world.", ["If we confess our sins, he is faithful and righteous to forgive us.", "He who sins has not seen him nor known him.", "God sent his Son into the world that the world might be saved."]),
        gk_en("h32_3", "Exercise 6(c).3", "Καὶ ἐν τούτῳ γινώσκομεν ὅτι ἐγνώκαμεν αὐτόν, ἐὰν τὰς ἐντολὰς αὐτοῦ τηρῶμεν.", "And by this we know that we have come to know him, if we keep his commandments.", ["By this we know that we are in him, if we walk in the light.", "If we love him, we will keep his words.", "He who hears my word and believes has eternal life."]),
        gk_en("h32_4", "Exercise 6(c).4", "Ὁ λέγων ὅτι Ἔγνωκα αὐτὸν καὶ τὰς ἐντολὰς αὐτοῦ μὴ τηρῶν, ψεύστης ἐστίν, καὶ ἐν τούτῳ ἡ ἀλήθεια οὐκ ἔστιν.", "He who says, I have known him, and does not keep his commandments, is a liar, and in this one the truth is not.", ["If we say we have not sinned, we make him a liar.", "He who says he is in the light and hates his brother is in darkness.", "He who denies the Son does not have the Father."]),
        gk_en("h32_5", "Exercise 6(c).5", "Ὃς δʼ ἂν τηρῇ αὐτοῦ τὸν λόγον, ἀληθῶς ἐν τούτῳ ἡ ἀγάπη τοῦ θεοῦ τετελείωται.", "But whoever keeps his word, truly in this one the love of God has been perfected.", ["Whoever believes on him has eternal life.", "If anyone loves the world, the love of the Father is not in him.", "He who keeps my word shall never see death."]),
        gk_en("h32_6", "Exercise 6(c).6–7", "Ἐν τούτῳ γινώσκομεν ὅτι ἐν αὐτῷ ἐσμέν. ὁ λέγων ἐν αὐτῷ μένειν ὀφείλει καθὼς ἐκεῖνος περιεπάτησεν καὶ αὐτὸς περιπατεῖν.", "In this we know that we are in him. He who says he abides in him ought himself also to walk just as that one walked.", ["In this we know the truth, if we walk in the light.", "He who abides in my word is truly my disciple.", "He who follows me shall not walk in darkness."]),
        en_gk("h32_7", "Exercise 7.1", "He was lying down at the well.", ["κατέκειτο", "ἐπὶ", "τῇ", "πηγῇ"], clauses=[[["κατέκειτο"], ["ἐπὶ", "τῇ", "πηγῇ"]]]),
        en_gk("h32_8", "Exercise 7.2", "The sick man saw the Saviour coming unto him.", ["ὁ", "ἀσθενῶν", "εἶδεν", "τὸν", "σωτῆρα", "ἐρχόμενον", "πρὸς", "αὐτόν"], clauses=[[["ὁ", "ἀσθενῶν"], ["εἶδεν"], ["τὸν", "σωτῆρα"], ["ἐρχόμενον", "πρὸς", "αὐτόν"]]]),
        en_gk("h32_9", "Exercise 7.3", "The lame and the blind wish to become sound.", ["οἱ", "χωλοὶ", "καὶ", "οἱ", "τυφλοὶ", "θέλουσιν", "ὑγιεῖς", "γενέσθαι"], clauses=[[["οἱ", "χωλοὶ", "καὶ", "οἱ", "τυφλοὶ"], ["θέλουσιν"], ["ὑγιεῖς", "γενέσθαι"]]]),
        en_gk("h32_10", "Exercise 7.4", "The lame (man) has not any one who may throw him into the pool.", ["ὁ", "χωλὸς", "οὐκ", "ἔχει", "τινὰ", "ἵνα", "βάλῃ", "αὐτὸν", "εἰς", "τὴν", "κολυμβήθραν"], clauses=[[["ὁ", "χωλὸς"], ["οὐκ", "ἔχει"], ["τινὰ"]], [["ἵνα"]], [["βάλῃ"], ["αὐτὸν"], ["εἰς", "τὴν", "κολυμβήθραν"]]]),
        en_gk("h32_11", "Exercise 7.5", "O men, arise, take up your beds, and walk.", ["ἄνδρες,", "ἐγείρεσθε,", "ἄρατε", "τοὺς", "κραβάττους", "ὑμῶν,", "καὶ", "περιπατεῖτε"], clauses=[[["ἄνδρες,"]], [["ἐγείρεσθε,"]], [["ἄρατε"], ["τοὺς", "κραβάττους", "ὑμῶν,"]], [["καὶ"]], [["περιπατεῖτε"]]]),
        en_gk("h32_12", "Exercise 7.6", "These men took up their beds and were walking.", ["οὗτοι", "οἱ", "ἄνθρωποι", "ἦραν", "τοὺς", "κραβάττους", "αὐτῶν", "καὶ", "περιεπάτουν"], clauses=[[["οὗτοι", "οἱ", "ἄνθρωποι"], ["ἦραν"], ["τοὺς", "κραβάττους", "αὐτῶν"]], [["καὶ"]], [["περιεπάτουν"]]]),
        en_gk("h32_13", "Exercise 7.7", "They who were healed did not know who the man was who said to them, Behold ye have been made whole.", ["οἱ", "ἰαθέντες", "οὐκ", "ᾔδεισαν", "τίς", "ἦν", "ὁ", "ἄνθρωπος", "ὁ", "εἰπὼν", "αὐτοῖς,", "ἴδε", "ὑγιεῖς", "γεγόνατε"], clauses=[[["οἱ", "ἰαθέντες"], ["οὐκ", "ᾔδεισαν"]], [["τίς"], ["ἦν"], ["ὁ", "ἄνθρωπος", "ὁ", "εἰπὼν", "αὐτοῖς,"]], [["ἴδε"], ["ὑγιεῖς"], ["γεγόνατε"]]]),
        en_gk("h32_14", "Exercise 7.8", "He does not work and he shall not eat.", ["οὐκ", "ἐργάζεται", "καὶ", "οὐ", "φάγεται"], clauses=[[["οὐκ", "ἐργάζεται"]], [["καὶ"]], [["οὐ", "φάγεται"]]]),
        en_gk("h32_15", "Exercise 7.9", "Whatsoever thing this man may do, this thing I also will do.", ["ὅ", "τι", "ἂν", "οὗτος", "ὁ", "ἄνθρωπος", "ποιῇ,", "τοῦτο", "κἀγὼ", "ποιήσω"], clauses=[[["ὅ", "τι", "ἂν"], ["οὗτος", "ὁ", "ἄνθρωπος"], ["ποιῇ,"]], [["τοῦτο"], ["κἀγὼ"], ["ποιήσω"]]]),
        en_gk("h32_16", "Exercise 7.10", "I show him good works, but he will show me greater works than these.", ["δείκνυμι", "αὐτῷ", "καλὰ", "ἔργα,", "ἀλλʼ", "αὐτὸς", "δείξει", "μοι", "μείζονα", "τούτων", "ἔργα"], clauses=[[["δείκνυμι"], ["αὐτῷ"], ["καλὰ", "ἔργα,"]], [["ἀλλʼ"]], [["αὐτὸς"], ["δείξει"], ["μοι"], ["μείζονα", "τούτων", "ἔργα"]]]),
    ],
    "33": [
        gk_en("h33_1", "Exercise 7.1", "Εἰ ταῦτα ποιεῖς, φανέρωσον σεαυτὸν τῷ κόσμῳ.", "If thou doest these things, manifest thyself to the world.", ["If thou knowest these things, speak to the world.", "Whoever does these things manifests God to the world.", "If he does these works, we will believe on him."]),
        gk_en("h33_2", "Exercise 7.2", "Εἰ ἐμὲ ᾔδειτε, καὶ τὸν πατέρα μου ἂν ᾔδειτε.", "If ye knew me, ye would know my Father also.", ["If ye know me, ye will know my Father also.", "If ye believed Moses, ye would believe me.", "Neither me nor my Father do ye know."]),
        gk_en("h33_3", "Exercise 7.3", "Εἰ ὁ θεὸς πατὴρ ὑμῶν ἦν, ἠγαπᾶτε ἂν ἐμέ.", "If God were your Father, ye would love me.", ["If ye love God, ye will keep my commandments.", "If God sent me, why do ye not believe me?", "Because God is your Father, ye love me."]),
        gk_en("h33_4", "Exercise 7.4", "Εἰ ἀλήθειαν λέγω, διὰ τί ὑμεῖς οὐ πιστεύετέ μοι;", "If I speak truth, why do ye not believe me?", ["If I bear witness of myself, my witness is not true.", "If I told you earthly things, why did ye not hear?", "Because I speak the truth, ye seek to kill me."]),
        gk_en("h33_5", "Exercise 7.5", "Ἐάν τις διψᾷ, ἐρχέσθω πρός με καὶ πινέτω.", "If anyone thirsts, let him come to me and drink.", ["Whoever drinks of this water shall never thirst.", "If anyone hears my voice, let him follow me.", "If anyone is hungry, let him come to me."]),
        gk_en("h33_6", "Exercise 7.6", "Ἐὰν κρίνω δὲ ἐγώ, ἡ κρίσις ἡ ἐμὴ ἀληθινή ἐστιν.", "Yet if I judge, my judgment is true.", ["I can do nothing of myself; as I hear, I judge.", "My judgment is just because I seek the will of him who sent me.", "If I bear witness concerning myself, my witness is not true."]),
        gk_en("h33_7", "Exercise 7.7", "Ἐὰν ὑμεῖς μείνητε ἐν τῷ λόγῳ τῷ ἐμῷ, ἀληθῶς μαθηταί μού ἐστε.", "If ye abide in my word, truly ye are my disciples.", ["If ye keep my commandments, ye abide in my love.", "Every one who hears my word is my disciple.", "If ye know the truth, the truth shall set you free."]),
        en_gk("h33_8", "Exercise 8.1", "He who heareth the voice of the Son of God and who believeth on his name has eternal life.", ["ὁ", "ἀκούων", "τῆς", "φωνῆς", "τοῦ", "υἱοῦ", "τοῦ", "θεοῦ", "καὶ", "πιστεύων", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ", "ἔχει", "ζωὴν", "αἰώνιον"], clauses=[[["ὁ", "ἀκούων", "τῆς", "φωνῆς", "τοῦ", "υἱοῦ", "τοῦ", "θεοῦ", "καὶ", "πιστεύων", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ"], ["ἔχει"], ["ζωὴν", "αἰώνιον"]]]),
        en_gk("h33_9", "Exercise 8.2", "He who is in the grave will hear his voice.", ["ὁ", "ὢν", "ἐν", "τῷ", "μνημείῳ", "ἀκούσει", "τῆς", "φωνῆς", "αὐτοῦ"], clauses=[[["ὁ", "ὢν", "ἐν", "τῷ", "μνημείῳ"], ["ἀκούσει"], ["τῆς", "φωνῆς", "αὐτοῦ"]]]),
        en_gk("h33_10", "Exercise 8.3", "He is not able to do anything of himself.", ["οὐ", "δύναται", "ποιεῖν", "ἀφʼ", "ἑαυτοῦ", "οὐδέν"], clauses=[[["οὐ", "δύναται"], ["ποιεῖν"], ["ἀφʼ", "ἑαυτοῦ"], ["οὐδέν"]]]),
        en_gk("h33_11", "Exercise 8.4", "His judgment is not just, because he seeks his own will.", ["ἡ", "κρίσις", "αὐτοῦ", "οὐκ", "ἔστιν", "δικαία,", "ὅτι", "ζητεῖ", "τὸ", "θέλημα", "τὸ", "ἴδιον"], clauses=[[["ἡ", "κρίσις", "αὐτοῦ"], ["οὐκ", "ἔστιν"], ["δικαία,"]], [["ὅτι"]], [["ζητεῖ"], ["τὸ", "θέλημα", "τὸ", "ἴδιον"]]]),
        en_gk("h33_12", "Exercise 8.5", "The works which I do, another is not able to do.", ["τὰ", "ἔργα", "ἃ", "ἐγὼ", "ποιῶ,", "ἄλλος", "οὐ", "δύναται", "ποιεῖν"], clauses=[[["τὰ", "ἔργα"]], [["ἃ"], ["ἐγὼ"], ["ποιῶ,"]], [["ἄλλος"], ["οὐ", "δύναται"], ["ποιεῖν"]]]),
        en_gk("h33_13", "Exercise 8.6", "He searches the Scriptures, because in them he thinks to find the truth.", ["ἐραυνᾷ", "τὰς", "γραφάς,", "ὅτι", "ἐν", "αὐταῖς", "δοκεῖ", "εὑρεῖν", "τὴν", "ἀλήθειαν"], clauses=[[["ἐραυνᾷ"], ["τὰς", "γραφάς,"]], [["ὅτι"]], [["ἐν", "αὐταῖς"], ["δοκεῖ"], ["εὑρεῖν"], ["τὴν", "ἀλήθειαν"]]]),
        en_gk("h33_14", "Exercise 8.7", "He has come in his own name, and no one will receive him.", ["ἐλήλυθεν", "ἐν", "τῷ", "ὀνόματι", "τῷ", "ἰδίῳ,", "καὶ", "οὐδεὶς", "λήμψεται", "αὐτόν"], clauses=[[["ἐλήλυθεν"], ["ἐν", "τῷ", "ὀνόματι", "τῷ", "ἰδίῳ,"]], [["καὶ"]], [["οὐδεὶς"], ["λήμψεται"], ["αὐτόν"]]]),
    ],
    "34": [
        gk_en("h34_1", "Exercise 6(c).1", "Γράφω ὑμῖν, τεκνία, ὅτι ἀφέωνται ὑμῖν αἱ ἁμαρτίαι διὰ τὸ ὄνομα αὐτοῦ.", "I write to you, little children, because your sins have been forgiven you for his name's sake.", ["I write to you, little children, that ye may not sin.", "I wrote to you, children, because ye have known the Father.", "I write to you because the word of God abides in you."]),
        gk_en("h34_2", "Exercise 6(c).2", "Γράφω ὑμῖν, πατέρες, ὅτι ἐγνώκατε τὸν ἀπʼ ἀρχῆς.", "I write to you, fathers, because ye have known him who is from the beginning.", ["I write to you, fathers, because I know you.", "I write to you, young men, because ye have conquered the evil one.", "I wrote to you, children, because ye know the truth."]),
        gk_en("h34_3", "Exercise 6(c).3", "Γράφω ὑμῖν, νεανίσκοι, ὅτι νενικήκατε τὸν πονηρόν.", "I write to you, young men, because ye have conquered the evil one.", ["I write to you, young men, because ye are strong.", "I write to you, fathers, because ye have known him from the beginning.", "I write to you, children, because your sins are forgiven."]),
        gk_en("h34_4", "Exercise 6(c).4", "Ἔγραψα ὑμῖν, παιδία, ὅτι ἐγνώκατε τὸν πατέρα.", "I wrote to you, children, because ye have known the Father.", ["I write to you, little children, because your sins are forgiven.", "I wrote to you, fathers, because ye have known him from the beginning.", "I wrote to you because ye do not know the truth."]),
        gk_en("h34_5", "Exercise 6(c).5–6", "Ἔγραψα ὑμῖν, νεανίσκοι, ὅτι ἰσχυροί ἐστε καὶ ὁ λόγος τοῦ θεοῦ ἐν ὑμῖν μένει καὶ νενικήκατε τὸν πονηρόν.", "I wrote to you, young men, because ye are strong, and the word of God abides in you, and ye have conquered the evil one.", ["I wrote to you, fathers, because ye have known the Father and kept his word.", "I write to you, children, because the truth abides in you forever.", "I wrote to you, young men, that ye may not love the world."]),
        en_gk("h34_6", "Exercise 7.1", "On the third day Jesus went up into the mountain.", ["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ", "ἀνέβη", "ὁ", "Ἰησοῦς", "εἰς", "τὸ", "ὄρος"], clauses=[[["τῇ", "ἡμέρᾳ", "τῇ", "τρίτῃ"], ["ἀνέβη"], ["ὁ", "Ἰησοῦς"], ["εἰς", "τὸ", "ὄρος"]]]),
        en_gk("h34_7", "Exercise 7.2", "He knows what he intends to do.", ["οἶδεν", "τί", "μέλλει", "ποιεῖν"], clauses=[[["οἶδεν"]], [["τί"], ["μέλλει"], ["ποιεῖν"]]]),
        en_gk("h34_8", "Exercise 7.3", "This little boy had five barley loaves, but he gave them to that sick man.", ["τοῦτο", "τὸ", "παιδάριον", "εἶχεν", "πέντε", "ἄρτους", "κριθίνους,", "ἀλλʼ", "ἔδωκεν", "αὐτοὺς", "ἐκείνῳ", "τῷ", "ἀσθενοῦντι"], clauses=[[["τοῦτο", "τὸ", "παιδάριον"], ["εἶχεν"], ["πέντε", "ἄρτους", "κριθίνους,"]], [["ἀλλʼ"]], [["ἔδωκεν"], ["αὐτοὺς"], ["ἐκείνῳ", "τῷ", "ἀσθενοῦντι"]]]),
        en_gk("h34_9", "Exercise 7.4", "Do thou make him to sit down.", ["ποίησον", "αὐτὸν", "ἀναπεσεῖν"], clauses=[[["ποίησον"], ["αὐτὸν"], ["ἀναπεσεῖν"]]]),
        en_gk("h34_10", "Exercise 7.5", "He distributed the bread to those sitting down.", ["διέδωκεν", "τοὺς", "ἄρτους", "τοῖς", "ἀνακειμένοις"], clauses=[[["διέδωκεν"], ["τοὺς", "ἄρτους"], ["τοῖς", "ἀνακειμένοις"]]]),
        en_gk("h34_11", "Exercise 7.6", "The fragments which remained filled six baskets.", ["τὰ", "κλάσματα", "ἃ", "ἐπερίσσευσαν", "ἐγέμισαν", "ἓξ", "κοφίνους"], clauses=[[["τὰ", "κλάσματα"]], [["ἃ"], ["ἐπερίσσευσαν"]], [["ἐγέμισαν"], ["ἓξ", "κοφίνους"]]]),
        en_gk("h34_12", "Exercise 7.7", "They embarked in the boat and went beyond the sea into the city.", ["ἐνέβησαν", "εἰς", "τὸ", "πλοῖον", "καὶ", "ἦλθον", "πέραν", "τῆς", "θαλάσσης", "εἰς", "τὴν", "πόλιν"], clauses=[[["ἐνέβησαν"], ["εἰς", "τὸ", "πλοῖον"]], [["καὶ"]], [["ἦλθον"], ["πέραν", "τῆς", "θαλάσσης"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h34_13", "Exercise 7.8", "He wishes to take them into the boat, but they are afraid.", ["θέλει", "λαβεῖν", "αὐτοὺς", "εἰς", "τὸ", "πλοῖον,", "ἀλλὰ", "φοβοῦνται"], clauses=[[["θέλει"], ["λαβεῖν"], ["αὐτοὺς"], ["εἰς", "τὸ", "πλοῖον,"]], [["ἀλλὰ"]], [["φοβοῦνται"]]]),
        en_gk("h34_14", "Exercise 7.9", "Work thou for the meat which abideth unto eternal life.", ["ἐργάζου", "τὴν", "βρῶσιν", "τὴν", "μένουσαν", "εἰς", "ζωὴν", "αἰώνιον"], clauses=[[["ἐργάζου"], ["τὴν", "βρῶσιν", "τὴν", "μένουσαν", "εἰς", "ζωὴν", "αἰώνιον"]]]),
        en_gk("h34_15", "Exercise 7.10", "What must I do that I may work the works of God?", ["τί", "δεῖ", "με", "ποιεῖν", "ἵνα", "ἐργάζωμαι", "τὰ", "ἔργα", "τοῦ", "θεοῦ;"], clauses=[[["τί"], ["δεῖ"], ["με"], ["ποιεῖν"]], [["ἵνα"]], [["ἐργάζωμαι"], ["τὰ", "ἔργα", "τοῦ", "θεοῦ;"]]]),
        en_gk("h34_16", "Exercise 7.11", "The father will give bread to his sons.", ["ὁ", "πατὴρ", "δώσει", "ἄρτον", "τοῖς", "υἱοῖς", "αὐτοῦ"], clauses=[[["ὁ", "πατὴρ"], ["δώσει"], ["ἄρτον"], ["τοῖς", "υἱοῖς", "αὐτοῦ"]]]),
    ],
    "35": [
        gk_en("h35_1", "Exercise 6(c).1", "Μὴ ἀγαπᾶτε τὸν κόσμον μηδὲ τὰ ἐν τῷ κόσμῳ.", "Do not love the world, nor the things in the world.", ["God so loved the world that he gave his Son.", "Do not judge the world, nor those in the world.", "Love one another, and not the world."]),
        gk_en("h35_2", "Exercise 6(c).2", "Ἐάν τις ἀγαπᾷ τὸν κόσμον, οὐκ ἔστιν ἡ ἀγάπη τοῦ πατρὸς ἐν αὐτῷ.", "If anyone loves the world, the love of the Father is not in him.", ["If anyone keeps his word, the love of God is perfected in him.", "If anyone hates his brother, he is in darkness.", "Whoever loves the Son loves the Father also."]),
        gk_en("h35_3", "Exercise 6(c).3", "Ὅτι πᾶν τὸ ἐν τῷ κόσμῳ, ἡ ἐπιθυμία τῆς σαρκὸς καὶ ἡ ἐπιθυμία τῶν ὀφθαλμῶν καὶ ἡ ἀλαζονεία τοῦ βίου, οὐκ ἔστιν ἐκ τοῦ πατρός, ἀλλὰ ἐκ τοῦ κόσμου ἐστίν.", "Because all that is in the world—the desire of the flesh and the desire of the eyes and the pride of life—is not of the Father, but is of the world.", ["Because the light came into the world, and men loved darkness rather than light.", "Because everything that is born of flesh is flesh, and what is born of Spirit is spirit.", "Because the world was made through him, yet the world did not know him."]),
        gk_en("h35_4", "Exercise 6(c).4", "Καὶ ὁ κόσμος παράγεται καὶ ἡ ἐπιθυμία αὐτοῦ, ὁ δὲ ποιῶν τὸ θέλημα τοῦ θεοῦ μένει εἰς τὸν αἰῶνα.", "And the world is passing away and its desire, but he who does the will of God abides forever.", ["The darkness is passing away and the true light already shines.", "He who eats this bread shall live forever.", "He who does the truth comes to the light."]),
        en_gk("h35_5", "Exercise 7.1", "No one is able to come into the city.", ["οὐδεὶς", "δύναται", "ἐλθεῖν", "εἰς", "τὴν", "πόλιν"], clauses=[[["οὐδεὶς"], ["δύναται"], ["ἐλθεῖν"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h35_6", "Exercise 7.2", "He will come at the last day.", ["ἐλεύσεται", "τῇ", "ἐσχάτῃ", "ἡμέρᾳ"], clauses=[[["ἐλεύσεται"], ["τῇ", "ἐσχάτῃ", "ἡμέρᾳ"]]]),
        en_gk("h35_7", "Exercise 7.3", "Has any one ever seen the Father?", ["μή", "τις", "ἑώρακεν", "τὸν", "πατέρα", "πώποτε;"], clauses=[[["μή", "τις"], ["ἑώρακεν"], ["τὸν", "πατέρα"], ["πώποτε;"]]]),
        en_gk("h35_8", "Exercise 7.4", "They ate manna in the wilderness, and died there.", ["ἔφαγον", "τὸ", "μάννα", "ἐν", "τῇ", "ἐρήμῳ,", "καὶ", "ἐκεῖ", "ἀπέθανον"], clauses=[[["ἔφαγον"], ["τὸ", "μάννα"], ["ἐν", "τῇ", "ἐρήμῳ,"]], [["καὶ"]], [["ἐκεῖ"], ["ἀπέθανον"]]]),
        en_gk("h35_9", "Exercise 7.5", "I will give to him eternal life.", ["δώσω", "αὐτῷ", "ζωὴν", "αἰώνιον"], clauses=[[["δώσω"], ["αὐτῷ"], ["ζωὴν", "αἰώνιον"]]]),
        en_gk("h35_10", "Exercise 7.6", "How is this man able to give to us eternal life?", ["πῶς", "δύναται", "οὗτος", "ὁ", "ἄνθρωπος", "δοῦναι", "ἡμῖν", "ζωὴν", "αἰώνιον;"], clauses=[[["πῶς"], ["δύναται"], ["οὗτος", "ὁ", "ἄνθρωπος"], ["δοῦναι"], ["ἡμῖν"], ["ζωὴν", "αἰώνιον;"]]]),
        en_gk("h35_11", "Exercise 7.7", "He was teaching in the city, but no one was believing his testimony.", ["ἐδίδασκεν", "ἐν", "τῇ", "πόλει,", "ἀλλʼ", "οὐδεὶς", "ἐπίστευεν", "τῇ", "μαρτυρίᾳ", "αὐτοῦ"], clauses=[[["ἐδίδασκεν"], ["ἐν", "τῇ", "πόλει,"]], [["ἀλλʼ"]], [["οὐδεὶς"], ["ἐπίστευεν"], ["τῇ", "μαρτυρίᾳ", "αὐτοῦ"]]]),
        en_gk("h35_12", "Exercise 7.8", "He answered and said to them, Come and follow me, and I will give you the bread of life which cometh down from heaven, and you shall live forever.", ["ἀπεκρίθη", "καὶ", "εἶπεν", "αὐτοῖς,", "ἔρχεσθε", "καὶ", "ἀκολουθεῖτέ", "μοι,", "καὶ", "δώσω", "ὑμῖν", "τὸν", "ἄρτον", "τῆς", "ζωῆς", "τὸν", "καταβαίνοντα", "ἐκ", "τοῦ", "οὐρανοῦ,", "καὶ", "ζήσετε", "εἰς", "τὸν", "αἰῶνα"], clauses=[[["ἀπεκρίθη"], ["καὶ"], ["εἶπεν"], ["αὐτοῖς,"]], [["ἔρχεσθε"], ["καὶ"], ["ἀκολουθεῖτέ", "μοι,"]], [["καὶ"]], [["δώσω"], ["ὑμῖν"], ["τὸν", "ἄρτον", "τῆς", "ζωῆς", "τὸν", "καταβαίνοντα", "ἐκ", "τοῦ", "οὐρανοῦ,"]], [["καὶ"]], [["ζήσετε"], ["εἰς", "τὸν", "αἰῶνα"]]]),
    ],
    "36": [
        gk_en("h36_1", "Exercise 6(c).1–2", "Παιδία, ἐσχάτη ὥρα ἐστίν, καὶ καθὼς ἠκούσατε ὅτι ἀντίχριστος ἔρχεται, καὶ νῦν ἀντίχριστοι πολλοὶ γεγόνασιν· ὅθεν γινώσκομεν ὅτι ἐσχάτη ὥρα ἐστίν.", "Children, it is the last hour; and as ye heard that antichrist is coming, even now many antichrists have come; whence we know that it is the last hour.", ["Children, the hour is coming when the dead shall hear his voice.", "As ye heard from the beginning, the Christ is coming into the world.", "We know that the last day is near, because many false prophets have come."]),
        gk_en("h36_2", "Exercise 6(c).3", "Ἐξ ἡμῶν ἐξῆλθαν, ἀλλʼ οὐκ ἦσαν ἐξ ἡμῶν.", "They went out from us, but they were not of us.", ["They came to us, because they were of us.", "We went out from the world, because we are not of the world.", "They departed from him, and walked with him no longer."]),
        gk_en("h36_3", "Exercise 6(c).4–5", "Εἰ γὰρ ἐξ ἡμῶν ἦσαν, μεμενήκεισαν ἂν μεθʼ ἡμῶν· ἀλλʼ ἵνα φανερωθῶσιν ὅτι οὐκ εἰσὶν πάντες ἐξ ἡμῶν.", "For if they had been of us, they would have remained with us; but [they went out] that they might be made manifest that not all are of us.", ["If they had known us, they would have received our testimony.", "Because they were with us, they remained until the last hour.", "They remained with us that the truth might be made manifest."]),
        gk_en("h36_4", "Exercise 6(c).6", "Καὶ ὑμεῖς χρῖσμα ἔχετε ἀπὸ τοῦ ἁγίου, καὶ οἴδατε πάντα.", "And ye have an anointing from the Holy One, and ye know all things.", ["Ye have eternal life from the Father, and ye know him.", "Ye have received the Spirit of truth, who teaches you all things.", "Ye know the truth, and no lie is of the truth."]),
        gk_en("h36_5", "Exercise 6(c).7", "Οὐκ ἔγραψα ὑμῖν ὅτι οὐκ οἴδατε τὴν ἀλήθειαν, ἀλλʼ ὅτι οἴδατε αὐτήν, καὶ ὅτι πᾶν ψεῦδος ἐκ τῆς ἀληθείας οὐκ ἔστιν.", "I did not write to you because ye do not know the truth, but because ye know it, and because no lie is of the truth.", ["I wrote to you that ye might know the truth and not be deceived.", "I did not come to judge you, because ye know the truth.", "He who speaks a lie does not know the truth."]),
        en_gk("h36_6", "Exercise 7.1", "This man was not willing to walk there, because the crowd was seeking to take him.", ["οὗτος", "ὁ", "ἄνθρωπος", "οὐκ", "ἤθελεν", "ἐκεῖ", "περιπατεῖν,", "ὅτι", "ὁ", "ὄχλος", "ἐζήτει", "αὐτὸν", "πιάσαι"], clauses=[[["οὗτος", "ὁ", "ἄνθρωπος"], ["οὐκ", "ἤθελεν"], ["ἐκεῖ"], ["περιπατεῖν,"]], [["ὅτι"]], [["ὁ", "ὄχλος"], ["ἐζήτει"], ["αὐτὸν"], ["πιάσαι"]]]),
        en_gk("h36_7", "Exercise 7.2", "Come down and go into the city, that thy brothers may behold thee.", ["κατάβηθι", "καὶ", "ὕπαγε", "εἰς", "τὴν", "πόλιν,", "ἵνα", "οἱ", "ἀδελφοί", "σου", "θεωρήσωσίν", "σε"], clauses=[[["κατάβηθι"]], [["καὶ"]], [["ὕπαγε"], ["εἰς", "τὴν", "πόλιν,"]], [["ἵνα"]], [["οἱ", "ἀδελφοί", "σου"], ["θεωρήσωσίν", "σε"]]]),
        en_gk("h36_8", "Exercise 7.3", "My brother did not believe his testimony.", ["ὁ", "ἀδελφός", "μου", "οὐκ", "ἐπίστευσεν", "τῇ", "μαρτυρίᾳ", "αὐτοῦ"], clauses=[[["ὁ", "ἀδελφός", "μου"], ["οὐκ", "ἐπίστευσεν"], ["τῇ", "μαρτυρίᾳ", "αὐτοῦ"]]]),
        en_gk("h36_9", "Exercise 7.4", "The world will hate me because I love the truth.", ["ὁ", "κόσμος", "μισήσει", "με", "ὅτι", "ἐγὼ", "ἀγαπῶ", "τὴν", "ἀλήθειαν"], clauses=[[["ὁ", "κόσμος"], ["μισήσει"], ["με"]], [["ὅτι"]], [["ἐγὼ"], ["ἀγαπῶ"], ["τὴν", "ἀλήθειαν"]]]),
        en_gk("h36_10", "Exercise 7.5", "His works are evil because he does not believe the truth.", ["τὰ", "ἔργα", "αὐτοῦ", "πονηρά", "ἐστιν", "ὅτι", "οὐ", "πιστεύει", "τῇ", "ἀληθείᾳ"], clauses=[[["τὰ", "ἔργα", "αὐτοῦ"], ["πονηρά"], ["ἐστιν"]], [["ὅτι"]], [["οὐ", "πιστεύει"], ["τῇ", "ἀληθείᾳ"]]]),
        en_gk("h36_11", "Exercise 7.6", "He intends to go up to the feast.", ["μέλλει", "ἀναβαίνειν", "εἰς", "τὴν", "ἑορτήν"], clauses=[[["μέλλει"], ["ἀναβαίνειν"], ["εἰς", "τὴν", "ἑορτήν"]]]),
        en_gk("h36_12", "Exercise 7.7", "Where is this man? I saw him, but now I see him no longer.", ["ποῦ", "ἐστιν", "οὗτος", "ὁ", "ἄνθρωπος;", "εἶδον", "αὐτόν,", "ἀλλὰ", "νῦν", "οὐκέτι", "βλέπω", "αὐτόν"], clauses=[[["ποῦ"], ["ἐστιν"], ["οὗτος", "ὁ", "ἄνθρωπος;"]], [["εἶδον"], ["αὐτόν,"]], [["ἀλλὰ"]], [["νῦν"], ["οὐκέτι", "βλέπω"], ["αὐτόν"]]]),
        en_gk("h36_13", "Exercise 7.8", "He who does the truth, will know concerning the testimony, whether it is of God or of man.", ["ὁ", "ποιῶν", "τὴν", "ἀλήθειαν", "γνώσεται", "περὶ", "τῆς", "μαρτυρίας,", "πότερον", "ἐκ", "τοῦ", "θεοῦ", "ἐστιν", "ἢ", "ἐξ", "ἀνθρώπου"], clauses=[[["ὁ", "ποιῶν", "τὴν", "ἀλήθειαν"], ["γνώσεται"], ["περὶ", "τῆς", "μαρτυρίας,"]], [["πότερον"], ["ἐκ", "τοῦ", "θεοῦ"], ["ἐστιν"], ["ἢ", "ἐξ", "ἀνθρώπου"]]]),
        en_gk("h36_14", "Exercise 7.9", "Who seeks to kill thee? Be not afraid, he is not able to find you.", ["τίς", "σε", "ζητεῖ", "ἀποκτεῖναι;", "μὴ", "φοβοῦ,", "οὐ", "δύναται", "ὑμᾶς", "εὑρεῖν"], clauses=[[["τίς"], ["σε"], ["ζητεῖ"], ["ἀποκτεῖναι;"]], [["μὴ", "φοβοῦ,"]], [["οὐ", "δύναται"], ["ὑμᾶς"], ["εὑρεῖν"]]]),
        en_gk("h36_15", "Exercise 7.10", "No one laid his hand upon my brother.", ["οὐδεὶς", "ἐπέβαλεν", "ἐπὶ", "τὸν", "ἀδελφόν", "μου", "τὴν", "χεῖρα"], clauses=[[["οὐδεὶς"], ["ἐπέβαλεν"], ["ἐπὶ", "τὸν", "ἀδελφόν", "μου"], ["τὴν", "χεῖρα"]]]),
    ],
    "37": [
        gk_en("h37_1", "Exercise 6(c).1–2", "Τίς ἐστιν ὁ ψεύστης εἰ μὴ ὁ ἀρνούμενος ὅτι Ἰησοῦς οὐκ ἔστιν ὁ Χριστός; οὗτός ἐστιν ὁ ἀντίχριστος, ὁ ἀρνούμενος τὸν πατέρα καὶ τὸν υἱόν.", "Who is the liar except he who denies that Jesus is the Christ? This is the antichrist, he who denies the Father and the Son.", ["Who is the liar except he who says he knows God and hates his brother?", "Every one who believes that Jesus is the Christ has been born of God.", "This is the prophet who comes into the world."]),
        gk_en("h37_2", "Exercise 6(c).3–4", "Πᾶς ὁ ἀρνούμενος τὸν υἱὸν οὐδὲ τὸν πατέρα ἔχει· ὁ ὁμολογῶν τὸν υἱὸν καὶ τὸν πατέρα ἔχει.", "Every one who denies the Son does not have the Father either; he who confesses the Son has the Father also.", ["Every one who loves the Father loves the Son also.", "He who hears the Son hears the Father who sent him.", "No one comes to the Father except through the Son."]),
        gk_en("h37_3", "Exercise 6(c).5", "Ὑμεῖς ὃ ἠκούσατε ἀπʼ ἀρχῆς, ἐν ὑμῖν μενέτω.", "As for you, let that which ye heard from the beginning abide in you.", ["That which we have heard from the beginning we declare to you.", "Abide in me, and my words will abide in you.", "Let the truth which ye know abide in you forever."]),
        gk_en("h37_4", "Exercise 6(c).6", "Ἐὰν ἐν ὑμῖν μείνῃ ὃ ἀπʼ ἀρχῆς ἠκούσατε, καὶ ὑμεῖς ἐν τῷ υἱῷ καὶ ἐν τῷ πατρὶ μενεῖτε.", "If that which ye heard from the beginning abides in you, ye also shall abide in the Son and in the Father.", ["If ye keep my word, the Father and the Son will abide with you.", "If we walk in the light, we have fellowship with the Father.", "Whoever abides in the Son has eternal life."]),
        gk_en("h37_5", "Exercise 6(c).7", "Καὶ αὕτη ἐστὶν ἡ ἐπαγγελία ἣν αὐτὸς ἐπηγγείλατο ἡμῖν, τὴν ζωὴν τὴν αἰώνιον.", "And this is the promise which he himself promised us: eternal life.", ["And this is the message which we heard from him: God is light.", "And this is eternal life, that they may know the only true God.", "And this is the testimony that God gave us eternal life."]),
        en_gk("h37_6", "Exercise 7.1", "The Son of Man will come at the last day.", ["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου", "ἐλεύσεται", "τῇ", "ἐσχάτῃ", "ἡμέρᾳ"], clauses=[[["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου"], ["ἐλεύσεται"], ["τῇ", "ἐσχάτῃ", "ἡμέρᾳ"]]]),
        en_gk("h37_7", "Exercise 7.2", "Let him come unto me and I will give him the water of life.", ["ἐρχέσθω", "πρός", "με", "καὶ", "δώσω", "αὐτῷ", "τὸ", "ὕδωρ", "τῆς", "ζωῆς"], clauses=[[["ἐρχέσθω"], ["πρός", "με"]], [["καὶ"]], [["δώσω"], ["αὐτῷ"], ["τὸ", "ὕδωρ", "τῆς", "ζωῆς"]]]),
        en_gk("h37_8", "Exercise 7.3", "He who believeth on the name of the Saviour of the world shall have eternal life.", ["ὁ", "πιστεύων", "εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου", "ἕξει", "ζωὴν", "αἰώνιον"], clauses=[[["ὁ", "πιστεύων", "εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου"], ["ἕξει"], ["ζωὴν", "αἰώνιον"]]]),
        en_gk("h37_9", "Exercise 7.4", "Those who believed on him received the Holy Spirit.", ["οἱ", "πιστεύσαντες", "εἰς", "αὐτὸν", "ἔλαβον", "τὸ", "πνεῦμα", "τὸ", "ἅγιον"], clauses=[[["οἱ", "πιστεύσαντες", "εἰς", "αὐτὸν"], ["ἔλαβον"], ["τὸ", "πνεῦμα", "τὸ", "ἅγιον"]]]),
        en_gk("h37_10", "Exercise 7.5", "They heard Jesus speaking these words unto the disciples.", ["ἤκουσαν", "τοῦ", "Ἰησοῦ", "λαλοῦντος", "τούτους", "τοὺς", "λόγους", "τοῖς", "μαθηταῖς"], clauses=[[["ἤκουσαν"], ["τοῦ", "Ἰησοῦ", "λαλοῦντος"], ["τούτους", "τοὺς", "λόγους"], ["τοῖς", "μαθηταῖς"]]]),
        en_gk("h37_11", "Exercise 7.6", "Is this truly the Saviour?", ["οὗτός", "ἐστιν", "ἀληθῶς", "ὁ", "σωτήρ;"], clauses=[[["οὗτός", "ἐστιν"], ["ἀληθῶς"], ["ὁ", "σωτήρ;"]]]),
        en_gk("h37_12", "Exercise 7.7", "Many wished to take him, but no one laid his hand upon him.", ["πολλοὶ", "ἤθελον", "πιάσαι", "αὐτόν,", "ἀλλʼ", "οὐδεὶς", "ἐπέβαλεν", "ἐπʼ", "αὐτὸν", "τὴν", "χεῖρα"], clauses=[[["πολλοὶ"], ["ἤθελον"], ["πιάσαι"], ["αὐτόν,"]], [["ἀλλʼ"]], [["οὐδεὶς"], ["ἐπέβαλεν"], ["ἐπʼ", "αὐτὸν"], ["τὴν", "χεῖρα"]]]),
        en_gk("h37_13", "Exercise 7.8", "Does the law judge a woman except it first hear from her?", ["μὴ", "ὁ", "νόμος", "κρίνει", "τὴν", "γυναῖκα", "ἐὰν", "μὴ", "ἀκούσῃ", "πρῶτον", "παρʼ", "αὐτῆς;"], clauses=[[["μὴ"], ["ὁ", "νόμος"], ["κρίνει"], ["τὴν", "γυναῖκα"]], [["ἐὰν", "μὴ"], ["ἀκούσῃ"], ["πρῶτον"], ["παρʼ", "αὐτῆς;"]]]),
        en_gk("h37_14", "Exercise 7.9", "Dost thou also believe on him?", ["καὶ", "σὺ", "πιστεύεις", "εἰς", "αὐτόν;"], clauses=[[["καὶ", "σὺ"], ["πιστεύεις"], ["εἰς", "αὐτόν;"]]]),
        en_gk("h37_15", "Exercise 7.10", "Jesus bowed down and wrote on the ground with his finger.", ["ὁ", "Ἰησοῦς", "κύψας", "τῷ", "δακτύλῳ", "κατέγραφεν", "εἰς", "τὴν", "γῆν"], clauses=[[["ὁ", "Ἰησοῦς"], ["κύψας"], ["τῷ", "δακτύλῳ"], ["κατέγραφεν"], ["εἰς", "τὴν", "γῆν"]]]),
    ],
    "38": [
        gk_en("h38_1", "Exercise 6(c).1", "Ταῦτα ἔγραψα ὑμῖν περὶ τῶν πλανώντων ὑμᾶς.", "These things I wrote to you concerning those who deceive you.", ["These things I spoke to you that ye might not be deceived.", "I wrote to you concerning the truth which ye know.", "These things we write to you concerning the Word of life."]),
        gk_en("h38_2", "Exercise 6(c).2", "Καὶ ὑμεῖς, τὸ χρῖσμα ὃ ἐλάβετε ἀπʼ αὐτοῦ μένει ἐν ὑμῖν, καὶ οὐ χρείαν ἔχετε ἵνα τις διδάσκῃ ὑμᾶς.", "And as for you, the anointing which ye received from him abides in you, and ye have no need that anyone teach you.", ["Ye have received the Spirit, who will guide you into all truth.", "He himself had no need that anyone bear witness concerning man.", "Ye know all things, because the word abides in you."]),
        gk_en("h38_3", "Exercise 6(c).3", "Ἀλλʼ ὡς τὸ αὐτοῦ χρῖσμα διδάσκει ὑμᾶς περὶ πάντων, καὶ ἀληθές ἐστιν καὶ οὐκ ἔστιν ψεῦδος, καὶ καθὼς ἐδίδαξεν ὑμᾶς, μένετε ἐν αὐτῷ.", "But as his anointing teaches you concerning all things, and is true and is no lie, and just as it taught you, abide in him.", ["Just as the Father taught me, these things I speak to you.", "His testimony is true, and he who abides in him knows all things.", "As ye heard from the beginning, walk in the truth."]),
        gk_en("h38_4", "Exercise 6(c).4", "Καὶ νῦν, τεκνία, μένετε ἐν αὐτῷ, ἵνα ἐὰν φανερωθῇ σχῶμεν παρρησίαν καὶ μὴ αἰσχυνθῶμεν ἀπʼ αὐτοῦ ἐν τῇ παρουσίᾳ αὐτοῦ.", "And now, little children, abide in him, that if he is manifested we may have boldness and not be put to shame before him at his coming.", ["Little children, keep his commandments that we may know him at his coming.", "Abide in his word, that when he comes ye may have eternal life.", "Now we know that when he is manifested we shall see him."]),
        gk_en("h38_5", "Exercise 6(c).5", "Ἐὰν εἰδῆτε ὅτι δίκαιός ἐστιν, γινώσκετε ὅτι πᾶς ὁ ποιῶν τὴν δικαιοσύνην ἐξ αὐτοῦ γεγέννηται.", "If ye know that he is righteous, ye know that every one who practices righteousness has been born of him.", ["If ye know the truth, ye know that every one who sins is a slave of sin.", "Every one who has been born of God does not commit sin.", "We know that he is righteous, and his judgment is true."]),
        en_gk("h38_6", "Exercise 7.1", "His witness is not true, because he bears witness of himself.", ["ἡ", "μαρτυρία", "αὐτοῦ", "οὐκ", "ἔστιν", "ἀληθής,", "ὅτι", "περὶ", "ἑαυτοῦ", "μαρτυρεῖ"], clauses=[[["ἡ", "μαρτυρία", "αὐτοῦ"], ["οὐκ", "ἔστιν"], ["ἀληθής,"]], [["ὅτι"]], [["περὶ", "ἑαυτοῦ"], ["μαρτυρεῖ"]]]),
        en_gk("h38_7", "Exercise 7.2", "He knows whence he came and whither he is going, but I do not know anything.", ["οἶδεν", "πόθεν", "ἦλθεν", "καὶ", "ποῦ", "ὑπάγει,", "ἀλλʼ", "ἐγὼ", "οὐκ", "οἶδα", "οὐδέν"], clauses=[[["οἶδεν"]], [["πόθεν"], ["ἦλθεν"]], [["καὶ"]], [["ποῦ"], ["ὑπάγει,"]], [["ἀλλʼ"]], [["ἐγὼ"], ["οὐκ", "οἶδα"], ["οὐδέν"]]]),
        en_gk("h38_8", "Exercise 7.3", "My judgment is just and true, because his testimony was true.", ["ἡ", "κρίσις", "ἡ", "ἐμὴ", "δικαία", "καὶ", "ἀληθινή", "ἐστιν,", "ὅτι", "ἡ", "μαρτυρία", "αὐτοῦ", "ἀληθὴς", "ἦν"], clauses=[[["ἡ", "κρίσις", "ἡ", "ἐμὴ"], ["δικαία", "καὶ", "ἀληθινή"], ["ἐστιν,"]], [["ὅτι"]], [["ἡ", "μαρτυρία", "αὐτοῦ"], ["ἀληθὴς"], ["ἦν"]]]),
        en_gk("h38_9", "Exercise 7.4", "He was speaking many things, but these words he spake in the temple.", ["πολλὰ", "ἐλάλει,", "ἀλλὰ", "ταῦτα", "τὰ", "ῥήματα", "ἐλάλησεν", "ἐν", "τῷ", "ἱερῷ"], clauses=[[["πολλὰ"], ["ἐλάλει,"]], [["ἀλλὰ"]], [["ταῦτα", "τὰ", "ῥήματα"], ["ἐλάλησεν"], ["ἐν", "τῷ", "ἱερῷ"]]]),
        en_gk("h38_10", "Exercise 7.5", "They sought to kill him, but no one took hold of him on that day.", ["ἐζήτουν", "αὐτὸν", "ἀποκτεῖναι,", "ἀλλʼ", "οὐδεὶς", "ἐπίασεν", "αὐτὸν", "ἐν", "ἐκείνῃ", "τῇ", "ἡμέρᾳ"], clauses=[[["ἐζήτουν"], ["αὐτὸν"], ["ἀποκτεῖναι,"]], [["ἀλλʼ"]], [["οὐδεὶς"], ["ἐπίασεν"], ["αὐτὸν"], ["ἐν", "ἐκείνῃ", "τῇ", "ἡμέρᾳ"]]]),
        en_gk("h38_11", "Exercise 7.6", "Where I go, my disciples can also go.", ["ὅπου", "ἐγὼ", "ὑπάγω,", "καὶ", "οἱ", "μαθηταί", "μου", "δύνανται", "ἐλθεῖν"], clauses=[[["ὅπου"], ["ἐγὼ"], ["ὑπάγω,"]], [["καὶ", "οἱ", "μαθηταί", "μου"], ["δύνανται"], ["ἐλθεῖν"]]]),
        en_gk("h38_12", "Exercise 7.7", "Who art thou? Where is thy father? What sayest thou of thyself?", ["σὺ", "τίς", "εἶ;", "ποῦ", "ἐστιν", "ὁ", "πατήρ", "σου;", "τί", "λέγεις", "περὶ", "σεαυτοῦ;"], clauses=[[["σὺ"], ["τίς"], ["εἶ;"]], [["ποῦ"], ["ἐστιν"], ["ὁ", "πατήρ", "σου;"]], [["τί"], ["λέγεις"], ["περὶ", "σεαυτοῦ;"]]]),
        en_gk("h38_13", "Exercise 7.8", "I am not able to do anything of myself.", ["οὐ", "δύναμαι", "ποιεῖν", "ἀπʼ", "ἐμαυτοῦ", "οὐδέν"], clauses=[[["οὐ", "δύναμαι"], ["ποιεῖν"], ["ἀπʼ", "ἐμαυτοῦ"], ["οὐδέν"]]]),
        en_gk("h38_14", "Exercise 7.9", "If ye seek the truth, ye shall know the truth, and the truth shall make you free.", ["ἐὰν", "ζητῆτε", "τὴν", "ἀλήθειαν,", "γνώσεσθε", "τὴν", "ἀλήθειαν,", "καὶ", "ἡ", "ἀλήθεια", "ἐλευθερώσει", "ὑμᾶς"], clauses=[[["ἐὰν"], ["ζητῆτε"], ["τὴν", "ἀλήθειαν,"]], [["γνώσεσθε"], ["τὴν", "ἀλήθειαν,"]], [["καὶ"]], [["ἡ", "ἀλήθεια"], ["ἐλευθερώσει"], ["ὑμᾶς"]]]),
    ],
    "39": [
        gk_en("h39_1", "John 9:16 (Prin. 44)", "Πῶς δύναται ἄνθρωπος ἁμαρτωλὸς τοιαῦτα σημεῖα ποιεῖν;", "How can a sinful man do such signs?", ["No man can do these signs unless God is with him.", "We know that this man is a sinner.", "How were thine eyes opened?"]),
        gk_en("h39_2", "John 9:25", "Ἓν οἶδα ὅτι τυφλὸς ὢν ἄρτι βλέπω.", "One thing I know, that though I was blind, now I see.", ["I know that he opened my eyes.", "Whether he is a sinner I do not know.", "He who was blind from birth now walks."]),
        gk_en("h39_3", "John 9:31", "Οἴδαμεν ὅτι ἁμαρτωλῶν ὁ θεὸς οὐκ ἀκούει.", "We know that God does not hear sinners.", ["We know that God spoke to Moses.", "God hears whoever does his will.", "We do not know where this man is from."]),
        gk_en("h39_4", "John 9:33 (Prin. 45)", "Εἰ μὴ ἦν οὗτος παρὰ θεοῦ, οὐκ ἠδύνατο ποιεῖν οὐδέν.", "If this man were not from God, he could do nothing.", ["If this man is from God, why do ye not believe him?", "Because he is from God, he does great signs.", "No one has ever opened the eyes of one born blind."]),
        gk_en("h39_5", "John 9:41 (Prin. 45)", "Εἰ τυφλοὶ ἦτε, οὐκ ἂν εἴχετε ἁμαρτίαν.", "If ye were blind, ye would not have sin.", ["Are we also blind?", "Because ye say, We see, your sin remains.", "If ye knew me, ye would know my Father also."]),
        en_gk("h39_6", "Exercise 7.1", "Who sinned, this woman or her parents?", ["τίς", "ἥμαρτεν,", "αὕτη", "ἡ", "γυνὴ", "ἢ", "οἱ", "γονεῖς", "αὐτῆς;"], clauses=[[["τίς"], ["ἥμαρτεν,"]], [["αὕτη", "ἡ", "γυνὴ", "ἢ", "οἱ", "γονεῖς", "αὐτῆς;"]]]),
        en_gk("h39_7", "Exercise 7.2", "He went and washed in the pool, and came seeing.", ["ἀπῆλθεν", "καὶ", "ἐνίψατο", "εἰς", "τὴν", "κολυμβήθραν,", "καὶ", "ἦλθεν", "βλέπων"], clauses=[[["ἀπῆλθεν"]], [["καὶ"]], [["ἐνίψατο"], ["εἰς", "τὴν", "κολυμβήθραν,"]], [["καὶ"]], [["ἦλθεν"], ["βλέπων"]]]),
        en_gk("h39_8", "Exercise 7.3", "My eyes were opened because I believed on the name of the Saviour of the world.", ["ἠνεῴχθησαν", "οἱ", "ὀφθαλμοί", "μου", "ὅτι", "ἐπίστευσα", "εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου"], clauses=[[["ἠνεῴχθησαν"], ["οἱ", "ὀφθαλμοί", "μου"]], [["ὅτι"]], [["ἐπίστευσα"], ["εἰς", "τὸ", "ὄνομα", "τοῦ", "σωτῆρος", "τοῦ", "κόσμου"]]]),
        en_gk("h39_9", "Exercise 7.4", "This man was born blind from his birth.", ["οὗτος", "ὁ", "ἄνθρωπος", "τυφλὸς", "ἐγεννήθη", "ἐκ", "γενετῆς"], clauses=[[["οὗτος", "ὁ", "ἄνθρωπος"], ["τυφλὸς"], ["ἐγεννήθη"], ["ἐκ", "γενετῆς"]]]),
        en_gk("h39_10", "Exercise 7.5", "The parents of the blind man feared the Jews.", ["οἱ", "γονεῖς", "τοῦ", "τυφλοῦ", "ἐφοβοῦντο", "τοὺς", "Ἰουδαίους"], clauses=[[["οἱ", "γονεῖς", "τοῦ", "τυφλοῦ"], ["ἐφοβοῦντο"], ["τοὺς", "Ἰουδαίους"]]]),
        en_gk("h39_11", "Exercise 7.6", "What did the man do unto you?", ["τί", "ἐποίησέν", "σοι", "ὁ", "ἄνθρωπος;"], clauses=[[["τί"], ["ἐποίησέν", "σοι"], ["ὁ", "ἄνθρωπος;"]]]),
        en_gk("h39_12", "Exercise 7.7", "We know that this man is a sinner, and that he cannot do this sign of himself.", ["οἴδαμεν", "ὅτι", "οὗτος", "ὁ", "ἄνθρωπος", "ἁμαρτωλός", "ἐστιν,", "καὶ", "ὅτι", "οὐ", "δύναται", "τοῦτο", "τὸ", "σημεῖον", "ποιεῖν", "ἀφʼ", "ἑαυτοῦ"], clauses=[[["οἴδαμεν"]], [["ὅτι"]], [["οὗτος", "ὁ", "ἄνθρωπος"], ["ἁμαρτωλός"], ["ἐστιν,"]], [["καὶ", "ὅτι"]], [["οὐ", "δύναται"], ["τοῦτο", "τὸ", "σημεῖον"], ["ποιεῖν"], ["ἀφʼ", "ἑαυτοῦ"]]]),
        en_gk("h39_13", "Exercise 7.8", "I believe his testimony, but I cannot do the works which he is doing.", ["πιστεύω", "τῇ", "μαρτυρίᾳ", "αὐτοῦ,", "ἀλλʼ", "οὐ", "δύναμαι", "ποιεῖν", "τὰ", "ἔργα", "ἃ", "αὐτὸς", "ποιεῖ"], clauses=[[["πιστεύω"], ["τῇ", "μαρτυρίᾳ", "αὐτοῦ,"]], [["ἀλλʼ"]], [["οὐ", "δύναμαι"], ["ποιεῖν"], ["τὰ", "ἔργα"]], [["ἃ"], ["αὐτὸς"], ["ποιεῖ"]]]),
        en_gk("h39_14", "Exercise 7.9", "Who is this man who does such signs, that we may believe on his name?", ["τίς", "ἐστιν", "οὗτος", "ὁ", "ἄνθρωπος", "ὁ", "ποιῶν", "τοιαῦτα", "σημεῖα,", "ἵνα", "πιστεύσωμεν", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ;"], clauses=[[["τίς"], ["ἐστιν"], ["οὗτος", "ὁ", "ἄνθρωπος", "ὁ", "ποιῶν", "τοιαῦτα", "σημεῖα,"]], [["ἵνα"]], [["πιστεύσωμεν"], ["εἰς", "τὸ", "ὄνομα", "αὐτοῦ;"]]]),
        en_gk("h39_15", "Exercise 7.10", "I came that you might believe the truth.", ["ἦλθον", "ἵνα", "πιστεύσητε", "τῇ", "ἀληθείᾳ"], clauses=[[["ἦλθον"]], [["ἵνα"]], [["πιστεύσητε"], ["τῇ", "ἀληθείᾳ"]]]),
    ],
    "40": [
        gk_en("h40_1", "Review 5.2 (1 John 2:3)", "Καὶ ἐν τούτῳ γινώσκομεν ὅτι ἐγνώκαμεν αὐτόν, ἐὰν τὰς ἐντολὰς αὐτοῦ τηρῶμεν.", "And by this we know that we have come to know him, if we keep his commandments.", ["By this we know that we are in him, if we walk in the light.", "Whoever keeps his word has eternal life.", "If we say we know him and do not keep his word, we lie."]),
        gk_en("h40_2", "Review 5.2 (1 John 2:17)", "Ὁ δὲ ποιῶν τὸ θέλημα τοῦ θεοῦ μένει εἰς τὸν αἰῶνα.", "But he who does the will of God abides forever.", ["The world is passing away and its desire.", "He who does the truth comes to the light.", "Every one who believes on the Son has eternal life."]),
        gk_en("h40_3", "Review 5.2 (1 John 2:23)", "Πᾶς ὁ ἀρνούμενος τὸν υἱὸν οὐδὲ τὸν πατέρα ἔχει.", "Every one who denies the Son does not have the Father either.", ["He who confesses the Son has the Father also.", "Every one who hates his brother is in darkness.", "No one comes to the Father except through the Son."]),
        gk_en("h40_4", "Review 5.2 (1 John 2:29)", "Πᾶς ὁ ποιῶν τὴν δικαιοσύνην ἐξ αὐτοῦ γεγέννηται.", "Every one who practices righteousness has been born of him.", ["Every one who has been born of God does not sin.", "We know that he is righteous and true.", "If ye abide in him, ye shall have boldness."]),
        gk_en("h40_5", "Review 5.2 (John 8:31)", "Ἐὰν ὑμεῖς μείνητε ἐν τῷ λόγῳ τῷ ἐμῷ, ἀληθῶς μαθηταί μού ἐστε.", "If ye abide in my word, truly ye are my disciples.", ["If ye seek the truth, the truth shall set you free.", "If ye keep my commandments, ye abide in my love.", "If God were your Father, ye would love me."]),
        en_gk("h40_6", "Review 5.4 (L32)", "He was lying down at the well.", ["κατέκειτο", "ἐπὶ", "τῇ", "πηγῇ"], clauses=[[["κατέκειτο"], ["ἐπὶ", "τῇ", "πηγῇ"]]]),
        en_gk("h40_7", "Review 5.4 (L33)", "He is not able to do anything of himself.", ["οὐ", "δύναται", "ποιεῖν", "ἀφʼ", "ἑαυτοῦ", "οὐδέν"], clauses=[[["οὐ", "δύναται"], ["ποιεῖν"], ["ἀφʼ", "ἑαυτοῦ"], ["οὐδέν"]]]),
        en_gk("h40_8", "Review 5.4 (L34)", "The father will give bread to his sons.", ["ὁ", "πατὴρ", "δώσει", "ἄρτον", "τοῖς", "υἱοῖς", "αὐτοῦ"], clauses=[[["ὁ", "πατὴρ"], ["δώσει"], ["ἄρτον"], ["τοῖς", "υἱοῖς", "αὐτοῦ"]]]),
        en_gk("h40_9", "Review 5.4 (L35)", "I will give to him eternal life.", ["δώσω", "αὐτῷ", "ζωὴν", "αἰώνιον"], clauses=[[["δώσω"], ["αὐτῷ"], ["ζωὴν", "αἰώνιον"]]]),
        en_gk("h40_10", "Review 5.4 (L36)", "No one laid his hand upon my brother.", ["οὐδεὶς", "ἐπέβαλεν", "ἐπὶ", "τὸν", "ἀδελφόν", "μου", "τὴν", "χεῖρα"], clauses=[[["οὐδεὶς"], ["ἐπέβαλεν"], ["ἐπὶ", "τὸν", "ἀδελφόν", "μου"], ["τὴν", "χεῖρα"]]]),
        en_gk("h40_11", "Review 5.4 (L38)", "If ye seek the truth, ye shall know the truth, and the truth shall make you free.", ["ἐὰν", "ζητῆτε", "τὴν", "ἀλήθειαν,", "γνώσεσθε", "τὴν", "ἀλήθειαν,", "καὶ", "ἡ", "ἀλήθεια", "ἐλευθερώσει", "ὑμᾶς"], clauses=[[["ἐὰν"], ["ζητῆτε"], ["τὴν", "ἀλήθειαν,"]], [["γνώσεσθε"], ["τὴν", "ἀλήθειαν,"]], [["καὶ"]], [["ἡ", "ἀλήθεια"], ["ἐλευθερώσει"], ["ὑμᾶς"]]]),
        en_gk("h40_12", "Review 5.4 (L39)", "I came that you might believe the truth.", ["ἦλθον", "ἵνα", "πιστεύσητε", "τῇ", "ἀληθείᾳ"], clauses=[[["ἦλθον"]], [["ἵνα"]], [["πιστεύσητε"], ["τῇ", "ἀληθείᾳ"]]]),
    ],
}


def main():
    with open(UNIT_JSON, encoding="utf-8") as f:
        data = json.load(f)

    total_words = total_rules = total_practice = total_clauses = 0

    for i in range(31, 41):
        lid = str(i)
        L = data["lessons"][lid]

        # Harper prints NO tables/paradigms in Lessons XXXI–XL
        L["chartExtra"] = []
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

        w_cnt = len(L["words"])
        r_cnt = len(L["rules"])
        p_cnt = len(L["practice"])
        cl_cnt = sum(1 for x in items if x.get("clauses"))
        total_words += w_cnt
        total_rules += r_cnt
        total_practice += p_cnt
        total_clauses += cl_cnt
        print(f"Lesson {i:2d}: 0 charts, {w_cnt:2d} words, {r_cnt} rules, {p_cnt:2d} exercises ({cl_cnt} flexible)")

    with open(UNIT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(DATA_JS, "w", encoding="utf-8") as f:
        f.write("window.GALLICANTUS_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(f"\nTOTAL (Lessons 31–40): 0 charts (matches Harper), {total_words} words, {total_rules} rules, {total_practice} exercises, {total_clauses} flexible.")


if __name__ == "__main__":
    main()
