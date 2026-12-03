#!/usr/bin/env python3
"""
Harper & Weidner (1889) Audit & Alignment for Workbook Lessons 41–50 (John 10–21 + Final Review).
Strictly follows ~/.gemini/config/skills/harper-audit/SKILL.md:
  1. chartExtra: ONLY Harper's printed Principal Parts tables (in L41, L43, L44, L45, L46, L47, L48)
     with full English meanings; [] for L42, L49, L50 where Harper prints no table.
  2. words: Clean, accurate key vocabulary from each lesson's John passage.
  3. rules: 3–4 crisp rules from Harper's Observations & Principles of Syntax (46–63).
  4. practice (+ choices/writes): Verbatim Harper Greek->English (1 John 3–5) & English->Greek exercises.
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


CHARTS = {
    "41": [
        {
            "value": "pp_41",
            "label": "Principal Parts (Harper Ex. 5)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["ἀγγέλλω (announce)", "ἀγγελῶ, ἤγγειλα", "ἤγγελκα, ἤγγελμαι, ἠγγέλθην"],
                ["ἄγω (lead, bring)", "ἄξω, 2 aor. ἤγαγον", "ἦχα, ἦγμαι, ἤχθην"],
                ["αἴρω (lift, take away)", "ἀρῶ, ἦρα", "ἦρκα, ἦρμαι, ἤρθην"],
                ["ἀκούω (hear)", "ἀκούσομαι / ἀκούσω, ἤκουσα", "2 pf. ἀκήκοα, ἠκούσθην"],
                ["ἀλείφω (anoint)", "ἀλείψω, ἤλειψα", "ἀλήλιφα, ἀλήλιμμαι, ἠλείφθην"],
                ["ἀλλάσσω (change)", "ἀλλάξω, ἤλλαξα", "ἤλλαχα, ἤλλαγμαι, 2 aor. p. ἠλλάγην"],
                ["ἀνοίγω (open)", "ἀνοίξω, ἀνέῳξα", "ἀνέῳχα / ἀνέῳγα, ἀνέῳγμαι, ἀνεῴχθην"],
                ["ἅπτω (touch, kindle)", "ἅψω, ἧψα", "ἧμμαι, ἥφθην"],
                ["ἄρχω (rule; mid. begin)", "ἄρξω, ἦρξα", "ἦρχα, ἦργμαι, ἤρχθην"],
                ["αὐξάνω (increase)", "αὐξήσω, ηὔξησα", "ηὔξηκα, ηὔξημαι, ηὐξήθην"],
            ],
        }
    ],
    "42": [],
    "43": [
        {
            "value": "pp_43",
            "label": "Principal Parts (Harper Ex. 5)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["βαίνω (go, step)", "βήσομαι, 2 aor. ἔβην", "βέβηκα, βέβαμαι, ἐβάθην"],
                ["βάλλω (throw, cast)", "βαλῶ, 2 aor. ἔβαλον", "βέβληκα, βέβλημαι, ἐβλήθην"],
                ["βούλομαι (wish, will)", "βουλήσομαι", "βεβούλημαι, ἐβουλήθην"],
                ["γαμέω (marry)", "γαμῶ, ἔγημα", "γεγάμηκα, γεγάμημαι, ἐγαμήθην"],
                ["γίνομαι (become)", "γενήσομαι, 2 aor. ἐγενόμην", "γέγονα, γεγένημαι, ἐγενήθην"],
                ["γινώσκω (know)", "γνώσομαι, 2 aor. ἔγνων", "ἔγνωκα, ἔγνωσμαι, ἐγνώσθην"],
                ["γράφω (write)", "γράψω, ἔγραψα", "γέγραφα, γέγραμμαι, 2 aor. p. ἐγράφην"],
                ["δέχομαι (receive)", "δέξομαι, ἐδεξάμην", "δέδεγμαι, ἐδέχθην"],
                ["διδάσκω (teach)", "διδάξω, ἐδίδαξα", "δεδίδαχα, δεδίδαγμαι, ἐδιδάχθην"],
                ["δύναμαι (be able)", "δυνήσομαι", "δεδύνημαι, ἠδυνήθην / ἠδυνάσθην"],
            ],
        }
    ],
    "44": [
        {
            "value": "pp_44",
            "label": "Principal Parts (Harper Ex. 5)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["ἐγείρω (raise up)", "ἐγερῶ, ἤγειρα", "ἐγήγερμαι, ἠγέρθην"],
                ["ἐλαύνω (drive, row)", "ἐλῶ, ἤλασα", "ἐλήλακα, ἐλήλαμαι, ἠλάθην"],
                ["ἐλέγχω (convict, reprove)", "ἐλέγξω, ἤλεγξα", "ἐλήλεγμαι, ἠλέγχθην"],
                ["ἔρχομαι (come, go)", "ἐλεύσομαι, 2 aor. ἦλθον", "2 pf. ἐλήλυθα"],
                ["εὑρίσκω (find)", "εὑρήσω, 2 aor. εὗρον", "εὕρηκα, εὕρημαι, εὑρέθην"],
                ["ἔχω (have, hold)", "ἕξω / σχήσω, 2 aor. ἔσχον", "ἔσχηκα, ἔσχημαι"],
                ["ζάω (live)", "ζήσω / ζήσομαι, ἔζησα", "ἔζηκα"],
                ["ζώννυμι (gird)", "ζώσω, ἔζωσα", "ἔζωσμαι"],
                ["ἡγέομαι (lead, consider)", "ἡγήσομαι, ἡγησάμην", "ἥγημαι"],
                ["θάπτω (bury)", "θάψω, ἔθαψα", "τέθαμμαι, 2 aor. p. ἐτάφην"],
            ],
        }
    ],
    "45": [
        {
            "value": "pp_45",
            "label": "Principal Parts (Harper Ex. 5)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["θνῄσκω (die)", "θανοῦμαι, 2 aor. ἔθανον", "τέθνηκα"],
                ["θύω (sacrifice, kill)", "θύσω, ἔθυσα", "τέθυκα, τέθυμαι, ἐτύθην"],
                ["καθαίρω (cleanse, prune)", "καθαρῶ, ἐκάθαρα", "κεκάθαρμαι, ἐκαθάρθην"],
                ["καθίζω (sit, seat)", "καθίσω, ἐκάθισα", "κεκάθικα"],
                ["καίω (burn)", "καύσω, ἔκαυσα", "κέκαυκα, κέκαυμαι, ἐκαύθην"],
                ["καλέω (call)", "καλέσω, ἐκάλεσα", "κέκληκα, κέκλημαι, ἐκλήθην"],
                ["καλύπτω (cover, hide)", "καλύψω, ἐκάλυψα", "κεκάλυμμαι, ἐκαλύφθην"],
                ["κλείω (shut)", "κλείσω, ἔκλεισα", "κέκλεισμαι, ἐκλείσθην"],
                ["κρίνω (judge)", "κρινῶ, ἔκρινα", "κέκρικα, κέκριμαι, ἐκρίθην"],
                ["λαμβάνω (take, receive)", "λήμψομαι, 2 aor. ἔλαβον", "εἴληφα, εἴλημμαι, ἐλήμφθην"],
            ],
        }
    ],
    "46": [
        {
            "value": "pp_46",
            "label": "Principal Parts (Harper Ex. 4)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["λέγω (say, speak)", "λέξω, ἔλεξα", "(εἴρηκα), λέλεγμαι, ἐλέχθην"],
                ["λείπω (leave)", "λείψω, 2 aor. ἔλιπον", "2 pf. λέλοιπα, λέλειμμαι, ἐλείφθην"],
                ["μανθάνω (learn)", "μαθήσομαι, 2 aor. ἔμαθον", "μεμάθηκα"],
                ["μένω (abide, remain)", "μενῶ, ἔμεινα", "μεμένηκα"],
                ["μιμνήσκω (remind; mid. remember)", "μνήσω, ἔμνησα", "μέμνημαι, ἐμνήσθην"],
                ["ἀπόλλυμι (destroy; mid. perish)", "ἀπολέσω / ἀπολῶ, ἀπώλεσα / 2 aor. ἀπωλόμην", "ἀπόλωλα"],
                ["ὁράω (see)", "ὄψομαι, 2 aor. εἶδον", "ἑώρακα, ἑώραμαι, ὤφθην"],
                ["πέμπω (send)", "πέμψω, ἔπεμψα", "πέπομφα, πέπεμμαι, ἐπέμφθην"],
                ["πίμπλημι (fill)", "πλήσω, ἔπλησα", "πέπληκα, πέπλησμαι, ἐπλήσθην"],
                ["πίνω (drink)", "πίομαι, 2 aor. ἔπιον", "πέπωκα, πέπομαι, ἐπόθην"],
            ],
        }
    ],
    "47": [
        {
            "value": "pp_47",
            "label": "Principal Parts (Harper Ex. 4)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["πιπράσκω (sell)", "—", "πέπρακα, πέπραμαι, ἐπράθην"],
                ["πίπτω (fall)", "πεσοῦμαι, 2 aor. ἔπεσον", "πέπτωκα"],
                ["πράσσω (do, practice)", "πράξω, ἔπραξα", "πέπραχα, πέπραγμαι, ἐπράχθην"],
                ["πυνθάνομαι (inquire)", "πεύσομαι, 2 aor. ἐπυθόμην", "πέπυσμαι"],
                ["στέλλω (send)", "στελῶ, ἔστειλα", "ἔσταλκα, ἔσταλμαι, 2 aor. p. ἐστάλην"],
                ["στρέφω (turn)", "στρέψω, ἔστρεψα", "ἔστροφα, ἔστραμμαι, 2 aor. p. ἐστράφην"],
                ["σῴζω (save)", "σώσω, ἔσωσα", "σέσωκα, σέσωσμαι, ἐσώθην"],
                ["ταράσσω (trouble, stir)", "ταράξω, ἐτάραξα", "τετάραγμαι, ἐταράχθην"],
                ["τελέω (finish, fulfill)", "τελέσω, ἐτέλεσα", "τετέλεκα, τετέλεσμαι, ἐτελέσθην"],
                ["φέρω (bear, bring)", "οἴσω, ἤνεγκα", "ἐνήνοχα, ἐνήνεγμαι, ἠνέχθην"],
            ],
        }
    ],
    "48": [
        {
            "value": "pp_48",
            "label": "Principal Parts (Harper Ex. 4)",
            "columns": ["Present (Meaning)", "Future / Aorist", "Perfect / Aor. Pass."],
            "rows": [
                ["φεύγω (flee)", "φεύξομαι, 2 aor. ἔφυγον", "πέφευγα"],
                ["χαίρω (rejoice)", "χαρήσομαι", "κεχάρηκα, κεχάρημαι, 2 aor. p. ἐχάρην"],
                ["κατάγνυμι (break)", "κατεάξω, κατέαξα", "2 pf. κατέαγα, 2 aor. p. κατεάγην"],
                ["κρύπτω (hide)", "κρύψω, ἔκρυψα", "κέκρυμμαι, 2 aor. p. ἐκρύβην"],
            ],
        }
    ],
    "49": [],
    "50": [],
}

VOCAB = {
    "41": [
        ["αὐλή, -ῆς, ἡ", "courtyard, fold"],
        ["βαστάζω", "I take up, bear"],
        ["θύρα, -ας, ἡ", "door"],
        ["θύω", "I kill, sacrifice"],
        ["κλέπτης, -ου, ὁ", "thief"],
        ["κλέπτω", "I steal"],
        ["λῃστής, -οῦ, ὁ", "robber"],
        ["λύκος, -ου, ὁ", "wolf"],
        ["μισθωτός, -οῦ, ὁ", "hired servant, hireling"],
        ["παροιμία, -ας, ἡ", "figure of speech, proverb"],
        ["ποιμήν, -ένος, ὁ", "shepherd"],
        ["φεύγω", "I flee"],
        ["ψυχή, -ῆς, ἡ", "life, soul"],
    ],
    "42": [
        ["ἀδελφή, -ῆς, ἡ", "sister"],
        ["ἀλείφω", "I anoint"],
        ["βουλεύομαι", "I take counsel, plan"],
        ["δέω", "I bind"],
        ["ἐκμάσσω", "I wipe"],
        ["θρίξ, τριχός, ἡ", "hair"],
        ["κλαίω", "I weep"],
        ["κοιμάομαι, -ῶμαι", "I sleep, fall asleep"],
        ["κώμη, -ης, ἡ", "village"],
        ["μύρον, -ου, τό", "ointment, perfume"],
        ["παραμυθέομαι, -οῦμαι", "I console, comfort"],
        ["πούς, ποδός, ὁ", "foot"],
        ["προσκόπτω", "I stumble"],
    ],
    "43": [
        ["ἀθετέω, -ῶ", "I reject"],
        ["ἀποκαλύπτω", "I reveal"],
        ["βαΐον, -ου, τό", "palm branch"],
        ["διακονέω, -ῶ", "I serve"],
        ["Ἕλλην, -ηνος, ὁ", "a Greek"],
        ["θυγάτηρ, -τρός, ἡ", "daughter"],
        ["καρδία, -ας, ἡ", "heart"],
        ["νοέω, -ῶ", "I perceive, understand"],
        ["πιπράσκω", "I sell"],
        ["πτωχός, -ή, -όν", "poor"],
        ["τυφλόω, -ῶ", "I blind"],
        ["φοῖνιξ, -ικος, ὁ", "palm-tree"],
    ],
    "44": [
        ["ἀλέκτωρ, -ορος, ὁ", "rooster, cock"],
        ["ἀπορέομαι, -οῦμαι", "I am at a loss, perplexed"],
        ["δεῖπνον, -ου, τό", "supper, dinner"],
        ["διαζώννυμι", "I gird"],
        ["ἐντολή, -ῆς, ἡ", "commandment"],
        ["ἱμάτιον, -ου, τό", "garment"],
        ["καθαρός, -ά, -όν", "clean, pure"],
        ["λούω", "I bathe, wash"],
        ["στῆθος, -ους, τό", "breast, chest"],
    ],
    "45": [
        ["ἄμπελος, -ου, ἡ", "vine"],
        ["δειλιάω, -ῶ", "I am cowardly, afraid"],
        ["εἰρήνη, -ης, ἡ", "peace"],
        ["ἑτοιμάζω", "I prepare"],
        ["κλῆμα, -τος, τό", "branch"],
        ["μονή, -ῆς, ἡ", "dwelling-place, mansion"],
        ["ξηραίνω", "I dry up, wither"],
        ["ὀρφανός, -ή, -όν", "orphan"],
        ["παράκλητος, -ου, ὁ", "Comforter, Advocate"],
        ["ὑπομιμνήσκω", "I remind"],
    ],
    "46": [
        ["θαρσέω, -ῶ", "I take courage"],
        ["λύπη, -ης, ἡ", "sorrow, grief"],
        ["λυπέω, -ῶ", "I grieve"],
        ["νικάω, -ῶ", "I conquer, overcome"],
        ["ὁδηγέω, -ῶ", "I guide, lead"],
        ["σκανδαλίζω", "I cause to stumble"],
        ["σκορπίζω", "I scatter"],
        ["τίκτω", "I give birth to"],
        ["φυλάσσω", "I guard, keep"],
    ],
    "47": [
        ["ἀγωνίζομαι", "I fight, struggle"],
        ["ἀποκόπτω", "I cut off"],
        ["γνωστός, -ή, -όν", "known"],
        ["δεξιός, -ά, -όν", "right (hand/side)"],
        ["κῆπος, -ου, ὁ", "garden"],
        ["μάχαιρα, -ας, ἡ", "sword"],
        ["μιαίνω", "I defile"],
        ["παίω", "I strike"],
        ["ποτήριον, -ου, τό", "cup"],
        ["σπεῖρα, -ης, ἡ", "cohort, band of soldiers"],
        ["ὠτάριον, -ου, τό", "ear"],
    ],
    "48": [
        ["αἰτία, -ας, ἡ", "charge, fault, cause"],
        ["ἄκανθα, -ης, ἡ", "thorn"],
        ["ἀπολύω", "I release"],
        ["διαμερίζω", "I divide"],
        ["ἐκκεντέω, -ῶ", "I pierce"],
        ["κατάγνυμι", "I break"],
        ["κεφαλή, -ῆς, ἡ", "head"],
        ["λαγχάνω", "I cast lots"],
        ["μαστιγόω, -ῶ", "I scourge"],
        ["νύσσω", "I pierce"],
        ["πλέκω", "I weave, plait"],
        ["πορφυροῦς, -ᾶ, -οῦν", "purple"],
        ["σταυρός, -οῦ, ὁ", "cross"],
        ["σταυρόω, -ῶ", "I crucify"],
        ["στρατιώτης, -ου, ὁ", "soldier"],
        ["συντρίβω", "I shatter, break"],
        ["σχίζω", "I tear, split"],
    ],
    "49": [
        ["ἀριστάω, -ῶ", "I breakfast, dine"],
        ["βιβλίον, -ου, τό", "book, scroll"],
        ["δίκτυον, -ου, τό", "fishing net"],
        ["ἐμφυσάω, -ῶ", "I breathe on"],
        ["ἐξετάζω", "I question, examine"],
        ["ἰχθύς, -ύος, ὁ", "fish"],
        ["κρατέω, -ῶ", "I hold fast, retain"],
        ["προτρέχω", "I run ahead"],
        ["σύρω", "I drag, haul"],
        ["τολμάω, -ῶ", "I dare"],
    ],
    "50": [
        ["ἀγάπη, -ης, ἡ", "love"],
        ["ἀλήθεια, -ας, ἡ", "truth"],
        ["βασιλεία, -ας, ἡ", "kingdom"],
        ["δόξα, -ης, ἡ", "glory"],
        ["ἐντολή, -ῆς, ἡ", "commandment"],
        ["ζωή, -ῆς, ἡ", "life"],
        ["κόσμος, -ου, ὁ", "world"],
        ["λόγος, -ου, ὁ", "word"],
        ["μαρτυρία, -ας, ἡ", "witness, testimony"],
        ["πιστεύω", "I believe"],
        ["πνεῦμα, -τος, τό", "spirit"],
        ["φῶς, φωτός, τό", "light"],
    ],
}

RULES = {
    "41": [
        {
            "title": "Demonstratives οὗτος vs. ἐκεῖνος (Principle 46)",
            "rule": "οὗτος refers to what is near or present, while ἐκεῖνος points to what is more remote — or refers emphatically to the nearer subject.",
        },
        {
            "title": "Genitive After Verbs of Sensation & Mind (Principle 47)",
            "rule": "Verbs of hearing, tasting, and perception often govern the genitive: τῆς φωνῆς μου ἀκούουσιν; οὐ μὴ γεύσηται θανάτου.",
        },
        {
            "title": "Compound Subjects of Different Persons (Principle 48)",
            "rule": "When a verb has subjects of different persons, 1st person takes priority over 2nd and 3rd, and 2nd over 3rd: ἐγὼ καὶ ὁ πατὴρ ἕν ἐσμεν (10:30).",
        },
        {
            "title": "Constructions of πιστεύω and ἀκούω",
            "rule": "πιστεύω appears absolutely, with dative ('believe someone'), or with εἰς + acc. ('believe on'). ἀκούω takes genitive of the sound/speaker directly heard, or accusative of a reported message.",
        },
    ],
    "42": [
        {
            "title": "Three Independent Uses of the Subjunctive (Principle 49)",
            "rule": "In simple sentences, the subjunctive expresses: (1) exhortation in 1st pl. (ἄγωμεν, let us go); (2) prohibition with μή + aorist (μὴ θαυμάσῃς); (3) deliberation in 1st person questions (τί ποιῶμεν;).",
        },
        {
            "title": "Negative Commands: Present Imperative vs. Aorist Subjunctive (Principle 50)",
            "rule": "Prohibitions use μή with either the present imperative (μὴ ποιεῖτε, μὴ φοβεῖσθε) or the aorist subjunctive (μὴ θαυμάσῃς).",
        },
        {
            "title": "Present vs. Aorist Imperative Aspect (Principle 51)",
            "rule": "The present imperative commands ongoing or repeated action (ἀκολούθει, περιπάτει), while the aorist imperative commands a single decisive act (ἄρατε τὸν λίθον, λύσατε αὐτόν).",
        },
        {
            "title": "Direct, Indirect & Subjective Middle Voice",
            "rule": "The middle voice shows the subject acting upon himself (direct), for himself (indirect), or with personal involvement in the result (subjective, e.g., ἐβουλεύσαντο).",
        },
    ],
    "43": [
        {
            "title": "Final (Purpose) Clauses: ἵνα, ὅπως, ἵνα μή (Principle 52)",
            "rule": "Purpose clauses introduced by ἵνα, ὅπως (only at 11:57 in John), or negative ἵνα μή regularly take the subjunctive (ἵνα μὴ σκοτία ὑμᾶς καταλάβῃ).",
        },
        {
            "title": "Aspect in the Infinitive",
            "rule": "Like the imperative and subjunctive, infinitive tenses mark aspect rather than time: present = continuous, aorist = single event, perfect = completed state.",
        },
        {
            "title": "διά with Genitive vs. Accusative",
            "rule": "διά + genitive means 'through' (instrument/agency), whereas διά + accusative means 'on account of, because of' (12:9, 11, 18, 27, 30).",
        },
        {
            "title": "Concessive Genitive Absolute",
            "rule": "A genitive absolute can express concession ('although'): τοσαῦτα δὲ αὐτοῦ σημεῖα πεποιηκότος ἔμπροσθεν αὐτῶν οὐκ ἐπίστευον (12:37).",
        },
    ],
    "44": [
        {
            "title": "Contrary-to-Fact Apodosis with ἄν (Principle 53)",
            "rule": "After εἰ + past indicative, the apodosis takes ἄν with the imperfect for present-time results (εἰ τυφλοὶ ἦτε, οὐκ ἂν εἴχετε ἁμαρτίαν) or the aorist for past-time results (εἰ ἦς ὧδε, οὐκ ἂν ἀπέθανεν).",
        },
        {
            "title": "Relative Clauses with ἄν + Subjunctive (Principle 54)",
            "rule": "After ὅς, ὅστις, or ὅσος, ἄν takes the aorist subjunctive for indefinite future events (ὅσα ἂν αἰτήσῃ) or the present subjunctive for continuous/general action (ὅ τι ἂν λέγῃ).",
        },
        {
            "title": "Co-ordinate vs. Five Subordinate Clause Types",
            "rule": "Subordinate clauses fall into five main families: final (purpose), conditional (εἰ / ἐάν), relative/temporal, causal (ὅτι, διότι, ἐπεί), and indirect discourse.",
        },
        {
            "title": "ἕως οὗ & πρὸ τοῦ + Infinitive",
            "rule": "ἕως οὗ ('until', 13:38) combines ἕως with the neuter genitive relative, and πρὸ τοῦ γενέσθαι ('before it happens', 13:19) uses an articular infinitive after πρό.",
        },
    ],
    "45": [
        {
            "title": "Attraction of the Relative Pronoun (Principle 55)",
            "rule": "A relative pronoun that would normally be accusative is often attracted into the genitive case of its antecedent: μνημονεύετε τοῦ λόγου οὗ ἐγὼ εἶπον ὑμῖν (15:20, οὗ for ὅν).",
        },
        {
            "title": "Periphrastic Future with μέλλω + Infinitive",
            "rule": "μέλλω paired with a present infinitive forms a periphrastic future highlighting certainty or imminence ('is about to happen').",
        },
        {
            "title": "Direct Quotation With or Without ὅτι",
            "rule": "New Testament Greek prefers direct quotation, either immediately after the verb of speaking or introduced by recitative ὅτι (functioning like quotation marks).",
        },
    ],
    "46": [
        {
            "title": "Dative Relative Attraction (Principle 56)",
            "rule": "Just as with genitive antecedents, a relative pronoun can be attracted into the dative case of its antecedent: ἐν τῷ ὀνόματί σου ᾧ δέδωκάς μοι (17:11, ᾧ for ὅ).",
        },
        {
            "title": "Omitted Demonstrative Antecedent (Principle 57)",
            "rule": "When the antecedent of a relative pronoun would be a demonstrative, Greek often omits it: περὶ ὧν δέδωκάς μοι ('concerning those whom thou hast given me', 17:9).",
        },
        {
            "title": "The Articular Infinitive as a Neuter Noun",
            "rule": "Any infinitive can take the neuter article (τό, τοῦ, τῷ) and act like a noun — even as the object of prepositions (πρὸ τοῦ τὸν κόσμον εἶναι, 17:5; διὰ τὸ αὐτὸν γινώσκειν, 2:24).",
        },
    ],
    "47": [
        {
            "title": "Objective Genitive (Principle 58)",
            "rule": "A genitive after a noun can name the object of the action or feeling: ὁ ζῆλος τοῦ οἴκου σου (zeal for your house); διὰ τὸν φόβον τῶν Ἰουδαίων (for fear of the Jews).",
        },
        {
            "title": "Genitive of Relation (Principle 59)",
            "rule": "The genitive expresses broader relations determined by context: ἀνάστασιν ζωῆς (resurrection to life); διδακτοὶ θεοῦ (taught by God); ἡ θύρα τῶν προβάτων (door for the sheep).",
        },
        {
            "title": "Six Uses of the Accusative",
            "rule": "Beyond direct object, the accusative marks cognate objects, specification (τὸν ἀριθμόν, in number), extent of time/space, double objects (teach/ask/clothe), and object + predicate accusative.",
        },
    ],
    "48": [
        {
            "title": "Dative of Indirect Object & Interest (Principles 60–61)",
            "rule": "The dative marks both the indirect object ('to whom': ἔδωκα αὐτοῖς τὸν λόγον σου) and the person affected or interested ('for whom': τί ἐμοὶ καὶ σοί;).",
        },
        {
            "title": "Dative of Association & Instrument/Manner (Principles 62–63)",
            "rule": "Words of following or likeness take the dative (ἠκολούθει τῷ Ἰησοῦ; ὅμοιος αὐτῷ), and the dative alone expresses manner or instrument (χαρᾷ χαίρει; τῷ πλοιαρίῳ ἦλθον, by boat).",
        },
        {
            "title": "Genitive of Plenty & Articular Nominative for Vocative",
            "rule": "Words of fullness take the genitive (πλήρης χάριτος; γεμίσατε ὕδατος). Direct address sometimes uses the nominative with the article (χαῖρε ὁ βασιλεὺς τῶν Ἰουδαίων; ὁ κύριός μου καὶ ὁ θεός μου).",
        },
        {
            "title": "πρῶτος Used of Two & Omitted Kindred",
            "rule": "Superlative πρῶτος ('first') is used even when comparing only two (1:15; 19:32), and words like 'son' or 'wife' are often omitted before a genitive (Μαρία ἡ τοῦ Κλωπᾶ, 19:25).",
        },
    ],
    "49": [
        {
            "title": "Special Uses of εἷς (One / First)",
            "rule": "The cardinal εἷς is used both correlatively ('one … the other', 20:12) and as an ordinal for the first day of the week (τῇ μιᾷ τῶν σαββάτων, 20:1, 19).",
        },
        {
            "title": "Present Tense for Certain Futurity",
            "rule": "The present indicative can express a future event viewed as certain or already underway: ἀναβαίνω πρὸς τὸν πατέρα μου (20:17); οὐκ ἀποθνῄσκει (21:23).",
        },
        {
            "title": "Indefinite 3rd-Person Plural Subject",
            "rule": "A 3rd-person plural verb without an expressed subject often means 'they / people in general' (ἦραν τὸν κύριον, 20:2).",
        },
        {
            "title": "Genitive Absolute & Distributive καθʼ ἕν",
            "rule": "John 20–21 closes with five temporal/circumstantial genitive absolutes (20:1, 19, 26; 21:4, 11) and the distributive phrase καθʼ ἕν ('one by one', 21:25).",
        },
    ],
    "50": [
        {
            "title": "Complete Mastery of John's 1,120-Word Vocabulary",
            "rule": "The Gospel and Epistles of John contain 1,120 distinct Greek words (117 unique to John) and cover the core high-frequency vocabulary of the entire New Testament.",
        },
        {
            "title": "Complete Verb & Noun Systems",
            "rule": "You have now worked through all 3 declensions, all 10 verb classes, contract verbs, verbs in -μι, and the principal parts of the major irregular verbs.",
        },
        {
            "title": "All 63 Principles of New Testament Greek Syntax",
            "rule": "From basic agreement and article position (Principles 1–13) through conditionals, participles, infinitives, attraction, and case uses (Principles 14–63), you have the full toolkit to read the Greek New Testament directly.",
        },
    ],
}

PRACTICE = {
    "41": [
        gk_en("h41_1", "Exercise 6.1–2", "Ἴδετε ποταπὴν ἀγάπην δέδωκεν ἡμῖν ὁ πατὴρ ἵνα τέκνα θεοῦ κληθῶμεν, καὶ ἐσμέν. διὰ τοῦτο ὁ κόσμος οὐ γινώσκει ἡμᾶς ὅτι οὐκ ἔγνω αὐτόν.", "See what kind of love the Father has given us, that we should be called children of God; and so we are. Therefore the world does not know us, because it did not know him.", ["See how great a love God had for the world, that he gave his Son.", "Because we are children of God, the world loves us.", "We know God because we have kept his commandments."]),
        gk_en("h41_2", "Exercise 6.3–4", "Ἀγαπητοί, νῦν τέκνα θεοῦ ἐσμέν, καὶ οὔπω ἐφανερώθη τί ἐσόμεθα. οἴδαμεν ὅτι ἐὰν φανερωθῇ ὅμοιοι αὐτῷ ἐσόμεθα, ὅτι ὀψόμεθα αὐτὸν καθώς ἐστιν.", "Beloved, now we are children of God, and it has not yet been manifested what we shall be. We know that when he is manifested we shall be like him, because we shall see him just as he is.", ["Beloved, we shall become children of God when we see him in heaven.", "We know that he has already manifested to us all things that shall be.", "Now we see him as he is, because we are his sheep."]),
        gk_en("h41_3", "Exercise 6.6–7", "Πᾶς ὁ ποιῶν τὴν ἁμαρτίαν καὶ τὴν ἀνομίαν ποιεῖ, καὶ ἡ ἁμαρτία ἐστὶν ἡ ἀνομία. καὶ οἴδατε ὅτι ἐκεῖνος ἐφανερώθη ἵνα τὰς ἁμαρτίας ἄρῃ, καὶ ἁμαρτία ἐν αὐτῷ οὐκ ἔστιν.", "Every one who practices sin also practices lawlessness, and sin is lawlessness. And ye know that he was manifested to take away sins, and in him there is no sin.", ["Every one who sins does not know the law of Moses.", "We know that he came to judge lawlessness in the world.", "He who abides in him cannot be deceived by sin."]),
        gk_en("h41_4", "Exercise 6.8–9", "Πᾶς ὁ ἐν αὐτῷ μένων οὐχ ἁμαρτάνει· πᾶς ὁ ἁμαρτάνων οὐχ ἑώρακεν αὐτὸν οὐδὲ ἔγνωκεν αὐτόν.", "Every one who abides in him does not sin; every one who sins has neither seen him nor known him.", ["Every one who sees him abides in him forever.", "No one has seen God at any time, except the Son.", "He who hears his voice follows him and does not flee."]),
        gk_en("h41_5", "Exercise 6.13", "Εἰς τοῦτο ἐφανερώθη ὁ υἱὸς τοῦ θεοῦ ἵνα λύσῃ τὰ ἔργα τοῦ διαβόλου.", "For this purpose the Son of God was manifested, that he might destroy the works of the devil.", ["For this purpose the Son of God came, that the sheep might have life.", "The Son of God came to manifest the works of the Father.", "He who practices righteousness is righteous, as he is righteous."]),
        en_gk("h41_6", "Exercise 7.1", "They who do not enter in through the door into the house are thieves and robbers.", ["οἱ", "μὴ", "εἰσερχόμενοι", "διὰ", "τῆς", "θύρας", "εἰς", "τὸν", "οἶκον", "κλέπται", "εἰσὶν", "καὶ", "λῃσταί"], clauses=[[["οἱ", "μὴ", "εἰσερχόμενοι", "διὰ", "τῆς", "θύρας", "εἰς", "τὸν", "οἶκον"], ["κλέπται", "καὶ", "λῃσταί"], ["εἰσὶν"]]]),
        en_gk("h41_7", "Exercise 7.2", "These sheep follow this man because they hear his voice.", ["ταῦτα", "τὰ", "πρόβατα", "ἀκολουθοῦσιν", "τούτῳ", "τῷ", "ἀνθρώπῳ", "ὅτι", "ἀκούουσιν", "τῆς", "φωνῆς", "αὐτοῦ"], clauses=[[["ταῦτα", "τὰ", "πρόβατα"], ["ἀκολουθοῦσιν"], ["τούτῳ", "τῷ", "ἀνθρώπῳ"]], [["ὅτι"]], [["ἀκούουσιν"], ["τῆς", "φωνῆς", "αὐτοῦ"]]]),
        en_gk("h41_8", "Exercise 7.3", "The good shepherds lay down their lives for the sheep.", ["οἱ", "ποιμένες", "οἱ", "καλοὶ", "τιθέασιν", "τὰς", "ψυχὰς", "αὐτῶν", "ὑπὲρ", "τῶν", "προβάτων"], clauses=[[["οἱ", "ποιμένες", "οἱ", "καλοὶ"], ["τιθέασιν"], ["τὰς", "ψυχὰς", "αὐτῶν"], ["ὑπὲρ", "τῶν", "προβάτων"]]]),
        en_gk("h41_9", "Exercise 7.4", "The hirelings see the wolves coming and leave their sheep and fly into the city.", ["οἱ", "μισθωτοὶ", "θεωροῦσιν", "τοὺς", "λύκους", "ἐρχομένους", "καὶ", "ἀφίουσιν", "τὰ", "πρόβατα", "καὶ", "φεύγουσιν", "εἰς", "τὴν", "πόλιν"], clauses=[[["οἱ", "μισθωτοὶ"], ["θεωροῦσιν"], ["τοὺς", "λύκους", "ἐρχομένους"]], [["καὶ"]], [["ἀφίουσιν"], ["τὰ", "πρόβατα"]], [["καὶ"]], [["φεύγουσιν"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h41_10", "Exercise 7.5", "What does he say? Why do ye hear him? Will ye also believe on his name?", ["τί", "λέγει;", "τί", "αὐτοῦ", "ἀκούετε;", "καὶ", "ὑμεῖς", "πιστεύσετε", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ;"], clauses=[[["τί"], ["λέγει;"]], [["τί"], ["αὐτοῦ"], ["ἀκούετε;"]], [["καὶ", "ὑμεῖς"], ["πιστεύσετε"], ["εἰς", "τὸ", "ὄνομα", "αὐτοῦ;"]]]),
        en_gk("h41_11", "Exercise 7.6", "He who hears me speaking will follow me.", ["ὁ", "ἀκούων", "μου", "λαλοῦντος", "ἀκολουθήσει", "μοι"], clauses=[[["ὁ", "ἀκούων", "μου", "λαλοῦντος"], ["ἀκολουθήσει"], ["μοι"]]]),
        en_gk("h41_12", "Exercise 7.7", "You and I will go into the city.", ["σὺ", "καὶ", "ἐγὼ", "πορευσόμεθα", "εἰς", "τὴν", "πόλιν"], clauses=[[["σὺ", "καὶ", "ἐγὼ"], ["πορευσόμεθα"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h41_13", "Exercise 7.8", "The Jews were seeking to lay hold of Jesus.", ["οἱ", "Ἰουδαῖοι", "ἐζήτουν", "πιάσαι", "τὸν", "Ἰησοῦν"], clauses=[[["οἱ", "Ἰουδαῖοι"], ["ἐζήτουν"], ["πιάσαι"], ["τὸν", "Ἰησοῦν"]]]),
        en_gk("h41_14", "Exercise 7.9", "He was doing many good works there, but they did not believe on him.", ["πολλὰ", "καλὰ", "ἔργα", "ἐποίει", "ἐκεῖ,", "ἀλλʼ", "οὐκ", "ἐπίστευσαν", "εἰς", "αὐτόν"], clauses=[[["πολλὰ", "καλὰ", "ἔργα"], ["ἐποίει"], ["ἐκεῖ,"]], [["ἀλλʼ"]], [["οὐκ", "ἐπίστευσαν"], ["εἰς", "αὐτόν"]]]),
        en_gk("h41_15", "Exercise 7.10", "Many believed on him because they saw him doing these signs.", ["πολλοὶ", "ἐπίστευσαν", "εἰς", "αὐτὸν", "ὅτι", "εἶδον", "αὐτὸν", "ποιοῦντα", "ταῦτα", "τὰ", "σημεῖα"], clauses=[[["πολλοὶ"], ["ἐπίστευσαν"], ["εἰς", "αὐτὸν"]], [["ὅτι"]], [["εἶδον"], ["αὐτὸν"], ["ποιοῦντα", "ταῦτα", "τὰ", "σημεῖα"]]]),
    ],
    "42": [
        gk_en("h42_1", "Exercise 5(b).1", "Πᾶς ὁ γεγεννημένος ἐκ τοῦ θεοῦ ἁμαρτίαν οὐ ποιεῖ, ὅτι σπέρμα αὐτοῦ ἐν αὐτῷ μένει, καὶ οὐ δύναται ἁμαρτάνειν, ὅτι ἐκ τοῦ θεοῦ γεγέννηται.", "Every one who has been born of God does not commit sin, because his seed abides in him; and he cannot sin, because he has been born of God.", ["Every one who believes on God has eternal life and shall not die.", "He who commits sin is of the devil, because the devil sins from the beginning.", "Whoever abides in the light does not stumble."]),
        gk_en("h42_2", "Exercise 5(b).3–4", "Πᾶς ὁ μὴ ποιῶν δικαιοσύνην οὐκ ἔστιν ἐκ τοῦ θεοῦ, καὶ ὁ μὴ ἀγαπῶν τὸν ἀδελφὸν αὐτοῦ. ὅτι αὕτη ἐστὶν ἡ ἀγγελία ἣν ἠκούσατε ἀπʼ ἀρχῆς, ἵνα ἀγαπῶμεν ἀλλήλους.", "Every one who does not practice righteousness is not of God, nor is the one who does not love his brother. For this is the message which ye heard from the beginning, that we should love one another.", ["He who loves his brother abides in the light and knows the truth.", "This is the commandment which we have from him, to believe on his Son.", "Every one who practices righteousness has been born of God."]),
        gk_en("h42_3", "Exercise 5(b).7", "Μὴ θαυμάζετε, ἀδελφοί, εἰ μισεῖ ὑμᾶς ὁ κόσμος.", "Do not marvel, brothers, if the world hates you.", ["Do not marvel that I said to you, Ye must be born again.", "Do not love the world, brothers, nor the things in the world.", "If the world hates you, know that it hated me first."]),
        gk_en("h42_4", "Exercise 5(b).8–9", "Ἡμεῖς οἴδαμεν ὅτι μεταβεβήκαμεν ἐκ τοῦ θανάτου εἰς τὴν ζωήν, ὅτι ἀγαπῶμεν τοὺς ἀδελφούς· ὁ μὴ ἀγαπῶν μένει ἐν τῷ θανάτῳ.", "We know that we have passed out of death into life, because we love the brothers; he who does not love abides in death.", ["He who hears my word has passed out of death into life.", "He who believes in me, even if he dies, shall live.", "We know that the Son of God has come and given us life."]),
        gk_en("h42_5", "Exercise 5(b).10", "Πᾶς ὁ μισῶν τὸν ἀδελφὸν αὐτοῦ ἀνθρωποκτόνος ἐστίν, καὶ οἴδατε ὅτι πᾶς ἀνθρωποκτόνος οὐκ ἔχει ζωὴν αἰώνιον ἐν αὐτῷ μένουσαν.", "Every one who hates his brother is a murderer, and ye know that no murderer has eternal life abiding in him.", ["Every one who hates his brother walks in darkness and does not know where he goes.", "He who denies the Son does not have eternal life.", "Every one who loves his brother has eternal life."]),
        en_gk("h42_6", "Exercise 6.1", "Mary, the sister of Lazarus, anointed the Saviour with ointment and wiped his feet with her hair.", ["Μαρία,", "ἡ", "ἀδελφὴ", "τοῦ", "Λαζάρου,", "ἤλειψεν", "τὸν", "σωτῆρα", "μύρῳ", "καὶ", "ἐξέμαξεν", "τοὺς", "πόδας", "αὐτοῦ", "ταῖς", "θριξὶν", "αὐτῆς"], clauses=[[["Μαρία,", "ἡ", "ἀδελφὴ", "τοῦ", "Λαζάρου,"], ["ἤλειψεν"], ["τὸν", "σωτῆρα"], ["μύρῳ"]], [["καὶ"]], [["ἐξέμαξεν"], ["τοὺς", "πόδας", "αὐτοῦ"], ["ταῖς", "θριξὶν", "αὐτῆς"]]]),
        en_gk("h42_7", "Exercise 6.2", "Jesus hears that Lazarus is sick, and after two days he says to his disciples, Let us go to the village of Bethany.", ["ὁ", "Ἰησοῦς", "ἀκούει", "ὅτι", "Λάζαρος", "ἀσθενεῖ,", "καὶ", "μετὰ", "δύο", "ἡμέρας", "λέγει", "τοῖς", "μαθηταῖς", "αὐτοῦ,", "ἄγωμεν", "εἰς", "τὴν", "κώμην", "Βηθανίας"], clauses=[[["ὁ", "Ἰησοῦς"], ["ἀκούει"]], [["ὅτι"]], [["Λάζαρος"], ["ἀσθενεῖ,"]], [["καὶ"]], [["μετὰ", "δύο", "ἡμέρας"], ["λέγει"], ["τοῖς", "μαθηταῖς", "αὐτοῦ,"]], [["ἄγωμεν"], ["εἰς", "τὴν", "κώμην", "Βηθανίας"]]]),
        en_gk("h42_8", "Exercise 6.3", "He who walks in the day is able to see the light, but he who walks in the night will stumble in the darkness.", ["ὁ", "περιπατῶν", "ἐν", "τῇ", "ἡμέρᾳ", "δύναται", "βλέπειν", "τὸ", "φῶς,", "ὁ", "δὲ", "περιπατῶν", "ἐν", "τῇ", "νυκτὶ", "προσκόψει", "ἐν", "τῇ", "σκοτίᾳ"], clauses=[[["ὁ", "περιπατῶν", "ἐν", "τῇ", "ἡμέρᾳ"], ["δύναται"], ["βλέπειν"], ["τὸ", "φῶς,"]], [["ὁ", "δὲ", "περιπατῶν", "ἐν", "τῇ", "νυκτὶ"], ["προσκόψει"], ["ἐν", "τῇ", "σκοτίᾳ"]]]),
        en_gk("h42_9", "Exercise 6.4", "Many of the Jews came unto the two sisters that they might console them.", ["πολλοὶ", "ἐκ", "τῶν", "Ἰουδαίων", "ἦλθον", "πρὸς", "τὰς", "δύο", "ἀδελφὰς", "ἵνα", "παραμυθήσωνται", "αὐτάς"], clauses=[[["πολλοὶ", "ἐκ", "τῶν", "Ἰουδαίων"], ["ἦλθον"], ["πρὸς", "τὰς", "δύο", "ἀδελφὰς"]], [["ἵνα"]], [["παραμυθήσωνται"], ["αὐτάς"]]]),
        en_gk("h42_10", "Exercise 6.5", "When Jesus came to the village, Martha met him.", ["ὡς", "ἦλθεν", "ὁ", "Ἰησοῦς", "εἰς", "τὴν", "κώμην,", "Μάρθα", "ὑπήντησεν", "αὐτῷ"], clauses=[[["ὡς"]], [["ἦλθεν"], ["ὁ", "Ἰησοῦς"], ["εἰς", "τὴν", "κώμην,"]], [["Μάρθα"], ["ὑπήντησεν"], ["αὐτῷ"]]]),
        en_gk("h42_11", "Exercise 6.6", "Come and see where they have laid him.", ["ἔρχου", "καὶ", "ἴδε", "ποῦ", "τεθείκασιν", "αὐτόν"], clauses=[[["ἔρχου"]], [["καὶ"]], [["ἴδε"]], [["ποῦ"], ["τεθείκασιν"], ["αὐτόν"]]]),
        en_gk("h42_12", "Exercise 6.7", "That man was not able to open the eyes of the blind.", ["ἐκεῖνος", "ὁ", "ἄνθρωπος", "οὐκ", "ἐδύνατο", "ἀνοῖξαι", "τοὺς", "ὀφθαλμοὺς", "τῶν", "τυφλῶν"], clauses=[[["ἐκεῖνος", "ὁ", "ἄνθρωπος"], ["οὐκ", "ἐδύνατο"], ["ἀνοῖξαι"], ["τοὺς", "ὀφθαλμοὺς", "τῶν", "τυφλῶν"]]]),
        en_gk("h42_13", "Exercise 6.8", "He who came to the tomb of Lazarus is able to do greater signs than these.", ["ὁ", "ἐλθὼν", "εἰς", "τὸ", "μνημεῖον", "τοῦ", "Λαζάρου", "δύναται", "ποιεῖν", "μείζονα", "τούτων", "σημεῖα"], clauses=[[["ὁ", "ἐλθὼν", "εἰς", "τὸ", "μνημεῖον", "τοῦ", "Λαζάρου"], ["δύναται"], ["ποιεῖν"], ["μείζονα", "τούτων", "σημεῖα"]]]),
    ],
    "43": [
        gk_en("h43_1", "Exercise 6(b).1–2", "Ἐν τούτῳ ἐγνώκαμεν τὴν ἀγάπην, ὅτι ἐκεῖνος ὑπὲρ ἡμῶν τὴν ψυχὴν αὐτοῦ ἔθηκεν· καὶ ἡμεῖς ὀφείλομεν ὑπὲρ τῶν ἀδελφῶν τὰς ψυχὰς θεῖναι.", "By this we know love, that he laid down his life for us; and we ought to lay down our lives for the brothers.", ["By this we know love, that God sent his Son into the world.", "The good shepherd lays down his life for the sheep.", "Greater love has no one than this, to lay down his life for his friends."]),
        gk_en("h43_2", "Exercise 6(b).4", "Τεκνία, μὴ ἀγαπῶμεν λόγῳ μηδὲ τῇ γλώσσῃ ἀλλὰ ἐν ἔργῳ καὶ ἀληθείᾳ.", "Little children, let us not love in word or with the tongue, but in deed and in truth.", ["Little children, abide in him and keep his commandments.", "Let us love one another, because love is of God.", "Worship the Father not on this mountain, but in spirit and truth."]),
        gk_en("h43_3", "Exercise 6(b).5", "Ἐν τούτῳ γνωσόμεθα ὅτι ἐκ τῆς ἀληθείας ἐσμέν, καὶ ἔμπροσθεν αὐτοῦ πείσομεν τὴν καρδίαν ἡμῶν, ὅτι ἐὰν καταγινώσκῃ ἡμῶν ἡ καρδία, ὅτι μείζων ἐστὶν ὁ θεὸς τῆς καρδίας ἡμῶν καὶ γινώσκει πάντα.", "By this we shall know that we are of the truth, and shall assure our heart before him; for if our heart condemns us, God is greater than our heart and knows all things.", ["By this we know that we know him, if we keep his commandments.", "Our heart is not troubled because we believe in God.", "God knows what is in man and needs no one to bear witness."]),
        gk_en("h43_4", "Exercise 6(b).7", "Καὶ αὕτη ἐστὶν ἡ ἐντολὴ αὐτοῦ, ἵνα πιστεύσωμεν τῷ ὀνόματι τοῦ υἱοῦ αὐτοῦ Ἰησοῦ Χριστοῦ καὶ ἀγαπῶμεν ἀλλήλους, καθὼς ἔδωκεν ἐντολὴν ἡμῖν.", "And this is his commandment, that we should believe in the name of his Son Jesus Christ and love one another, just as he gave us a commandment.", ["A new commandment I give you, that ye love one another.", "This is the work of God, that ye believe on him whom he sent.", "If ye love me, ye will keep my commandments."]),
        gk_en("h43_5", "Exercise 6(b).8–9", "Καὶ ὁ τηρῶν τὰς ἐντολὰς αὐτοῦ ἐν αὐτῷ μένει καὶ αὐτὸς ἐν αὐτῷ· καὶ ἐν τούτῳ γινώσκομεν ὅτι μένει ἐν ἡμῖν, ἐκ τοῦ πνεύματος οὗ ἡμῖν ἔδωκεν.", "And he who keeps his commandments abides in him, and he in him; and by this we know that he abides in us, by the Spirit whom he gave us.", ["He who abides in my word knows the truth.", "By this all will know that ye are my disciples, if ye have love for one another.", "He who receives the Spirit knows the Father and the Son."]),
        en_gk("h43_6", "Exercise 7.1", "They anointed the feet of the disciples.", ["ἤλειψαν", "τοὺς", "πόδας", "τῶν", "μαθητῶν"], clauses=[[["ἤλειψαν"], ["τοὺς", "πόδας", "τῶν", "μαθητῶν"]]]),
        en_gk("h43_7", "Exercise 7.2", "They came in order that they might see the man whom Jesus raised from the dead.", ["ἦλθον", "ἵνα", "ἴδωσιν", "τὸν", "ἄνθρωπον", "ὃν", "ἤγειρεν", "ἐκ", "νεκρῶν", "ὁ", "Ἰησοῦς"], clauses=[[["ἦλθον"]], [["ἵνα"]], [["ἴδωσιν"], ["τὸν", "ἄνθρωπον"]], [["ὃν"], ["ἤγειρεν"], ["ἐκ", "νεκρῶν"], ["ὁ", "Ἰησοῦς"]]]),
        en_gk("h43_8", "Exercise 7.3", "This man took the branches of the palm-tree in his hand, and was crying, Behold the King of the Jews.", ["οὗτος", "ὁ", "ἄνθρωπος", "ἔλαβεν", "τὰ", "βαΐα", "τῶν", "φοινίκων", "ἐν", "τῇ", "χειρὶ", "αὐτοῦ,", "καὶ", "ἔκραζεν,", "ἴδε", "ὁ", "βασιλεὺς", "τῶν", "Ἰουδαίων"], clauses=[[["οὗτος", "ὁ", "ἄνθρωπος"], ["ἔλαβεν"], ["τὰ", "βαΐα", "τῶν", "φοινίκων"], ["ἐν", "τῇ", "χειρὶ", "αὐτοῦ,"]], [["καὶ"]], [["ἔκραζεν,"]], [["ἴδε"], ["ὁ", "βασιλεὺς", "τῶν", "Ἰουδαίων"]]]),
        en_gk("h43_9", "Exercise 7.4", "The disciples remembered that they did these things unto him.", ["ἐμνήσθησαν", "οἱ", "μαθηταὶ", "ὅτι", "ταῦτα", "ἐποίησαν", "αὐτῷ"], clauses=[[["ἐμνήσθησαν"], ["οἱ", "μαθηταὶ"]], [["ὅτι"]], [["ταῦτα"], ["ἐποίησαν"], ["αὐτῷ"]]]),
        en_gk("h43_10", "Exercise 7.5", "The Greeks came up unto the feast, that they might see Jesus.", ["οἱ", "Ἕλληνες", "ἀνέβησαν", "εἰς", "τὴν", "ἑορτήν,", "ἵνα", "ἴδωσιν", "τὸν", "Ἰησοῦν"], clauses=[[["οἱ", "Ἕλληνες"], ["ἀνέβησαν"], ["εἰς", "τὴν", "ἑορτήν,"]], [["ἵνα"]], [["ἴδωσιν"], ["τὸν", "Ἰησοῦν"]]]),
        en_gk("h43_11", "Exercise 7.6", "He who loves the Saviour will follow him.", ["ὁ", "ἀγαπῶν", "τὸν", "σωτῆρα", "ἀκολουθήσει", "αὐτῷ"], clauses=[[["ὁ", "ἀγαπῶν", "τὸν", "σωτῆρα"], ["ἀκολουθήσει"], ["αὐτῷ"]]]),
        en_gk("h43_12", "Exercise 7.7", "When the Son of Man will come in his power, he will cast out the ruler of this world.", ["ὅταν", "ἔλθῃ", "ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου", "ἐν", "τῇ", "ἐξουσίᾳ", "αὐτοῦ,", "ἐκβαλεῖ", "τὸν", "ἄρχοντα", "τοῦ", "κόσμου", "τούτου"], clauses=[[["ὅταν"], ["ἔλθῃ"], ["ὁ", "υἱὸς", "τοῦ", "ἀνθρώπου"], ["ἐν", "τῇ", "ἐξουσίᾳ", "αὐτοῦ,"]], [["ἐκβαλεῖ"], ["τὸν", "ἄρχοντα", "τοῦ", "κόσμου", "τούτου"]]]),
        en_gk("h43_13", "Exercise 7.8", "Walk in the light in order that you may become sons of light.", ["περιπατεῖτε", "ἐν", "τῷ", "φωτὶ", "ἵνα", "υἱοὶ", "φωτὸς", "γένησθε"], clauses=[[["περιπατεῖτε"], ["ἐν", "τῷ", "φωτὶ"]], [["ἵνα"]], [["υἱοὶ", "φωτὸς"], ["γένησθε"]]]),
    ],
    "44": [
        gk_en("h44_1", "Exercise 6(b).1", "Ἀγαπητοί, μὴ παντὶ πνεύματι πιστεύετε, ἀλλὰ δοκιμάζετε τὰ πνεύματα εἰ ἐκ τοῦ θεοῦ ἐστίν, ὅτι πολλοὶ ψευδοπροφῆται ἐξεληλύθασιν εἰς τὸν κόσμον.", "Beloved, do not believe every spirit, but test the spirits to see whether they are of God, because many false prophets have gone out into the world.", ["Beloved, believe the Spirit of truth, who comes from God.", "Many prophets came into the world to bear witness to the light.", "Do not marvel if false prophets speak against the truth."]),
        gk_en("h44_2", "Exercise 6(b).2–3", "Ἐν τούτῳ γινώσκετε τὸ πνεῦμα τοῦ θεοῦ· πᾶν πνεῦμα ὃ ὁμολογεῖ Ἰησοῦν Χριστὸν ἐν σαρκὶ ἐληλυθότα ἐκ τοῦ θεοῦ ἐστίν, καὶ πᾶν πνεῦμα ὃ μὴ ὁμολογεῖ τὸν Ἰησοῦν ἐκ τοῦ θεοῦ οὐκ ἔστιν.", "By this ye know the Spirit of God: every spirit that confesses that Jesus Christ has come in the flesh is of God, and every spirit that does not confess Jesus is not of God.", ["By this we know the Spirit, because he abides with us forever.", "Every one who denies the Son does not have the Father either.", "The Word became flesh and dwelt among us."]),
        gk_en("h44_3", "Exercise 6(b).5", "Ὑμεῖς ἐκ τοῦ θεοῦ ἐστέ, τεκνία, καὶ νενικήκατε αὐτούς, ὅτι μείζων ἐστὶν ὁ ἐν ὑμῖν ἢ ὁ ἐν τῷ κόσμῳ.", "Ye are of God, little children, and have conquered them, because greater is he who is in you than he who is in the world.", ["Ye are my disciples, because ye have kept my word.", "Take courage, for I have conquered the world.", "Young men, ye are strong and have conquered the evil one."]),
        gk_en("h44_4", "Exercise 6(b).6–7", "Αὐτοὶ ἐκ τοῦ κόσμου εἰσίν· διὰ τοῦτο ἐκ τοῦ κόσμου λαλοῦσιν καὶ ὁ κόσμος αὐτῶν ἀκούει.", "They are of the world; therefore they speak from the world, and the world hears them.", ["They went out from us, but they were not of us.", "We are not of the world, therefore the world hates us.", "The world did not know him, though it was made through him."]),
        gk_en("h44_5", "Exercise 6(b).8–9", "Ἡμεῖς ἐκ τοῦ θεοῦ ἐσμέν· ὁ γινώσκων τὸν θεὸν ἀκούει ἡμῶν, ὃς οὐκ ἔστιν ἐκ τοῦ θεοῦ οὐκ ἀκούει ἡμῶν. ἐκ τούτου γινώσκομεν τὸ πνεῦμα τῆς ἀληθείας καὶ τὸ πνεῦμα τῆς πλάνης.", "We are of God; he who knows God hears us, he who is not of God does not hear us. By this we know the Spirit of truth and the spirit of error.", ["My sheep hear my voice, and I know them and they follow me.", "We know that we are of God, and the whole world lies in the evil one.", "He who is of the truth hears my voice."]),
        en_gk("h44_6", "Exercise 7.1", "They rise from supper and put on their garments.", ["ἐγείρονται", "ἐκ", "τοῦ", "δείπνου", "καὶ", "λαμβάνουσιν", "τὰ", "ἱμάτια", "αὐτῶν"], clauses=[[["ἐγείρονται"], ["ἐκ", "τοῦ", "δείπνου"]], [["καὶ"]], [["λαμβάνουσιν"], ["τὰ", "ἱμάτια", "αὐτῶν"]]]),
        en_gk("h44_7", "Exercise 7.2", "They begin to wash the hands of the children who came to see them.", ["ἄρχονται", "νίπτειν", "τὰς", "χεῖρας", "τῶν", "παιδίων", "τῶν", "ἐλθόντων", "ἰδεῖν", "αὐτούς"], clauses=[[["ἄρχονται"], ["νίπτειν"], ["τὰς", "χεῖρας", "τῶν", "παιδίων", "τῶν", "ἐλθόντων", "ἰδεῖν", "αὐτούς"]]]),
        en_gk("h44_8", "Exercise 7.3", "He washed not only the hands, but also the feet of his disciples.", ["ἔνιψεν", "οὐ", "μόνον", "τὰς", "χεῖρας,", "ἀλλὰ", "καὶ", "τοὺς", "πόδας", "τῶν", "μαθητῶν", "αὐτοῦ"], clauses=[[["ἔνιψεν"], ["οὐ", "μόνον", "τὰς", "χεῖρας,"], ["ἀλλὰ", "καὶ", "τοὺς", "πόδας", "τῶν", "μαθητῶν", "αὐτοῦ"]]]),
        en_gk("h44_9", "Exercise 7.4", "They did not know what he had done to them, because they did not comprehend the truth.", ["οὐκ", "ᾔδεισαν", "τί", "πεποίηκεν", "αὐτοῖς,", "ὅτι", "οὐ", "κατέλαβον", "τὴν", "ἀλήθειαν"], clauses=[[["οὐκ", "ᾔδεισαν"]], [["τί"], ["πεποίηκεν"], ["αὐτοῖς,"]], [["ὅτι"]], [["οὐ", "κατέλαβον"], ["τὴν", "ἀλήθειαν"]]]),
        en_gk("h44_10", "Exercise 7.5", "The disciple is not greater than his teacher, nor is the servant greater than his master.", ["οὐκ", "ἔστιν", "μαθητὴς", "μείζων", "τοῦ", "διδασκάλου", "αὐτοῦ,", "οὐδὲ", "δοῦλος", "μείζων", "τοῦ", "κυρίου", "αὐτοῦ"], clauses=[[["οὐκ", "ἔστιν"], ["μαθητὴς"], ["μείζων", "τοῦ", "διδασκάλου", "αὐτοῦ,"]], [["οὐδὲ"], ["δοῦλος"], ["μείζων", "τοῦ", "κυρίου", "αὐτοῦ"]]]),
        en_gk("h44_11", "Exercise 7.6", "He gave us a new commandment, that we should love one another.", ["ἐντολὴν", "καινὴν", "ἔδωκεν", "ἡμῖν,", "ἵνα", "ἀγαπῶμεν", "ἀλλήλους"], clauses=[[["ἐντολὴν", "καινὴν"], ["ἔδωκεν"], ["ἡμῖν,"]], [["ἵνα"]], [["ἀγαπῶμεν"], ["ἀλλήλους"]]]),
        en_gk("h44_12", "Exercise 7.7", "Where art thou going? Are you able to follow me where I am going?", ["ποῦ", "ὑπάγεις;", "δύνασαι", "ἀκολουθῆσαί", "μοι", "ὅπου", "ἐγὼ", "ὑπάγω;"], clauses=[[["ποῦ"], ["ὑπάγεις;"]], [["δύνασαι"], ["ἀκολουθῆσαί", "μοι"]], [["ὅπου"], ["ἐγὼ"], ["ὑπάγω;"]]]),
    ],
    "45": [
        gk_en("h45_1", "Exercise 6(b).1–2", "Ἀγαπητοί, ἀγαπῶμεν ἀλλήλους, ὅτι ἡ ἀγάπη ἐκ τοῦ θεοῦ ἐστίν, καὶ πᾶς ὁ ἀγαπῶν ἐκ τοῦ θεοῦ γεγέννηται καὶ γινώσκει τὸν θεόν. ὁ μὴ ἀγαπῶν οὐκ ἔγνω τὸν θεόν, ὅτι ὁ θεὸς ἀγάπη ἐστίν.", "Beloved, let us love one another, because love is of God; and every one who loves has been born of God and knows God. He who does not love has not known God, because God is love.", ["Beloved, keep my commandments, because God is light.", "He who loves his brother abides in the light and does not stumble.", "If we love God, we shall see him as he is."]),
        gk_en("h45_2", "Exercise 6(b).3", "Ἐν τούτῳ ἐφανερώθη ἡ ἀγάπη τοῦ θεοῦ ἐν ἡμῖν, ὅτι τὸν υἱὸν αὐτοῦ τὸν μονογενῆ ἀπέσταλκεν ὁ θεὸς εἰς τὸν κόσμον ἵνα ζήσωμεν διʼ αὐτοῦ.", "In this the love of God was manifested among us, that God has sent his only-begotten Son into the world that we might live through him.", ["God so loved the world that he gave his only-begotten Son.", "The Word was manifested to us that we might have fellowship with the Father.", "By this we know love, that he laid down his life for us."]),
        gk_en("h45_3", "Exercise 6(b).4–5", "Ἐν τούτῳ ἐστὶν ἡ ἀγάπη, οὐχ ὅτι ἡμεῖς ἠγαπήκαμεν τὸν θεόν, ἀλλʼ ὅτι αὐτὸς ἠγάπησεν ἡμᾶς καὶ ἀπέστειλεν τὸν υἱὸν αὐτοῦ ἱλασμὸν περὶ τῶν ἁμαρτιῶν ἡμῶν. ἀγαπητοί, εἰ οὕτως ὁ θεὸς ἠγάπησεν ἡμᾶς, καὶ ἡμεῖς ὀφείλομεν ἀλλήλους ἀγαπᾶν.", "In this is love, not that we have loved God, but that he loved us and sent his Son as a propitiation for our sins. Beloved, if God so loved us, we also ought to love one another.", ["We love God because we have seen his glory in his Son.", "If ye love me, keep my commandments and love one another.", "He is the propitiation for our sins and for the whole world."]),
        gk_en("h45_4", "Exercise 6(b).6", "Θεὸν οὐδεὶς πώποτε τεθέαται· ἐὰν ἀγαπῶμεν ἀλλήλους, ὁ θεὸς ἐν ἡμῖν μένει καὶ ἡ ἀγάπη αὐτοῦ τετελειωμένη ἐν ἡμῖν ἐστίν.", "No one has ever beheld God; if we love one another, God abides in us and his love is perfected in us.", ["No one has ever seen God; the only-begotten Son has declared him.", "If anyone keeps his word, the love of God is perfected in him.", "Abide in me, and I will abide in you."]),
        gk_en("h45_5", "Exercise 6(b).8–9", "Καὶ ἡμεῖς τεθεάμεθα καὶ μαρτυροῦμεν ὅτι ὁ πατὴρ ἀπέσταλκεν τὸν υἱὸν σωτῆρα τοῦ κόσμου. ὃς ἂν ὁμολογήσῃ ὅτι Ἰησοῦς Χριστός ἐστιν ὁ υἱὸς τοῦ θεοῦ, ὁ θεὸς ἐν αὐτῷ μένει καὶ αὐτὸς ἐν τῷ θεῷ.", "And we have beheld and bear witness that the Father has sent the Son as Saviour of the world. Whoever confesses that Jesus Christ is the Son of God, God abides in him and he in God.", ["We know that this one is truly the Saviour of the world.", "Every one who confesses the Son has the Father also.", "We have seen and heard him, and we declare eternal life to you."]),
        en_gk("h45_6", "Exercise 7.1", "Let not your hearts be troubled.", ["μὴ", "ταρασσέσθω", "ὑμῶν", "ἡ", "καρδία"], clauses=[[["μὴ", "ταρασσέσθω"], ["ὑμῶν", "ἡ", "καρδία"]]]),
        en_gk("h45_7", "Exercise 7.2", "He goes to prepare a mansion for those who believe on his name.", ["πορεύεται", "ἑτοιμάσαι", "μονὴν", "τοῖς", "πιστεύουσιν", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ"], clauses=[[["πορεύεται"], ["ἑτοιμάσαι"], ["μονὴν"], ["τοῖς", "πιστεύουσιν", "εἰς", "τὸ", "ὄνομα", "αὐτοῦ"]]]),
        en_gk("h45_8", "Exercise 7.3", "No one is able to come unto the Father, unless through the Son.", ["οὐδεὶς", "δύναται", "ἐλθεῖν", "πρὸς", "τὸν", "πατέρα,", "εἰ", "μὴ", "διὰ", "τοῦ", "υἱοῦ"], clauses=[[["οὐδεὶς"], ["δύναται"], ["ἐλθεῖν"], ["πρὸς", "τὸν", "πατέρα,"]], [["εἰ", "μὴ"], ["διὰ", "τοῦ", "υἱοῦ"]]]),
        en_gk("h45_9", "Exercise 7.4", "Show us the way, and we will follow thee.", ["δεῖξον", "ἡμῖν", "τὴν", "ὁδόν,", "καὶ", "ἀκολουθήσομέν", "σοι"], clauses=[[["δεῖξον"], ["ἡμῖν"], ["τὴν", "ὁδόν,"]], [["καὶ"]], [["ἀκολουθήσομέν", "σοι"]]]),
        en_gk("h45_10", "Exercise 7.5", "He will not leave thee an orphan, but will come again unto thee.", ["οὐκ", "ἀφήσει", "σε", "ὀρφανόν,", "ἀλλὰ", "πάλιν", "ἐλεύσεται", "πρὸς", "σέ"], clauses=[[["οὐκ", "ἀφήσει"], ["σε"], ["ὀρφανόν,"]], [["ἀλλὰ"]], [["πάλιν"], ["ἐλεύσεται"], ["πρὸς", "σέ"]]]),
        en_gk("h45_11", "Exercise 7.6", "He who loves me will keep my commandments, because I abide in him.", ["ὁ", "ἀγαπῶν", "με", "τηρήσει", "τὰς", "ἐντολάς", "μου,", "ὅτι", "ἐγὼ", "ἐν", "αὐτῷ", "μένω"], clauses=[[["ὁ", "ἀγαπῶν", "με"], ["τηρήσει"], ["τὰς", "ἐντολάς", "μου,"]], [["ὅτι"]], [["ἐγὼ"], ["ἐν", "αὐτῷ"], ["μένω"]]]),
        en_gk("h45_12", "Exercise 7.7", "The world does not love the Son of God, but hates him.", ["ὁ", "κόσμος", "οὐκ", "ἀγαπᾷ", "τὸν", "υἱὸν", "τοῦ", "θεοῦ,", "ἀλλὰ", "μισεῖ", "αὐτόν"], clauses=[[["ὁ", "κόσμος"], ["οὐκ", "ἀγαπᾷ"], ["τὸν", "υἱὸν", "τοῦ", "θεοῦ,"]], [["ἀλλὰ"]], [["μισεῖ"], ["αὐτόν"]]]),
    ],
    "46": [
        gk_en("h46_1", "Exercise 5(b).1", "Ὁ θεὸς ἀγάπη ἐστίν, καὶ ὁ μένων ἐν τῇ ἀγάπῃ ἐν τῷ θεῷ μένει καὶ ὁ θεὸς ἐν αὐτῷ μένει.", "God is love, and he who abides in love abides in God, and God abides in him.", ["God is light, and he who walks in the light abides in God.", "He who keeps his commandments abides in his love.", "Abide in me, and I will abide in you."]),
        gk_en("h46_2", "Exercise 5(b).2", "Ἐν τούτῳ τετελείωται ἡ ἀγάπη μεθʼ ἡμῶν, ἵνα παρρησίαν ἔχωμεν ἐν τῇ ἡμέρᾳ τῆς κρίσεως, ὅτι καθὼς ἐκεῖνός ἐστιν καὶ ἡμεῖς ἐσμὲν ἐν τῷ κόσμῳ τούτῳ.", "By this love has been perfected with us, that we may have boldness in the day of judgment, because just as he is, so also are we in this world.", ["In this we have boldness before God, that we keep his commandments.", "Abide in him, that when he is manifested we may have boldness.", "In the world ye have tribulation, but take courage."]),
        gk_en("h46_3", "Exercise 5(b).3", "Φόβος οὐκ ἔστιν ἐν τῇ ἀγάπῃ, ἀλλʼ ἡ τελεία ἀγάπη ἔξω βάλλει τὸν φόβον, ὅτι ὁ φόβος κόλασιν ἔχει, ὁ δὲ φοβούμενος οὐ τετελείωται ἐν τῇ ἀγάπῃ.", "There is no fear in love, but perfect love casts out fear, because fear has punishment, and he who fears has not been perfected in love.", ["Let not your heart be troubled, neither let it be afraid.", "Peace I leave with you, so that ye may not fear the world.", "He who loves God casts out all darkness."]),
        gk_en("h46_4", "Exercise 5(b).4–5", "Ἡμεῖς ἀγαπῶμεν, ὅτι αὐτὸς πρῶτος ἠγάπησεν ἡμᾶς. ἐάν τις εἴπῃ ὅτι Ἀγαπῶ τὸν θεόν, καὶ τὸν ἀδελφὸν αὐτοῦ μισῇ, ψεύστης ἐστίν.", "We love, because he first loved us. If anyone says, I love God, and hates his brother, he is a liar.", ["We know God because he first revealed himself to us.", "If anyone says he knows him and does not keep his word, he is a liar.", "Because God so loved us, we ought to love one another."]),
        gk_en("h46_5", "Exercise 5(b).6–7", "Ὁ γὰρ μὴ ἀγαπῶν τὸν ἀδελφὸν αὐτοῦ ὃν ἑώρακεν, τὸν θεὸν ὃν οὐχ ἑώρακεν οὐ δύναται ἀγαπᾶν. καὶ ταύτην τὴν ἐντολὴν ἔχομεν ἀπʼ αὐτοῦ, ἵνα ὁ ἀγαπῶν τὸν θεὸν ἀγαπᾷ καὶ τὸν ἀδελφὸν αὐτοῦ.", "For he who does not love his brother whom he has seen cannot love God whom he has not seen. And this commandment we have from him, that he who loves God should love his brother also.", ["No one has seen God at any time, but we have seen his Son.", "He who loves his brother abides in the light.", "This is my commandment, that ye love one another as I loved you."]),
        en_gk("h46_6", "Exercise 6.1", "I say these things unto you, because you know the truth.", ["ταῦτα", "λέγω", "ὑμῖν,", "ὅτι", "οἴδατε", "τὴν", "ἀλήθειαν"], clauses=[[["ταῦτα"], ["λέγω"], ["ὑμῖν,"]], [["ὅτι"]], [["οἴδατε"], ["τὴν", "ἀλήθειαν"]]]),
        en_gk("h46_7", "Exercise 6.2", "In that day sorrow will fill your hearts, because you have not peace.", ["ἐν", "ἐκείνῃ", "τῇ", "ἡμέρᾳ", "ἡ", "λύπη", "πληρώσει", "τὰς", "καρδίας", "ὑμῶν,", "ὅτι", "εἰρήνην", "οὐκ", "ἔχετε"], clauses=[[["ἐν", "ἐκείνῃ", "τῇ", "ἡμέρᾳ"], ["ἡ", "λύπη"], ["πληρώσει"], ["τὰς", "καρδίας", "ὑμῶν,"]], [["ὅτι"]], [["εἰρήνην"], ["οὐκ", "ἔχετε"]]]),
        en_gk("h46_8", "Exercise 6.3", "I will send the Comforter unto you, who will lead you into all truth.", ["πέμψω", "τὸν", "παράκλητον", "πρὸς", "ὑμᾶς,", "ὃς", "ὁδηγήσει", "ὑμᾶς", "εἰς", "πᾶσαν", "τὴν", "ἀλήθειαν"], clauses=[[["πέμψω"], ["τὸν", "παράκλητον"], ["πρὸς", "ὑμᾶς,"]], [["ὃς"], ["ὁδηγήσει"], ["ὑμᾶς"], ["εἰς", "πᾶσαν", "τὴν", "ἀλήθειαν"]]]),
        en_gk("h46_9", "Exercise 6.4", "You see me now, but a little while and you see me no longer, because I go unto him who sent me.", ["θεωρεῖτέ", "με", "νῦν,", "ἀλλὰ", "μικρὸν", "καὶ", "οὐκέτι", "θεωρεῖτέ", "με,", "ὅτι", "ὑπάγω", "πρὸς", "τὸν", "πέμψαντά", "με"], clauses=[[["θεωρεῖτέ", "με"], ["νῦν,"]], [["ἀλλὰ"]], [["μικρὸν"], ["καὶ"], ["οὐκέτι", "θεωρεῖτέ", "με,"]], [["ὅτι"]], [["ὑπάγω"], ["πρὸς", "τὸν", "πέμψαντά", "με"]]]),
        en_gk("h46_10", "Exercise 6.5", "I have come into the world, but I will leave the world.", ["ἐλήλυθα", "εἰς", "τὸν", "κόσμον,", "ἀλλὰ", "ἀφήσω", "τὸν", "κόσμον"], clauses=[[["ἐλήλυθα"], ["εἰς", "τὸν", "κόσμον,"]], [["ἀλλὰ"]], [["ἀφήσω"], ["τὸν", "κόσμον"]]]),
        en_gk("h46_11", "Exercise 6.6", "I will do the work which thou hast given me to do.", ["ποιήσω", "τὸ", "ἔργον", "ὃ", "δέδωκάς", "μοι", "ἵνα", "ποιήσω"], clauses=[[["ποιήσω"], ["τὸ", "ἔργον"]], [["ὃ"], ["δέδωκάς", "μοι"]], [["ἵνα"]], [["ποιήσω"]]]),
    ],
    "47": [
        gk_en("h47_1", "Exercise 5(b).1", "Πᾶς ὁ πιστεύων ὅτι Ἰησοῦς ἐστιν ὁ Χριστὸς ἐκ τοῦ θεοῦ γεγέννηται, καὶ πᾶς ὁ ἀγαπῶν τὸν γεννήσαντα ἀγαπᾷ τὸν γεγεννημένον ἐξ αὐτοῦ.", "Every one who believes that Jesus is the Christ has been born of God, and every one who loves the one who begot loves the one born of him.", ["Every one who confesses the Son has the Father also.", "Every one who practices righteousness has been born of God.", "Whoever loves God loves his brother also."]),
        gk_en("h47_2", "Exercise 5(b).2–3", "Ἐν τούτῳ γινώσκομεν ὅτι ἀγαπῶμεν τὰ τέκνα τοῦ θεοῦ, ὅταν τὸν θεὸν ἀγαπῶμεν καὶ τὰς ἐντολὰς αὐτοῦ ποιῶμεν. αὕτη γάρ ἐστιν ἡ ἀγάπη τοῦ θεοῦ ἵνα τὰς ἐντολὰς αὐτοῦ τηρῶμεν, καὶ αἱ ἐντολαὶ αὐτοῦ βαρεῖαι οὐκ εἰσίν.", "By this we know that we love the children of God, when we love God and do his commandments. For this is the love of God, that we keep his commandments; and his commandments are not burdensome.", ["By this we know that we know him, if we keep his commandments.", "This is his commandment, that we believe on Jesus Christ.", "If ye love me, ye will keep my words."]),
        gk_en("h47_3", "Exercise 5(b).4–5", "Καὶ αὕτη ἐστὶν ἡ νίκη ἡ νικήσασα τὸν κόσμον, ἡ πίστις ἡμῶν. τίς ἐστιν δὲ ὁ νικῶν τὸν κόσμον εἰ μὴ ὁ πιστεύων ὅτι Ἰησοῦς ἐστιν ὁ υἱὸς τοῦ θεοῦ;", "And this is the victory that has conquered the world, our faith. Who is it that conquers the world except he who believes that Jesus is the Son of God?", ["Take courage, I have conquered the world.", "Young men, ye have conquered the evil one because the word of God abides in you.", "Who is the liar except he who denies that Jesus is the Christ?"]),
        gk_en("h47_4", "Exercise 5(b).6", "Οὗτός ἐστιν ὁ ἐλθὼν διʼ ὕδατος καὶ αἵματος, Ἰησοῦς Χριστός· οὐκ ἐν τῷ ὕδατι μόνον ἀλλʼ ἐν τῷ ὕδατι καὶ ἐν τῷ αἵματι.", "This is he who came through water and blood, Jesus Christ; not in the water only, but in the water and in the blood.", ["I baptize in water, but he baptizes in the Holy Spirit.", "Unless one is born of water and Spirit, he cannot enter the kingdom.", "Out of his side came blood and water."]),
        gk_en("h47_5", "Exercise 5(b).7–8", "Καὶ τὸ πνεῦμά ἐστιν τὸ μαρτυροῦν, ὅτι τὸ πνεῦμά ἐστιν ἡ ἀλήθεια. ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες, τὸ πνεῦμα καὶ τὸ ὕδωρ καὶ τὸ αἷμα, καὶ οἱ τρεῖς εἰς τὸ ἕν εἰσιν.", "And the Spirit is the one who bears witness, because the Spirit is the truth. For there are three who bear witness: the Spirit and the water and the blood; and the three are in agreement.", ["The Spirit of truth whom the Father sends will bear witness concerning me.", "We bear witness to what we have seen and heard.", "My witness is true, and the Father who sent me bears witness of me."]),
        en_gk("h47_6", "Exercise 6.1", "They went out with him unto the place, where was a garden.", ["ἐξῆλθον", "μετʼ", "αὐτοῦ", "εἰς", "τὸν", "τόπον,", "ὅπου", "ἦν", "κῆπος"], clauses=[[["ἐξῆλθον"], ["μετʼ", "αὐτοῦ"], ["εἰς", "τὸν", "τόπον,"]], [["ὅπου"], ["ἦν"], ["κῆπος"]]]),
        en_gk("h47_7", "Exercise 6.2", "Simon Peter drew his sword and cut off the right ear of the high-priest's servant.", ["Σίμων", "Πέτρος", "εἵλκυσεν", "τὴν", "μάχαιραν", "καὶ", "ἀπέκοψεν", "τοῦ", "δούλου", "τοῦ", "ἀρχιερέως", "τὸ", "ὠτάριον", "τὸ", "δεξιόν"], clauses=[[["Σίμων", "Πέτρος"], ["εἵλκυσεν"], ["τὴν", "μάχαιραν"]], [["καὶ"]], [["ἀπέκοψεν"], ["τοῦ", "δούλου", "τοῦ", "ἀρχιερέως"], ["τὸ", "ὠτάριον", "τὸ", "δεξιόν"]]]),
        en_gk("h47_8", "Exercise 6.3", "The priests asked the disciples concerning Jesus and his teaching.", ["οἱ", "ἱερεῖς", "ἠρώτησαν", "τοὺς", "μαθητὰς", "περὶ", "τοῦ", "Ἰησοῦ", "καὶ", "περὶ", "τῆς", "διδαχῆς", "αὐτοῦ"], clauses=[[["οἱ", "ἱερεῖς"], ["ἠρώτησαν"], ["τοὺς", "μαθητὰς"], ["περὶ", "τοῦ", "Ἰησοῦ", "καὶ", "περὶ", "τῆς", "διδαχῆς", "αὐτοῦ"]]]),
        en_gk("h47_9", "Exercise 6.4", "He spoke plainly to the high-priest, but he did not believe what he said.", ["παρρησίᾳ", "ἐλάλησεν", "τῷ", "ἀρχιερεῖ,", "ἀλλʼ", "οὐκ", "ἐπίστευσεν", "οἷς", "εἶπεν"], clauses=[[["παρρησίᾳ"], ["ἐλάλησεν"], ["τῷ", "ἀρχιερεῖ,"]], [["ἀλλʼ"]], [["οὐκ", "ἐπίστευσεν"], ["οἷς", "εἶπεν"]]]),
        en_gk("h47_10", "Exercise 6.5", "The disciples answered and said, His kingdom is not of this world.", ["ἀπεκρίθησαν", "οἱ", "μαθηταὶ", "καὶ", "εἶπον,", "ἡ", "βασιλεία", "αὐτοῦ", "οὐκ", "ἔστιν", "ἐκ", "τοῦ", "κόσμου", "τούτου"], clauses=[[["ἀπεκρίθησαν"], ["οἱ", "μαθηταὶ"]], [["καὶ"]], [["εἶπον,"]], [["ἡ", "βασιλεία", "αὐτοῦ"], ["οὐκ", "ἔστιν"], ["ἐκ", "τοῦ", "κόσμου", "τούτου"]]]),
        en_gk("h47_11", "Exercise 6.6", "Art thou a king?", ["βασιλεὺς", "εἶ", "σύ;"], clauses=[[["βασιλεὺς"], ["εἶ"], ["σύ;"]]]),
        en_gk("h47_12", "Exercise 6.7", "Art thou one of his disciples?", ["μὴ", "καὶ", "σὺ", "ἐκ", "τῶν", "μαθητῶν", "αὐτοῦ", "εἶ;"], clauses=[[["μὴ"], ["καὶ", "σὺ"], ["ἐκ", "τῶν", "μαθητῶν", "αὐτοῦ"], ["εἶ;"]]]),
        en_gk("h47_13", "Exercise 6.8", "The servant of the high-priest said, I saw this man in the garden with Jesus; I know he is one of his disciples.", ["ὁ", "δοῦλος", "τοῦ", "ἀρχιερέως", "εἶπεν,", "εἶδον", "τοῦτον", "τὸν", "ἄνθρωπον", "ἐν", "τῷ", "κήπῳ", "μετὰ", "τοῦ", "Ἰησοῦ·", "οἶδα", "ὅτι", "ἐκ", "τῶν", "μαθητῶν", "αὐτοῦ", "ἐστιν"], clauses=[[["ὁ", "δοῦλος", "τοῦ", "ἀρχιερέως"], ["εἶπεν,"]], [["εἶδον"], ["τοῦτον", "τὸν", "ἄνθρωπον"], ["ἐν", "τῷ", "κήπῳ"], ["μετὰ", "τοῦ", "Ἰησοῦ·"]], [["οἶδα"]], [["ὅτι"]], [["ἐκ", "τῶν", "μαθητῶν", "αὐτοῦ"], ["ἐστιν"]]]),
    ],
    "48": [
        gk_en("h48_1", "Exercise 5(b).1", "Εἰ τὴν μαρτυρίαν τῶν ἀνθρώπων λαμβάνομεν, ἡ μαρτυρία τοῦ θεοῦ μείζων ἐστίν, ὅτι αὕτη ἐστὶν ἡ μαρτυρία τοῦ θεοῦ ὅτι μεμαρτύρηκεν περὶ τοῦ υἱοῦ αὐτοῦ.", "If we receive the testimony of men, the testimony of God is greater; for this is the testimony of God, that he has borne witness concerning his Son.", ["I do not receive testimony from men, for the Father bears witness of me.", "The works which I do bear witness concerning me.", "The testimony of two men is true, and I bear witness of myself."]),
        gk_en("h48_2", "Exercise 5(b).2–3", "Ὁ πιστεύων εἰς τὸν υἱὸν τοῦ θεοῦ ἔχει τὴν μαρτυρίαν ἐν αὐτῷ· ὁ μὴ πιστεύων τῷ θεῷ ψεύστην πεποίηκεν αὐτόν, ὅτι οὐ πεπίστευκεν εἰς τὴν μαρτυρίαν ἣν μεμαρτύρηκεν ὁ θεὸς περὶ τοῦ υἱοῦ αὐτοῦ.", "He who believes on the Son of God has the testimony in himself; he who does not believe God has made him a liar, because he has not believed in the testimony which God has borne concerning his Son.", ["If we say we have not sinned, we make him a liar.", "He who believes on the Son has eternal life and does not come into judgment.", "He who receives his testimony has sealed that God is true."]),
        gk_en("h48_3", "Exercise 5(b).4–5", "Καὶ αὕτη ἐστὶν ἡ μαρτυρία, ὅτι ζωὴν αἰώνιον ἔδωκεν ὁ θεὸς ἡμῖν, καὶ αὕτη ἡ ζωὴ ἐν τῷ υἱῷ αὐτοῦ ἐστίν. ὁ ἔχων τὸν υἱὸν ἔχει τὴν ζωήν· ὁ μὴ ἔχων τὸν υἱὸν τοῦ θεοῦ τὴν ζωὴν οὐκ ἔχει.", "And this is the testimony, that God gave us eternal life, and this life is in his Son. He who has the Son has life; he who does not have the Son of God does not have life.", ["In him was life, and the life was the light of men.", "This is eternal life, that they may know thee and Jesus Christ.", "Every one who confesses the Son has the Father also."]),
        gk_en("h48_4", "Exercise 5(b).6", "Ταῦτα ἔγραψα ὑμῖν ἵνα εἰδῆτε ὅτι ζωὴν ἔχετε αἰώνιον, τοῖς πιστεύουσιν εἰς τὸ ὄνομα τοῦ υἱοῦ τοῦ θεοῦ.", "These things I wrote to you who believe on the name of the Son of God, that ye may know that ye have eternal life.", ["These things are written that ye may believe that Jesus is the Christ.", "These things I have spoken to you that your joy may be fulfilled.", "I wrote to you because ye know the truth."]),
        gk_en("h48_5", "Exercise 5(b).7–8", "Καὶ αὕτη ἐστὶν ἡ παρρησία ἣν ἔχομεν πρὸς αὐτόν, ὅτι ἐάν τι αἰτώμεθα κατὰ τὸ θέλημα αὐτοῦ ἀκούει ἡμῶν· καὶ ἐὰν οἴδαμεν ὅτι ἀκούει ἡμῶν ὃ ἐὰν αἰτώμεθα, οἴδαμεν ὅτι ἔχομεν τὰ αἰτήματα ἃ ᾐτήκαμεν ἀπʼ αὐτοῦ.", "And this is the boldness which we have toward him, that if we ask anything according to his will, he hears us; and if we know that he hears us in whatever we ask, we know that we have the requests which we have asked from him.", ["Whatever ye ask in my name, that will I do.", "We know that God hears whoever does his will.", "If we keep his commandments, we receive whatever we ask."]),
        en_gk("h48_6", "Exercise 6.1", "The soldier placed crowns of thorns upon their heads.", ["ὁ", "στρατιώτης", "ἐπέθηκεν", "στεφάνους", "ἐξ", "ἀκανθῶν", "ἐπὶ", "τὰς", "κεφαλὰς", "αὐτῶν"], clauses=[[["ὁ", "στρατιώτης"], ["ἐπέθηκεν"], ["στεφάνους", "ἐξ", "ἀκανθῶν"], ["ἐπὶ", "τὰς", "κεφαλὰς", "αὐτῶν"]]]),
        en_gk("h48_7", "Exercise 6.2", "They clothed them with purple garments.", ["περιέβαλον", "αὐτοὺς", "ἱμάτια", "πορφυρᾶ"], clauses=[[["περιέβαλον"], ["αὐτοὺς"], ["ἱμάτια", "πορφυρᾶ"]]]),
        en_gk("h48_8", "Exercise 6.3", "I am not able to find any fault in this man.", ["οὐ", "δύναμαι", "εὑρεῖν", "οὐδεμίαν", "αἰτίαν", "ἐν", "τούτῳ", "τῷ", "ἀνθρώπῳ"], clauses=[[["οὐ", "δύναμαι"], ["εὑρεῖν"], ["οὐδεμίαν", "αἰτίαν"], ["ἐν", "τούτῳ", "τῷ", "ἀνθρώπῳ"]]]),
        en_gk("h48_9", "Exercise 6.4", "The chief priests of the Jews wished to crucify the Saviour of the world.", ["οἱ", "ἀρχιερεῖς", "τῶν", "Ἰουδαίων", "ἤθελον", "σταυρῶσαι", "τὸν", "σωτῆρα", "τοῦ", "κόσμου"], clauses=[[["οἱ", "ἀρχιερεῖς", "τῶν", "Ἰουδαίων"], ["ἤθελον"], ["σταυρῶσαι"], ["τὸν", "σωτῆρα", "τοῦ", "κόσμου"]]]),
        en_gk("h48_10", "Exercise 6.5", "Jesus himself bore his cross unto the place where they were about to crucify him.", ["αὐτὸς", "ὁ", "Ἰησοῦς", "ἐβάστασεν", "τὸν", "σταυρὸν", "αὐτοῦ", "εἰς", "τὸν", "τόπον", "ὅπου", "ἔμελλον", "σταυροῦν", "αὐτόν"], clauses=[[["αὐτὸς", "ὁ", "Ἰησοῦς"], ["ἐβάστασεν"], ["τὸν", "σταυρὸν", "αὐτοῦ"], ["εἰς", "τὸν", "τόπον"]], [["ὅπου"], ["ἔμελλον"], ["σταυροῦν"], ["αὐτόν"]]]),
        en_gk("h48_11", "Exercise 6.6", "Do not write, The King of the Jews, but write, The King of all men, and the Lord of heaven and earth.", ["μὴ", "γράφε,", "ὁ", "βασιλεὺς", "τῶν", "Ἰουδαίων,", "ἀλλὰ", "γράφε,", "ὁ", "βασιλεὺς", "πάντων", "τῶν", "ἀνθρώπων,", "καὶ", "ὁ", "κύριος", "τοῦ", "οὐρανοῦ", "καὶ", "τῆς", "γῆς"], clauses=[[["μὴ", "γράφε,"]], [["ὁ", "βασιλεὺς", "τῶν", "Ἰουδαίων,"]], [["ἀλλὰ"]], [["γράφε,"]], [["ὁ", "βασιλεὺς", "πάντων", "τῶν", "ἀνθρώπων,", "καὶ", "ὁ", "κύριος", "τοῦ", "οὐρανοῦ", "καὶ", "τῆς", "γῆς"]]]),
    ],
    "49": [
        gk_en("h49_1", "Exercise 5(b).1", "Ἐάν τις ἴδῃ τὸν ἀδελφὸν αὐτοῦ ἁμαρτάνοντα ἁμαρτίαν μὴ πρὸς θάνατον, αἰτήσει, καὶ δώσει αὐτῷ ζωήν, τοῖς ἁμαρτάνουσιν μὴ πρὸς θάνατον.", "If anyone sees his brother committing a sin not unto death, he shall ask, and [God] will give him life—to those who sin not unto death.", ["If anyone confesses his sins, God forgives him and cleanses him.", "Every one who hates his brother abides in death.", "If anyone keeps my word, he shall never see death."]),
        gk_en("h49_2", "Exercise 5(b).4", "Οἴδαμεν ὅτι πᾶς ὁ γεγεννημένος ἐκ τοῦ θεοῦ οὐχ ἁμαρτάνει, ἀλλʼ ὁ γεννηθεὶς ἐκ τοῦ θεοῦ τηρεῖ αὐτόν, καὶ ὁ πονηρὸς οὐχ ἅπτεται αὐτοῦ.", "We know that every one who has been born of God does not sin, but he who was born of God keeps him, and the evil one does not touch him.", ["We know that we have passed from death into life.", "I pray not that thou take them out of the world, but keep them from the evil one.", "Every one who practices righteousness has been born of him."]),
        gk_en("h49_3", "Exercise 5(b).5", "Οἴδαμεν ὅτι ἐκ τοῦ θεοῦ ἐσμέν, καὶ ὁ κόσμος ὅλος ἐν τῷ πονηρῷ κεῖται.", "We know that we are of God, and the whole world lies in the evil one.", ["We know that the Son of God has come into the world.", "The world does not know us, because it did not know him.", "Ye are of God, and ye have conquered the world."]),
        gk_en("h49_4", "Exercise 5(b).6–8", "Οἴδαμεν δὲ ὅτι ὁ υἱὸς τοῦ θεοῦ ἥκει, καὶ δέδωκεν ἡμῖν διάνοιαν ἵνα γινώσκομεν τὸν ἀληθινόν· καὶ ἐσμὲν ἐν τῷ ἀληθινῷ, ἐν τῷ υἱῷ αὐτοῦ Ἰησοῦ Χριστῷ. οὗτός ἐστιν ὁ ἀληθινὸς θεὸς καὶ ζωὴ αἰώνιος.", "And we know that the Son of God has come, and has given us understanding so that we know him who is true; and we are in him who is true, in his Son Jesus Christ. This is the true God and eternal life.", ["We know that thou art a teacher come from God.", "This is eternal life, that they know thee, the only true God.", "The true light has come into the world to give life to men."]),
        gk_en("h49_5", "Exercise 5(b).9", "Τεκνία, φυλάξατε ἑαυτὰ ἀπὸ τῶν εἰδώλων.", "Little children, guard yourselves from idols.", ["Little children, abide in him and keep his commandments.", "Little children, let us love one another in deed and truth.", "Little children, do not love the world nor the things in it."]),
        en_gk("h49_6", "Exercise 6.1", "After this he manifested himself also to the other disciples.", ["μετὰ", "ταῦτα", "ἐφανέρωσεν", "ἑαυτὸν", "καὶ", "τοῖς", "ἄλλοις", "μαθηταῖς"], clauses=[[["μετὰ", "ταῦτα"], ["ἐφανέρωσεν"], ["ἑαυτὸν"], ["καὶ", "τοῖς", "ἄλλοις", "μαθηταῖς"]]]),
        en_gk("h49_7", "Exercise 6.2", "The disciples did not know Jesus.", ["οἱ", "μαθηταὶ", "οὐκ", "ᾔδεισαν", "τὸν", "Ἰησοῦν"], clauses=[[["οἱ", "μαθηταὶ"], ["οὐκ", "ᾔδεισαν"], ["τὸν", "Ἰησοῦν"]]]),
        en_gk("h49_8", "Exercise 6.3", "Peter drew the net unto the land.", ["Πέτρος", "εἵλκυσεν", "τὸ", "δίκτυον", "εἰς", "τὴν", "γῆν"], clauses=[[["Πέτρος"], ["εἵλκυσεν"], ["τὸ", "δίκτυον"], ["εἰς", "τὴν", "γῆν"]]]),
        en_gk("h49_9", "Exercise 6.4", "Lovest thou thy friend?", ["ἀγαπᾷς", "τὸν", "φίλον", "σου;"], clauses=[[["ἀγαπᾷς"], ["τὸν", "φίλον", "σου;"]]]),
        en_gk("h49_10", "Exercise 6.5", "I know that thou lovest thy father and mother.", ["οἶδα", "ὅτι", "ἀγαπᾷς", "τὸν", "πατέρα", "καὶ", "τὴν", "μητέρα", "σου"], clauses=[[["οἶδα"]], [["ὅτι"]], [["ἀγαπᾷς"], ["τὸν", "πατέρα", "καὶ", "τὴν", "μητέρα", "σου"]]]),
        en_gk("h49_11", "Exercise 6.6", "John wrote this book.", ["Ἰωάννης", "ἔγραψεν", "τοῦτο", "τὸ", "βιβλίον"], clauses=[[["Ἰωάννης"], ["ἔγραψεν"], ["τοῦτο", "τὸ", "βιβλίον"]]]),
        en_gk("h49_12", "Exercise 6.7", "He did not write all the things which Jesus did.", ["οὐκ", "ἔγραψεν", "πάντα", "ἃ", "ἐποίησεν", "ὁ", "Ἰησοῦς"], clauses=[[["οὐκ", "ἔγραψεν"], ["πάντα"]], [["ἃ"], ["ἐποίησεν"], ["ὁ", "Ἰησοῦς"]]]),
        en_gk("h49_13", "Exercise 6.8", "The witness, which he witnessed, is true.", ["ἡ", "μαρτυρία,", "ἣν", "ἐμαρτύρησεν,", "ἀληθής", "ἐστιν"], clauses=[[["ἡ", "μαρτυρία,"]], [["ἣν", "ἐμαρτύρησεν,"]], [["ἀληθής"], ["ἐστιν"]]]),
    ],
    "50": [
        gk_en("h50_1", "Final Review (1 John 3:1)", "Ἴδετε ποταπὴν ἀγάπην δέδωκεν ἡμῖν ὁ πατὴρ ἵνα τέκνα θεοῦ κληθῶμεν, καὶ ἐσμέν.", "See what kind of love the Father has given us, that we should be called children of God; and so we are.", ["God so loved the world that he gave his only-begotten Son.", "By this we know love, that he laid down his life for us.", "Every one who loves has been born of God."]),
        gk_en("h50_2", "Final Review (1 John 4:16)", "Ὁ θεὸς ἀγάπη ἐστίν, καὶ ὁ μένων ἐν τῇ ἀγάπῃ ἐν τῷ θεῷ μένει καὶ ὁ θεὸς ἐν αὐτῷ μένει.", "God is love, and he who abides in love abides in God, and God abides in him.", ["God is light, and in him there is no darkness at all.", "He who keeps his commandments abides in him.", "If we love one another, God abides in us."]),
        gk_en("h50_3", "Final Review (1 John 5:4)", "Καὶ αὕτη ἐστὶν ἡ νίκη ἡ νικήσασα τὸν κόσμον, ἡ πίστις ἡμῶν.", "And this is the victory that has conquered the world, our faith.", ["Take courage, for I have conquered the world.", "This is the testimony, that God gave us eternal life.", "This is the promise which he promised us, eternal life."]),
        gk_en("h50_4", "Final Review (1 John 5:12)", "Ὁ ἔχων τὸν υἱὸν ἔχει τὴν ζωήν· ὁ μὴ ἔχων τὸν υἱὸν τοῦ θεοῦ τὴν ζωὴν οὐκ ἔχει.", "He who has the Son has life; he who does not have the Son of God does not have life.", ["Every one who denies the Son does not have the Father either.", "He who believes on the Son has eternal life.", "In him was life, and the life was the light of men."]),
        gk_en("h50_5", "Final Review (John 20:31)", "Ταῦτα δὲ γέγραπται ἵνα πιστεύητε ὅτι Ἰησοῦς ἐστιν ὁ Χριστὸς ὁ υἱὸς τοῦ θεοῦ, καὶ ἵνα πιστεύοντες ζωὴν ἔχητε ἐν τῷ ὀνόματι αὐτοῦ.", "But these things are written that ye may believe that Jesus is the Christ, the Son of God, and that believing ye may have life in his name.", ["These things I wrote to you that ye may know that ye have eternal life.", "There are many other signs which Jesus did that are not written in this book.", "We know that his testimony is true."]),
        en_gk("h50_6", "Final Review (L41)", "You and I will go into the city.", ["σὺ", "καὶ", "ἐγὼ", "πορευσόμεθα", "εἰς", "τὴν", "πόλιν"], clauses=[[["σὺ", "καὶ", "ἐγὼ"], ["πορευσόμεθα"], ["εἰς", "τὴν", "πόλιν"]]]),
        en_gk("h50_7", "Final Review (L42)", "Come and see where they have laid him.", ["ἔρχου", "καὶ", "ἴδε", "ποῦ", "τεθείκασιν", "αὐτόν"], clauses=[[["ἔρχου"]], [["καὶ"]], [["ἴδε"]], [["ποῦ"], ["τεθείκασιν"], ["αὐτόν"]]]),
        en_gk("h50_8", "Final Review (L43)", "Walk in the light in order that you may become sons of light.", ["περιπατεῖτε", "ἐν", "τῷ", "φωτὶ", "ἵνα", "υἱοὶ", "φωτὸς", "γένησθε"], clauses=[[["περιπατεῖτε"], ["ἐν", "τῷ", "φωτὶ"]], [["ἵνα"]], [["υἱοὶ", "φωτὸς"], ["γένησθε"]]]),
        en_gk("h50_9", "Final Review (L44)", "He gave us a new commandment, that we should love one another.", ["ἐντολὴν", "καινὴν", "ἔδωκεν", "ἡμῖν,", "ἵνα", "ἀγαπῶμεν", "ἀλλήλους"], clauses=[[["ἐντολὴν", "καινὴν"], ["ἔδωκεν"], ["ἡμῖν,"]], [["ἵνα"]], [["ἀγαπῶμεν"], ["ἀλλήλους"]]]),
        en_gk("h50_10", "Final Review (L45)", "Let not your hearts be troubled.", ["μὴ", "ταρασσέσθω", "ὑμῶν", "ἡ", "καρδία"], clauses=[[["μὴ", "ταρασσέσθω"], ["ὑμῶν", "ἡ", "καρδία"]]]),
        en_gk("h50_11", "Final Review (L47)", "Art thou a king?", ["βασιλεὺς", "εἶ", "σύ;"], clauses=[[["βασιλεὺς"], ["εἶ"], ["σύ;"]]]),
        en_gk("h50_12", "Final Review (L49)", "The witness, which he witnessed, is true.", ["ἡ", "μαρτυρία,", "ἣν", "ἐμαρτύρησεν,", "ἀληθής", "ἐστιν"], clauses=[[["ἡ", "μαρτυρία,"]], [["ἣν", "ἐμαρτύρησεν,"]], [["ἀληθής"], ["ἐστιν"]]]),
    ],
}


def main():
    with open(UNIT_JSON, encoding="utf-8") as f:
        data = json.load(f)

    total_charts = total_words = total_rules = total_practice = total_clauses = 0

    for i in range(41, 51):
        lid = str(i)
        L = data["lessons"][lid]

        L["chartExtra"] = CHARTS[lid]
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

        c_cnt = len(L["chartExtra"])
        w_cnt = len(L["words"])
        r_cnt = len(L["rules"])
        p_cnt = len(L["practice"])
        cl_cnt = sum(1 for x in items if x.get("clauses"))
        total_charts += c_cnt
        total_words += w_cnt
        total_rules += r_cnt
        total_practice += p_cnt
        total_clauses += cl_cnt
        print(f"Lesson {i:2d}: {c_cnt} chart, {w_cnt:2d} words, {r_cnt} rules, {p_cnt:2d} exercises ({cl_cnt} flexible)")

    with open(UNIT_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(DATA_JS, "w", encoding="utf-8") as f:
        f.write("window.GALLICANTUS_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(f"\nTOTAL (Lessons 41–50): {total_charts} charts, {total_words} words, {total_rules} rules, {total_practice} exercises, {total_clauses} flexible.")


if __name__ == "__main__":
    main()
