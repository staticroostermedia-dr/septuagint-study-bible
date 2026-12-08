#!/usr/bin/env python3
"""Generate Batch 2 (Latin Lessons 11-20) pure Harper-style applied Latin exercises.

Outputs:
  build/tools/harper_latin_batches/batch_2.json
    mapping "11".."20" -> list of exercise dicts (IDs hl11_1..hl20_12).

Does NOT modify workbook/data/latin_unit1.json directly.
"""
import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "build", "tools", "harper_latin_batches")
OUT_PATH = os.path.join(OUT_DIR, "batch_2.json")

# Deterministic RNG for shuffling options and tiles reproducibly
RNG = random.Random(20261208)


def _shuffle_options(ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4, f"Options must be 4 unique strings: {opts}"
    RNG.shuffle(opts)
    return opts


def _shuffle_tiles(target):
    tiles = list(target)
    if len(tiles) > 1:
        for _ in range(20):
            RNG.shuffle(tiles)
            if tiles != target:
                break
        if tiles == target:
            tiles[0], tiles[-1] = tiles[-1], tiles[0]
    assert sorted(tiles) == sorted(target), f"Tile mismatch: {tiles} vs {target}"
    return tiles


def ch(lid, idx, ref, lat, prompt, ans, distractors, yes, no):
    opts = _shuffle_options(ans, distractors)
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


def ti(lid, idx, ref, english, prompt, target, yes, no):
    tiles = _shuffle_tiles(target)
    return {
        "id": f"hl{lid}_{idx}",
        "kind": "tiles",
        "ref": ref,
        "english": english,
        "prompt": prompt,
        "tiles": tiles,
        "target": list(target),
        "yes": yes,
        "no": no,
    }


def build_batch():
    batch = {
        # =====================================================================
        # LESSON 11 (John 1:20-22): deponent confiteor, Vulgate quia,
        # ut + pres. subj. (demus), 1st-decl. masc. propheta
        # =====================================================================
        "11": [
            ch(
                11, 1, "Applied Latin",
                "Sacerdos veritatem ___ et non negavit.",
                'Complete the Latin for "The priest confessed the truth and did not deny":',
                "confessus est",
                ["confessi sunt", "confitebatur", "confitebitur"],
                "Correct! Deponent confiteor, confiteri, confessus sum uses passive form confessus est with active meaning ('he confessed'), agreeing in masculine singular with sacerdos.",
                "Use the 3rd-person singular perfect of deponent confiteor: confessus est ('he confessed'). confessi sunt is plural, confitebatur is imperfect, and confitebitur is future.",
            ),
            ch(
                11, 2, "Applied Latin",
                "Quis es tu, ut responsum ___ his qui miserunt nos?",
                'Complete the Latin for "so that we may give an answer":',
                "demus",
                ["damus", "dabimus", "dedimus"],
                "Spot on! In a purpose clause after ut following a present main verb, 1st-conjugation do, dare shifts its vowel from -a- to -e- for the present subjunctive: demus ('that we may give').",
                "After ut ('so that'), Latin requires the present subjunctive demus — not present indicative damus, future dabimus, or perfect dedimus.",
            ),
            ch(
                11, 3, "Applied Latin",
                "Joannes erat propheta ___ qui testimonium perhibuit.",
                'Complete the Latin for "John was a true prophet who bore witness":',
                "verus",
                ["vera", "verum", "veri"],
                "Right! Although propheta ends in -a (1st declension), it is masculine, so its adjective takes masculine singular verus.",
                "Watch the gender of propheta: it is a 1st-declension masculine noun, so it requires masculine nominative singular verus, not feminine vera or neuter verum.",
            ),
            ch(
                11, 4, "Applied Latin",
                "Prophetae confessi sunt quia non erant Christus.",
                "Translate into English:",
                "The prophets confessed that they were not the Christ.",
                [
                    "The prophets were confessed because they were not the Christ.",
                    "The prophet confessed that he was not the Christ.",
                    "The prophets will confess that they are not the Christ.",
                ],
                "Yes! Plural prophetae + deponent perfect confessi sunt ('confessed', active meaning) + Vulgate quia ('that') introducing indirect speech.",
                "Check three things: prophetae is plural, confessi sunt is deponent (active meaning 'confessed', not passive), and Vulgate quia after a verb of saying means 'that'.",
            ),
            ch(
                11, 5, "Applied Latin",
                "Sacerdotes interrogant Levitam ut responsum eis det.",
                "Translate into English:",
                "The priests question the Levite so that he may give them an answer.",
                [
                    "The priests question the Levite so that they may give him an answer.",
                    "The Levite questions the priests so that they may give him an answer.",
                    "The priests questioned the Levite because he gave them an answer.",
                ],
                "Exact! Sacerdotes (nom. pl.) is the subject of interrogant, Levitam (acc. sg.) is the object, and ut ... eis det is a purpose clause with 3rd sg. present subjunctive det ('so that he may give them').",
                "Trace the endings: nominative plural sacerdotes questions accusative singular Levitam, and ut ... det ('so that he may give') is singular present subjunctive.",
            ),
            ti(
                11, 6, "Applied Latin",
                "“The true prophet confessed and did not deny.”",
                "Assemble the Latin sentence:",
                ["propheta", "verus", "confessus", "est", "et", "non", "negavit"],
                "Clean! propheta verus (1st-declension masculine + masculine adjective) pairs deponent perfect confessus est with active perfect negavit.",
                "Order: propheta verus confessus est et non negavit.",
            ),
            ti(
                11, 7, "Applied Latin",
                "“Therefore he answered that he was not the Christ.”",
                "Assemble the Latin sentence:",
                ["ergo", "respondit", "quia", "non", "erat", "Christus"],
                "Well done! Vulgate quia introduces indirect speech ('that') after respondit.",
                "Order: ergo respondit quia non erat Christus.",
            ),
            ti(
                11, 8, "Applied Latin",
                "“What do you say about yourself?”",
                "Assemble the Latin sentence:",
                ["quid", "dicis", "de", "teipso"],
                "Exact! de takes the ablative teipso ('about yourself').",
                "Order: quid dicis de teipso.",
            ),
            ti(
                11, 9, "Applied Latin",
                "“We question you so that we may give them an answer.”",
                "Assemble the Latin sentence:",
                ["interrogamus", "te", "ut", "responsum", "eis", "demus"],
                "Right! ut + present subjunctive demus expresses purpose, with dative plural eis ('to them').",
                "Order: interrogamus te ut responsum eis demus.",
            ),
        ],

        # =====================================================================
        # LESSON 12 (John 1:23-25): genitive present participle (vox clamantis),
        # plural imperative (-te: dirigite), pluperfect passive (missi fuerant)
        # =====================================================================
        "12": [
            ch(
                12, 1, "Applied Latin",
                "Erat vox ___ in deserto.",
                'Complete the Latin for "It was the voice of one crying out in the wilderness":',
                "clamantis",
                ["clamans", "clamantem", "clamantium"],
                "Correct! clamantis is the genitive singular of the present participle clamans, used substantively ('of one crying out').",
                "You need 'of one crying out' — the genitive singular present participle clamantis, not nominative clamans, accusative clamantem, or genitive plural clamantium.",
            ),
            ch(
                12, 2, "Applied Latin",
                "Propheta dicit hominibus: ___ viam Domini!",
                'Complete the command to a crowd ("Make straight the way of the Lord!"):',
                "Dirigite",
                ["Dirige", "Dirigitis", "Dirigunt"],
                "Yes! Plural commands end in -te: dirigite ('make straight!', 2nd-person plural imperative).",
                "Addressing multiple people (hominibus) calls for the plural imperative ending in -te: Dirigite (Dirige is singular; Dirigitis and Dirigunt are indicative).",
            ),
            ch(
                12, 3, "Applied Latin",
                "Sacerdotes qui ___ a Judaeis interrogaverunt Joannem.",
                'Complete the Latin for "The priests who had been sent by the Jews questioned John":',
                "missi fuerant",
                ["missi sunt", "missus fuerat", "miserunt"],
                "Spot on! Pluperfect passive missi fuerant ('had been sent') combines masculine plural participle missi with pluperfect fuerant.",
                "For 'had been sent' with plural subject sacerdotes, use pluperfect passive missi fuerant — not perfect passive missi sunt, singular missus fuerat, or active miserunt.",
            ),
            ch(
                12, 4, "Applied Latin",
                "Si tu non es propheta, quid ergo baptizas in deserto?",
                "Translate into English:",
                "If you are not a prophet, why then do you baptize in the wilderness?",
                [
                    "If you were not a prophet, why then did you baptize in the wilderness?",
                    "Because you are not a prophet, you do not baptize in the wilderness.",
                    "If you are not prophets, why then do you all baptize in the wilderness?",
                ],
                "Right! si ('if') + present singular es and baptizas ('are', 'do you baptize'), with quid ergo ('why then?').",
                "Check the conjunction and verb forms: si means 'if', and both es and baptizas are 2nd-person singular present indicative.",
            ),
            ch(
                12, 5, "Applied Latin",
                "Viri qui a Domino missi fuerant viam in deserto dirigunt.",
                "Translate into English:",
                "The men who had been sent by the Lord make straight the way in the wilderness.",
                [
                    "The men who sent the Lord make straight the way in the wilderness.",
                    "The men who have been sent by the Lord made straight the way in the wilderness.",
                    "The man who had been sent by the Lord makes straight the way in the wilderness.",
                ],
                "Exact! Plural viri with pluperfect passive missi fuerant ('had been sent') + ablative of agent a Domino, and present active dirigunt ('make straight').",
                "Watch voice and tense: missi fuerant is pluperfect passive ('had been sent', not active 'sent'), and dirigunt is 3rd-person plural present.",
            ),
            ti(
                12, 6, "Applied Latin",
                "“Make straight the way of the Lord in the wilderness.”",
                "Assemble the Latin sentence:",
                ["dirigite", "viam", "Domini", "in", "deserto"],
                "Clean! Plural imperative dirigite takes accusative object viam Domini and ablative in deserto.",
                "Order: dirigite viam Domini in deserto.",
            ),
            ti(
                12, 7, "Applied Latin",
                "“The voice of one crying out says this, just as the prophet said.”",
                "Assemble the Latin sentence:",
                ["vox", "clamantis", "hoc", "ait", "sicut", "dixit", "propheta"],
                "Nice! Genitive present participle clamantis modifies vox, and sicut ('just as') links to dixit propheta.",
                "Order: vox clamantis hoc ait sicut dixit propheta.",
            ),
            ti(
                12, 8, "Applied Latin",
                "“Those who had been sent were from the priests.”",
                "Assemble the Latin sentence:",
                ["qui", "missi", "fuerant", "erant", "ex", "sacerdotibus"],
                "Exact! Pluperfect passive missi fuerant + imperfect erant + ex with ablative plural sacerdotibus.",
                "Order: qui missi fuerant erant ex sacerdotibus.",
            ),
            ti(
                12, 9, "Applied Latin",
                "“Why do you baptize if you are not the Christ?”",
                "Assemble the Latin sentence:",
                ["quid", "baptizas", "si", "tu", "non", "es", "Christus"],
                "Spot on! quid ('why?') + baptizas + conditional si tu non es Christus.",
                "Order: quid baptizas si tu non es Christus.",
            ),
        ],

        # =====================================================================
        # LESSON 13 (John 1:26-28): partitive genitive (medius vestrum),
        # dignus ut + subjunctive (solvam), neuter plural haec + facta sunt
        # =====================================================================
        "13": [
            ch(
                13, 1, "Applied Latin",
                "Non sum dignus ut ___ corrigiam calceamenti ejus.",
                'Complete the Latin for "I am not worthy to loose the strap of his sandal":',
                "solvam",
                ["solvo", "solvi", "solvet"],
                "Correct! In Vulgate Latin, dignus takes ut + present subjunctive: 3rd-conjugation solvo changes to -a- in the present subjunctive (solvam).",
                "After dignus ut, use the 1st-person singular present subjunctive solvam — not present indicative solvo, perfect solvi, or 3rd-person future solvet.",
            ),
            ch(
                13, 2, "Applied Latin",
                "___ in deserto trans aquam facta sunt.",
                'Complete the Latin for "These things were done in the wilderness across the water":',
                "Haec",
                ["Hoc", "Hic", "Hunc"],
                "Yes! Neuter nominative plural haec ('these things') agrees with neuter plural passive facta sunt.",
                "facta sunt is neuter plural, so its subject must be neuter nominative plural Haec ('these things'), not singular Hoc, masculine Hic, or accusative Hunc.",
            ),
            ch(
                13, 3, "Applied Latin",
                "Propheta medius ___ stetit, quem vos nescitis.",
                'Complete the Latin for "A prophet has stood in the midst of you":',
                "vestrum",
                ["vos", "vobis", "vestris"],
                "Spot on! vestrum is the partitive genitive plural of vos ('of you'), used with medius ('in the midst of you').",
                "With medius ('in the midst of'), Latin uses the partitive genitive plural vestrum ('of you'), not nominative/accusative vos or dative/ablative vobis.",
            ),
            ch(
                13, 4, "Applied Latin",
                "Non sumus digni ut solvamus corrigiam calceamenti Domini.",
                "Translate into English:",
                "We are not worthy to loose the strap of the Lord's sandal.",
                [
                    "I am not worthy to loose the strap of the Lord's sandal.",
                    "We were not worthy because we loosed the strap of the Lord's sandal.",
                    "We are not worthy to loose the straps of the Lord's sandals.",
                ],
                "Right! 1st-person plural sumus digni + ut solvamus (present subjunctive) + singular corrigiam calceamenti.",
                "Check number and mood: sumus digni and solvamus are 1st-person plural ('we'), ut + subjunctive expresses 'to loose', and corrigiam calceamenti is singular.",
            ),
            ch(
                13, 5, "Applied Latin",
                "Haec facta sunt ubi erat propheta in aqua baptizans.",
                "Translate into English:",
                "These things were done where the prophet was baptizing in water.",
                [
                    "This thing was done where the prophet was baptizing in water.",
                    "These things are done where the prophet will baptize in water.",
                    "These things were done where the prophets were baptizing in water.",
                ],
                "Exact! Neuter plural Haec facta sunt ('these things were done') + ubi ('where') + singular propheta with imperfect erat ... baptizans ('was baptizing').",
                "Check number and tense: Haec facta sunt is neuter plural perfect passive ('these things were done'), and erat propheta baptizans is singular past progressive.",
            ),
            ti(
                13, 6, "Applied Latin",
                "“One whom you do not know has stood in the midst of you.”",
                "Assemble the Latin sentence:",
                ["medius", "vestrum", "stetit", "quem", "vos", "nescitis"],
                "Clean! Partitive genitive vestrum follows medius, and accusative relative quem is the object of nescitis.",
                "Order: medius vestrum stetit quem vos nescitis.",
            ),
            ti(
                13, 7, "Applied Latin",
                "“I am not worthy to loose his sandal.”",
                "Assemble the Latin sentence:",
                ["non", "sum", "dignus", "ut", "solvam", "calceamentum", "ejus"],
                "Exact! dignus ut + 1st sg. present subjunctive solvam.",
                "Order: non sum dignus ut solvam calceamentum ejus.",
            ),
            ti(
                13, 8, "Applied Latin",
                "“These things were done across the water.”",
                "Assemble the Latin sentence:",
                ["haec", "trans", "aquam", "facta", "sunt"],
                "Yes! Neuter plural haec agrees with facta sunt, and trans takes the accusative aquam.",
                "Order: haec trans aquam facta sunt.",
            ),
            ti(
                13, 9, "Applied Latin",
                "“He stood where John was baptizing in water.”",
                "Assemble the Latin sentence:",
                ["stetit", "ubi", "erat", "Joannes", "in", "aqua", "baptizans"],
                "Well done! stetit (perfect of sto) + ubi erat Joannes in aqua baptizans (periphrastic imperfect with present participle).",
                "Order: stetit ubi erat Joannes in aqua baptizans.",
            ),
        ],

        # =====================================================================
        # LESSON 14 (John 1:29-31): ablative of time when (Altera die),
        # imperfect active -ba- (nesciebam), passive -tur (ut manifestetur)
        # =====================================================================
        "14": [
            ch(
                14, 1, "Applied Latin",
                "Altera ___ vidit Joannes agnum Dei.",
                'Complete the Latin for "On the next day John saw the Lamb of God":',
                "die",
                ["dies", "diem", "dierum"],
                "Correct! Latin expresses time when with the bare ablative (no preposition): 5th-declension ablative singular altera die ('on the next day').",
                "Time when ('on the next day') uses the ablative of time without a preposition: 5th-declension ablative singular die (agreeing with altera).",
            ),
            ch(
                14, 2, "Applied Latin",
                "Ego eum ___, sed propterea veni in aqua baptizans.",
                'Complete the Latin for "I did not know him":',
                "nesciebam",
                ["nescio", "nesciam", "nesciebant"],
                "Spot on! The -ba- tense sign marks the imperfect active: nesciebam ('I did not know', 1st-person singular).",
                "Look for the 1st-person singular imperfect with -ba-: nesciebam (nescio is present, nesciam is future/subjunctive, nesciebant is 3rd-person plural).",
            ),
            ch(
                14, 3, "Applied Latin",
                "Propterea veni, ut Filius Dei in mundo ___.",
                'Complete the Latin for "so that the Son of God may be revealed in the world":',
                "manifestetur",
                ["manifestat", "manifestet", "manifestantur"],
                "Yes! Passive ending -tur with subjunctive -e- gives 3rd-person singular present subjunctive passive manifestetur ('may be revealed').",
                "After ut, you need singular passive subjunctive manifestetur ('may be revealed'), not active indicative manifestat, active subjunctive manifestet, or plural manifestantur.",
            ),
            ch(
                14, 4, "Applied Latin",
                "Altera die homines nesciebant virum qui peccatum mundi tollit.",
                "Translate into English:",
                "On the next day the men did not know the man who takes away the sin of the world.",
                [
                    "On the next day the men do not know the man who took away the sin of the world.",
                    "On the next day the man did not know the men who take away the sin of the world.",
                    "On the next day the men did not know the man whose sin takes away the world.",
                ],
                "Right! Ablative of time altera die + plural subject homines with imperfect nesciebant ('did not know') + singular object virum qui ... tollit ('who takes away').",
                "Check subject/object number and tenses: plural homines is the subject of imperfect nesciebant, while singular virum is the object described by present tollit.",
            ),
            ch(
                14, 5, "Applied Latin",
                "Propterea testimonium perhibeo, ut veritas Dei hominibus manifestetur.",
                "Translate into English:",
                "Therefore I bear witness, so that the truth of God may be revealed to men.",
                [
                    "Therefore I bear witness, so that the truth of God may reveal men.",
                    "Therefore we bear witness, so that the truth of God may be revealed to men.",
                    "Therefore I bore witness, because the truth of God was revealed to men.",
                ],
                "Exact! 1st sg. present perhibeo ('I bear') + purpose clause ut ... manifestetur (passive -tur: 'may be revealed') + dative plural hominibus ('to men').",
                "Watch the passive ending -tur in manifestetur ('may be revealed', not active 'may reveal') and 1st-person singular present perhibeo.",
            ),
            ti(
                14, 6, "Applied Latin",
                "“On the next day John saw Jesus coming.”",
                "Assemble the Latin sentence:",
                ["altera", "die", "vidit", "Joannes", "Jesum", "venientem"],
                "Clean! Ablative of time altera die + accusative Jesum with agreeing present participle venientem.",
                "Order: altera die vidit Joannes Jesum venientem.",
            ),
            ti(
                14, 7, "Applied Latin",
                "“Behold the Lamb of God who takes away the sin of the world.”",
                "Assemble the Latin sentence:",
                ["ecce", "agnus", "Dei", "qui", "tollit", "peccatum", "mundi"],
                "Well done! ecce + nominative agnus Dei + relative clause qui tollit peccatum mundi.",
                "Order: ecce agnus Dei qui tollit peccatum mundi.",
            ),
            ti(
                14, 8, "Applied Latin",
                "“I did not know him, because he was before me.”",
                "Assemble the Latin sentence:",
                ["ego", "nesciebam", "eum", "quia", "prior", "me", "erat"],
                "Exact! Imperfect nesciebam (-ba-) + quia + comparative prior with ablative of comparison me.",
                "Order: ego nesciebam eum quia prior me erat.",
            ),
            ti(
                14, 9, "Applied Latin",
                "“Therefore he came, so that the light may be revealed.”",
                "Assemble the Latin sentence:",
                ["propterea", "venit", "ut", "lux", "manifestetur"],
                "Spot on! propterea ('therefore') + ut + present subjunctive passive manifestetur.",
                "Order: propterea venit ut lux manifestetur.",
            ),
        ],

        # =====================================================================
        # LESSON 15 (John 1:32-34): accusative + participle after verbs of seeing,
        # 4th declension (Spiritus / in Spiritu Sancto), future perfect (videris),
        # infinitive of purpose (misit me baptizare)
        # =====================================================================
        "15": [
            ch(
                15, 1, "Applied Latin",
                "Vidimus Spiritum Sanctum ___ de caelo.",
                'Complete the Latin for "We saw the Holy Spirit descending from heaven":',
                "descendentem",
                ["descendens", "descendentes", "descendentis"],
                "Correct! After a verb of seeing (vidimus), the participle agrees with the accusative singular object Spiritum: descendentem.",
                "Spiritum is accusative singular, so the agreeing present participle must also be accusative singular: descendentem (not nominative descendens, plural descendentes, or genitive descendentis).",
            ),
            ch(
                15, 2, "Applied Latin",
                "Hic est Filius Dei qui baptizat in ___ Sancto.",
                'Complete the Latin for "who baptizes in the Holy Spirit":',
                "Spiritu",
                ["Spiritus", "Spiritum", "Spiritui"],
                "Yes! Spiritus, -us is 4th declension, so its ablative singular after in ('in') ends in -u: in Spiritu Sancto.",
                "After in ('in'), 4th-declension Spiritus takes the ablative singular ending -u: Spiritu (paired with 2nd-declension ablative Sancto).",
            ),
            ch(
                15, 3, "Applied Latin",
                "Super quem ___ columbam manentem, ipse est Dominus.",
                'Complete the Latin for "Upon whom you shall have seen the dove remaining":',
                "videris",
                ["vidisti", "vides", "vidit"],
                "Spot on! videris is the 2nd-person singular future perfect of video ('you shall have seen').",
                "For 'you shall have seen', use the future perfect videris — not perfect vidisti ('you saw'), present vides ('you see'), or 3rd-person vidit ('he saw').",
            ),
            ch(
                15, 4, "Applied Latin",
                "Pater misit me baptizare homines in aqua et testimonium perhibere.",
                "Translate into English:",
                "The Father sent me to baptize men in water and to bear witness.",
                [
                    "The Father sends me because I baptize men in water and bear witness.",
                    "I sent the Father to baptize men in water and to bear witness.",
                    "The Father sent us to baptize a man in water and to bear witness.",
                ],
                "Right! Perfect misit ('sent') takes Vulgate infinitives of purpose baptizare ('to baptize') and perhibere ('to bear').",
                "Notice the Vulgate infinitive of purpose after a verb of sending (misit me baptizare ... et perhibere = 'sent me to baptize ... and to bear'), with singular me and plural homines.",
            ),
            ch(
                15, 5, "Applied Latin",
                "Vidimus columbam de caelo descendentem et super prophetam manentem.",
                "Translate into English:",
                "We saw a dove descending from heaven and remaining upon the prophet.",
                [
                    "I saw a dove descending from heaven and remaining upon the prophet.",
                    "We saw doves descending from heaven and remaining upon the prophet.",
                    "We see a dove descending from heaven and remaining upon the prophets.",
                ],
                "Exact! 1st-person plural perfect Vidimus ('we saw') + accusative singular columbam with two agreeing participles descendentem and manentem, plus singular prophetam.",
                "Check person, tense, and number: Vidimus is 1st-person plural perfect ('we saw'), while columbam and prophetam are both singular.",
            ),
            ti(
                15, 6, "Applied Latin",
                "“I saw the Spirit descending from heaven like a dove.”",
                "Assemble the Latin sentence:",
                ["vidi", "Spiritum", "descendentem", "de", "caelo", "quasi", "columbam"],
                "Clean! Accusative Spiritum + agreeing participle descendentem + de caelo ('from heaven') + quasi columbam ('like a dove').",
                "Order: vidi Spiritum descendentem de caelo quasi columbam.",
            ),
            ti(
                15, 7, "Applied Latin",
                "“He baptizes in the Holy Spirit.”",
                "Assemble the Latin sentence:",
                ["ipse", "baptizat", "in", "Spiritu", "Sancto"],
                "Exact! 4th-declension ablative Spiritu pairs with 2nd-declension ablative Sancto.",
                "Order: ipse baptizat in Spiritu Sancto.",
            ),
            ti(
                15, 8, "Applied Latin",
                "“He who sent me to baptize said this to me.”",
                "Assemble the Latin sentence:",
                ["qui", "misit", "me", "baptizare", "hoc", "mihi", "dixit"],
                "Yes! Vulgate infinitive of purpose baptizare follows misit me, and dative mihi is the indirect object of dixit.",
                "Order: qui misit me baptizare hoc mihi dixit.",
            ),
            ti(
                15, 9, "Applied Latin",
                "“The Holy Spirit remained upon the Son of God.”",
                "Assemble the Latin sentence:",
                ["Spiritus", "Sanctus", "mansit", "super", "Filium", "Dei"],
                "Well done! Perfect mansit (from maneo) + super with accusative Filium Dei.",
                "Order: Spiritus Sanctus mansit super Filium Dei.",
            ),
        ],

        # =====================================================================
        # LESSON 16 (John 1:35-38): historical present (dicit), syncopated
        # perfect (audierunt), deponent participles (loquentem, secuti sunt)
        # vs. true passive (dicitur)
        # =====================================================================
        "16": [
            ch(
                16, 1, "Applied Latin",
                "Duo discipuli Jesum ___ et secuti sunt eum.",
                'Complete the Latin for "The two disciples heard Jesus and followed him":',
                "audierunt",
                ["audiunt", "audivit", "audiebant"],
                "Correct! audierunt is the syncopated 3rd-person plural perfect of audio (= audiverunt, 'they heard'), matching past secuti sunt.",
                "Match the plural past narrative: syncopated perfect audierunt ('they heard', short for audiverunt) — not present audiunt, singular audivit, or imperfect audiebant.",
            ),
            ch(
                16, 2, "Applied Latin",
                "Conversus autem Magister vidit duos discipulos ___ se.",
                'Complete the Latin for "the Teacher saw two disciples following him":',
                "sequentes",
                ["sequens", "sequentem", "secutus"],
                "Yes! Deponent sequor forms an active-meaning present participle sequens; agreeing with accusative plural duos discipulos, it is sequentes.",
                "duos discipulos is accusative plural, so the agreeing present participle must be accusative plural sequentes (not singular sequens, sequentem, or secutus).",
            ),
            ch(
                16, 3, "Applied Latin",
                "Audierunt prophetam de luce ___ in deserto.",
                'Complete the Latin for "They heard the prophet speaking about the light in the wilderness":',
                "loquentem",
                ["loquentes", "locutus est", "loquitur"],
                "Spot on! Accusative singular present participle loquentem (from deponent loquor) agrees with prophetam after audierunt.",
                "After audierunt + accusative singular prophetam, use the accusative singular present participle loquentem ('speaking'), not plural loquentes or finite verbs.",
            ),
            ch(
                16, 4, "Applied Latin",
                "Duo discipuli secuti sunt virum qui Magister dicitur.",
                "Translate into English:",
                "Two disciples followed the man who is called Teacher.",
                [
                    "Two disciples were followed by the man who is called Teacher.",
                    "Two disciples followed the man who calls the Teacher.",
                    "Two disciples follow the man who was called Teacher.",
                ],
                "Right! secuti sunt is deponent (passive form, active meaning: 'followed'), while dicitur (-tur) is a true passive ('is called').",
                "Distinguish deponent from true passive: secuti sunt (from sequor) is active in meaning ('followed'), whereas dicitur (from dico) is true passive ('is called').",
            ),
            ch(
                16, 5, "Applied Latin",
                "Iterum stabat Joannes et respiciens Jesum ambulantem dicit: Ecce Agnus Dei.",
                "Translate into English:",
                "Again John was standing, and looking at Jesus walking he says: Behold the Lamb of God.",
                [
                    "Again John stood, and walking toward Jesus he looked and said: Behold the Lamb of God.",
                    "Again Jesus was standing, and looking at John walking he says: Behold the Lamb of God.",
                    "Again John is standing, and looking at Jesus walking he will say: Behold the Lamb of God.",
                ],
                "Exact! Nominative respiciens agrees with subject Joannes, accusative ambulantem agrees with object Jesum, and dicit is the vivid historical present ('he says').",
                "Match each participle to its noun: nominative respiciens goes with Joannes, accusative ambulantem goes with Jesum, and stabat is imperfect while dicit is historical present.",
            ),
            ti(
                16, 6, "Applied Latin",
                "“The two disciples heard him speaking and followed Jesus.”",
                "Assemble the Latin sentence:",
                ["duo", "discipuli", "audierunt", "eum", "loquentem", "et", "secuti", "sunt", "Jesum"],
                "Clean! Syncopated perfect audierunt + accusative participle loquentem + deponent perfect secuti sunt.",
                "Order: duo discipuli audierunt eum loquentem et secuti sunt Jesum.",
            ),
            ti(
                16, 7, "Applied Latin",
                "“The Teacher turned around and says to them: What do you seek?”",
                "Assemble the Latin sentence:",
                ["conversus", "Magister", "dicit", "eis", "quid", "quaeritis"],
                "Well done! Participle conversus agrees with Magister, historical present dicit takes dative eis, and quaeritis is 2nd-person plural.",
                "Order: conversus Magister dicit eis quid quaeritis.",
            ),
            ti(
                16, 8, "Applied Latin",
                "“The disciples say to the Teacher: Where do you dwell?”",
                "Assemble the Latin sentence:",
                ["discipuli", "dicunt", "Magistro", "ubi", "habitas"],
                "Exact! Dative singular Magistro ('to the Teacher') + direct question ubi habitas.",
                "Order: discipuli dicunt Magistro ubi habitas.",
            ),
            ti(
                16, 9, "Applied Latin",
                "“Looking at the Teacher walking, they followed him.”",
                "Assemble the Latin sentence:",
                ["respicientes", "Magistrum", "ambulantem", "secuti", "sunt", "eum"],
                "Spot on! Nominative plural respicientes agrees with the subject ('they'), accusative ambulantem agrees with Magistrum, and deponent secuti sunt means 'they followed'.",
                "Order: respicientes Magistrum ambulantem secuti sunt eum.",
            ),
        ],

        # =====================================================================
        # LESSON 17 (John 1:39-41): indirect question with subjunctive
        # (viderunt ubi maneret), pluperfect active (audierant) & deponent
        # (secuti fuerant), plural imperatives (venite, videte), invenio
        # =====================================================================
        "17": [
            ch(
                17, 1, "Applied Latin",
                "Discipuli venerunt et viderunt ubi Magister ___.",
                'Complete the Latin for "The disciples came and saw where the Teacher was staying":',
                "maneret",
                ["manebat", "manet", "mansit"],
                "Correct! An indirect question ('where he was staying') after a past verb (viderunt) requires the imperfect subjunctive: maneret.",
                "In Latin, indirect questions take the subjunctive: after past viderunt, use imperfect subjunctive maneret (infinitive manere + -t), not indicative manebat, manet, or mansit.",
            ),
            ch(
                17, 2, "Applied Latin",
                "Dicit eis Magister: ___ et videte ubi habito.",
                'Complete the command to two disciples ("Come and see where I dwell!"):',
                "Venite",
                ["Veni", "Venitis", "Venerunt"],
                "Yes! Addressing more than one person (eis), Latin uses the plural imperative ending in -te: Venite ('Come!'), matching videte.",
                "Because the Teacher addresses multiple disciples (eis), use plural imperative Venite — not singular Veni, present indicative Venitis, or perfect Venerunt.",
            ),
            ch(
                17, 3, "Applied Latin",
                "Duo discipuli qui verba Joannis ___ secuti sunt Jesum.",
                'Complete the Latin for "The two disciples who had heard the words of John followed Jesus":',
                "audierant",
                ["audierunt", "audiunt", "audiverat"],
                "Spot on! Pluperfect active audierant (syncopated for audiverant, 'they had heard') marks the action completed before secuti sunt.",
                "For plural 'had heard', use 3rd-person plural pluperfect audierant — not perfect audierunt ('heard'), present audiunt ('hear'), or singular audiverat ('he had heard').",
            ),
            ch(
                17, 4, "Applied Latin",
                "Frater meus unus erat ex duobus qui Magistrum secuti fuerant.",
                "Translate into English:",
                "My brother was one of the two who had followed the Teacher.",
                [
                    "My brother was one of the two who had been followed by the Teacher.",
                    "My brother is one of the two who follow the Teacher.",
                    "My brothers were two of those who had followed the Teacher.",
                ],
                "Right! Pluperfect deponent secuti fuerant has active meaning ('had followed'), taking accusative direct object Magistrum.",
                "Remember that sequor is deponent: pluperfect secuti fuerant means 'had followed' (active), not 'had been followed', and Frater meus unus erat is singular past.",
            ),
            ch(
                17, 5, "Applied Latin",
                "Invenimus fratrem nostrum et diximus ei ubi Dominus maneret.",
                "Translate into English:",
                "We found our brother and told him where the Lord was staying.",
                [
                    "We find our brother and tell him where the Lord stays.",
                    "Our brother found us and told us where the Lord was staying.",
                    "We found our brother and told him where the Lord will stay.",
                ],
                "Exact! Perfect invenimus and diximus ('we found ... and told') introduce the indirect question ubi Dominus maneret (imperfect subjunctive: 'where the Lord was staying').",
                "Check the tenses and subject: diximus is unmistakably perfect ('we told'), so invenimus is also past ('we found'), and imperfect subjunctive maneret means 'was staying'.",
            ),
            ti(
                17, 6, "Applied Latin",
                "“They came and saw where the Teacher was staying.”",
                "Assemble the Latin sentence:",
                ["venerunt", "et", "viderunt", "ubi", "Magister", "maneret"],
                "Clean! Past viderunt governs the indirect question ubi Magister maneret (imperfect subjunctive).",
                "Order: venerunt et viderunt ubi Magister maneret.",
            ),
            ti(
                17, 7, "Applied Latin",
                "“They remained with him on that day.”",
                "Assemble the Latin sentence:",
                ["apud", "eum", "manserunt", "die", "illo"],
                "Well done! apud + accusative eum + perfect manserunt + ablative of time die illo.",
                "Order: apud eum manserunt die illo.",
            ),
            ti(
                17, 8, "Applied Latin",
                "“First he found his own brother and said: We have found the Messiah.”",
                "Assemble the Latin sentence:",
                ["primum", "invenit", "fratrem", "suum", "et", "dixit", "invenimus", "Messiam"],
                "Exact! Compound verb invenio (in + venio = 'find') appears in both 3rd sg. invenit and 1st pl. invenimus.",
                "Order: primum invenit fratrem suum et dixit invenimus Messiam.",
            ),
            ti(
                17, 9, "Applied Latin",
                "“It was the tenth hour, and they had heard John.”",
                "Assemble the Latin sentence:",
                ["hora", "erat", "decima", "et", "audierant", "Joannem"],
                "Spot on! Feminine decima agrees with hora, and syncopated pluperfect audierant means 'they had heard'.",
                "Order: hora erat decima et audierant Joannem.",
            ),
        ],

        # =====================================================================
        # LESSON 18 (John 1:42-45): future passive (vocaberis), deponent
        # singular imperative (-re: Sequere), complementary infinitive with
        # volo (voluit exire)
        # =====================================================================
        "18": [
            ch(
                18, 1, "Applied Latin",
                "Intuitus eum Magister dixit: Tu filius Dei ___.",
                'Complete the Latin for "You shall be called a son of God":',
                "vocaberis",
                ["vocabis", "vocaris", "vocatus es"],
                "Correct! 1st-conjugation future passive uses -b- + passive personal ending -eris: vocaberis ('you shall be called').",
                "For 'you shall be called' (future passive), use vocaberis — not future active vocabis ('you will call'), present passive vocaris ('you are called'), or perfect passive vocatus es ('you were called').",
            ),
            ch(
                18, 2, "Applied Latin",
                "Invenit Jesus discipulum et dicit ei: ___ me!",
                'Complete Jesus\'s command to ONE person ("Follow me!"):',
                "Sequere",
                ["Sequeris", "Secutus est", "Sequimini"],
                "Yes! Deponent singular imperatives end in -re (looking like an active infinitive): Sequere! ('Follow!').",
                "To command one person with deponent sequor, use the singular imperative Sequere (not indicative Sequeris, perfect Secutus est, or plural Sequimini).",
            ),
            ch(
                18, 3, "Applied Latin",
                "In crastinum voluit Jesus ___ in civitatem.",
                'Complete the Latin for "On the next day Jesus wanted to go forth into the city":',
                "exire",
                ["exiit", "exit", "exibit"],
                "Spot on! volo ('wish, want') takes a complementary present infinitive: voluit exire ('he wanted to go forth').",
                "After voluit ('he wanted'), Latin requires the complementary infinitive exire ('to go forth'), not a finite verb like exiit, exit, or exibit.",
            ),
            ch(
                18, 4, "Applied Latin",
                "Frater meus adduxit me ad Magistrum, et intuitus me dixit: Sequere me.",
                "Translate into English:",
                "My brother brought me to the Teacher, and gazing at me he said: Follow me.",
                [
                    "My brother brought me to the Teacher, and having been gazed at he said: Follow me.",
                    "My brother brought me to the Teacher, and gazing at me he said to follow him.",
                    "I brought my brother to the Teacher, and gazing at him he said: Follow me.",
                ],
                "Right! Both intueor (perfect participle intuitus = 'gazing at', active meaning) and sequor (singular imperative Sequere = 'Follow!', not an infinitive) are deponent.",
                "Watch the two deponents: intuitus is active in meaning ('gazing at', taking object me), and Sequere is the singular imperative ('Follow!'), not an infinitive.",
            ),
            ch(
                18, 5, "Applied Latin",
                "Invenimus illum de quo Moyses in lege et prophetae scripserunt.",
                "Translate into English:",
                "We have found him about whom Moses in the law and the prophets wrote.",
                [
                    "We have found him who wrote about Moses in the law and the prophets.",
                    "He has found us about whom Moses in the law and the prophets wrote.",
                    "We will find him about whom Moses in the law and the prophets write.",
                ],
                "Exact! de quo ('about whom') is ablative singular after de, while Moyses ... et prophetae are the nominative subjects of perfect scripserunt ('wrote').",
                "Check the relative pronoun and subjects: de quo means 'about whom', and Moyses et prophetae are the subjects of perfect scripserunt ('wrote').",
            ),
            ti(
                18, 6, "Applied Latin",
                "“You shall be called the brother of the prophet.”",
                "Assemble the Latin sentence:",
                ["tu", "vocaberis", "frater", "prophetae"],
                "Clean! Future passive vocaberis takes predicate nominative frater + genitive prophetae.",
                "Order: tu vocaberis frater prophetae.",
            ),
            ti(
                18, 7, "Applied Latin",
                "“On the next day he wanted to go forth from the city.”",
                "Assemble the Latin sentence:",
                ["in", "crastinum", "voluit", "exire", "ex", "civitate"],
                "Well done! in crastinum ('on the next day') + voluit + complementary infinitive exire + ex with 3rd-declension ablative civitate.",
                "Order: in crastinum voluit exire ex civitate.",
            ),
            ti(
                18, 8, "Applied Latin",
                "“He brought his brother to Jesus, and he says: Follow me.”",
                "Assemble the Latin sentence:",
                ["adduxit", "fratrem", "suum", "ad", "Jesum", "et", "dicit", "sequere", "me"],
                "Exact! adduxit ... ad Jesum + historical present dicit + deponent singular imperative sequere me.",
                "Order: adduxit fratrem suum ad Jesum et dicit sequere me.",
            ),
            ti(
                18, 9, "Applied Latin",
                "“Moses wrote about him in the law.”",
                "Assemble the Latin sentence:",
                ["Moyses", "scripsit", "de", "eo", "in", "lege"],
                "Spot on! Perfect scripsit + de eo ('about him') + in lege (3rd-declension ablative of lex).",
                "Order: Moyses scripsit de eo in lege.",
            ),
        ],

        # =====================================================================
        # LESSON 19 (John 1:46-51): singular vs. plural imperative (Veni et vide),
        # partitive genitive (aliquid boni), ablative of comparison (majus his),
        # cum + imperfect subjunctive (cum esses sub ficu)
        # =====================================================================
        "19": [
            ch(
                19, 1, "Applied Latin",
                "Dicit frater fratri suo: ___ et vide regem nostrum!",
                'Complete the command to ONE person ("Come and see our king!"):',
                "Veni",
                ["Venite", "Venis", "Venit"],
                "Correct! Speaking to one brother (fratri suo), Latin uses the singular imperative Veni ('Come!'), matching singular vide.",
                "For a command to a single person, use the singular imperative Veni (not plural Venite, present indicative Venis, or 3rd-person Venit).",
            ),
            ch(
                19, 2, "Applied Latin",
                "Cum ___ sub ficu, vidi te.",
                'Complete the Latin for "When you were under the fig tree, I saw you":',
                "esses",
                ["eras", "es", "fuisti"],
                "Yes! Circumstantial cum ('when') in past narrative takes the imperfect subjunctive: cum esses ('when you were').",
                "In past narrative, circumstantial cum requires the imperfect subjunctive esses — not imperfect indicative eras, present es, or perfect fuisti.",
            ),
            ch(
                19, 3, "Applied Latin",
                "A civitate illa potest aliquid ___ exire?",
                'Complete the Latin for "Can anything good come out from that city?":',
                "boni",
                ["bonum", "bonus", "bono"],
                "Spot on! aliquid boni ('anything good', literally 'something of good') uses the neuter partitive genitive singular boni.",
                "Latin pairs aliquid with the partitive genitive: aliquid boni ('something of good' = 'anything good'), not bonum, bonus, or bono.",
            ),
            ch(
                19, 4, "Applied Latin",
                "Quia credis, majus his videbis: caelum apertum et angelos Dei ascendentes.",
                "Translate into English:",
                "Because you believe, you will see greater things than these: heaven opened and the angels of God ascending.",
                [
                    "Because you believe, you all will see greater things than these: heaven opened and the angels of God ascending.",
                    "Because you believed, you saw greater things than these: heaven opened and the angels of God ascending.",
                    "Because you believe, you will see this great thing: heaven opening and the angels of God descending.",
                ],
                "Right! 2nd sg. present credis + 2nd sg. future videbis + comparative majus with ablative of comparison his ('greater than these') + perfect passive participle apertum ('opened') and present participle ascendentes ('ascending').",
                "Check person, tense, and comparison: videbis is 2nd-person singular future ('you will see'), majus his uses the ablative of comparison ('greater than these'), and ascendentes means 'ascending'.",
            ),
            ch(
                19, 5, "Applied Latin",
                "Priusquam me vocavit frater tuus, cum essem in civitate, unde me nosti?",
                "Translate into English:",
                "Before your brother called me, when I was in the city, how did you know me?",
                [
                    "Before I called your brother, when he was in the city, how did you know me?",
                    "After your brother called me, when I was in the city, how do you know him?",
                    "Before your brother calls me, when I am in the city, how will you know me?",
                ],
                "Exact! Nominative frater tuus is the subject of vocavit (with object me), cum essem is 1st sg. imperfect subjunctive ('when I was'), and syncopated perfect nosti (= novisti) means 'you know / knew'.",
                "Trace each subject: nominative frater tuus called accusative me, 1st-person singular cum essem means 'when I was', and priusquam means 'before'.",
            ),
            ti(
                19, 6, "Applied Latin",
                "“Come and see! Truly there is no guile in him.”",
                "Assemble the Latin sentence:",
                ["veni", "et", "vide", "vere", "dolus", "in", "eo", "non", "est"],
                "Clean! Singular imperatives veni et vide + adverb vere ('truly') + dolus in eo non est.",
                "Order: veni et vide vere dolus in eo non est.",
            ),
            ti(
                19, 7, "Applied Latin",
                "“When you were under the fig tree, I saw you.”",
                "Assemble the Latin sentence:",
                ["cum", "esses", "sub", "ficu", "vidi", "te"],
                "Well done! Circumstantial cum + imperfect subjunctive esses + sub with ablative ficu.",
                "Order: cum esses sub ficu vidi te.",
            ),
            ti(
                19, 8, "Applied Latin",
                "“Can anything good come out from that city?”",
                "Assemble the Latin sentence:",
                ["potest", "aliquid", "boni", "exire", "ex", "civitate", "illa"],
                "Exact! potest + complementary infinitive exire + partitive genitive aliquid boni + ex civitate illa.",
                "Order: potest aliquid boni exire ex civitate illa.",
            ),
            ti(
                19, 9, "Applied Latin",
                "“You will see greater things than these: the angels of God ascending.”",
                "Assemble the Latin sentence:",
                ["majus", "his", "videbis", "angelos", "Dei", "ascendentes"],
                "Spot on! Ablative of comparison majus his + 2nd sg. future videbis + accusative plural angelos Dei ascendentes.",
                "Order: majus his videbis angelos Dei ascendentes.",
            ),
        ],

        # =====================================================================
        # LESSON 20 (Review of John 1 — 12 exercises):
        # 5 unseen Clementine Vulgate 1 John 1:1-7 choose exercises +
        # 7 comprehensive Latin composition tiles exercises covering John 1
        # =====================================================================
        "20": [
            ch(
                20, 1, "1 John 1:1",
                "Quod fuit ab initio, quod audivimus, quod vidimus oculis nostris... de verbo vitæ:",
                "Translate this unseen passage from 1 John 1:1:",
                "That which was from the beginning, which we have heard, which we have seen with our eyes, concerning the word of life.",
                [
                    "That which is from the beginning, which we hear, which we see with our eyes, concerning the word of life.",
                    "That which was from the beginning, which I have heard, which I have seen with my eyes, concerning the word of life.",
                    "That which was from the beginning, which they have heard, which they have seen with their eyes, concerning the word of life.",
                ],
                "Correct! Perfect active fuit, audivimus, and vidimus ('was', 'we have heard', 'we have seen') pair with ablative of means oculis nostris ('with our eyes') and de verbo vitae.",
                "Check the verb endings: -imus on audivimus and vidimus is 1st-person plural perfect ('we have heard / seen'), and fuit is perfect ('was').",
            ),
            ch(
                20, 2, "1 John 1:2",
                "et vita manifestata est, et vidimus, et testamur, et annuntiamus vobis vitam æternam, quæ erat apud Patrem,",
                "Translate this unseen passage from 1 John 1:2:",
                "and the life was manifested, and we have seen, and we bear witness, and we declare to you the eternal life which was with the Father.",
                [
                    "and the life was manifested, and we have seen, and we are witnessed, and we declare to you the eternal life which was with the Father.",
                    "and the life manifested us, and we saw, and we bear witness, and we declare to you the eternal life which was with the Father.",
                    "and the life is manifested, and we see, and we bore witness, and we declared to you the eternal life which is with the Father.",
                ],
                "Spot on! Feminine perfect passive manifestata est ('was manifested') contrasts with deponent present testamur ('we bear witness', passive form with active meaning) and imperfect erat ('was').",
                "Watch voice and tense: manifestata est is true passive ('was manifested'), whereas testamur (from deponent testor) is active in meaning ('we bear witness'), and annuntiamus is present.",
            ),
            ch(
                20, 3, "1 John 1:3",
                "quod vidimus et audivimus, annuntiamus vobis, ut et vos societatem ___ nobiscum, et societas nostra sit cum Patre.",
                'Complete 1 John 1:3 for "so that you also may have fellowship with us":',
                "habeatis",
                ["habetis", "habuistis", "habebitis"],
                "Yes! After ut ('so that') following present annuntiamus, 2nd-conjugation habeo forms the 2nd-person plural present subjunctive with -ea-: habeatis.",
                "In a purpose clause after ut, Latin requires the present subjunctive habeatis — not present indicative habetis, perfect habuistis, or future habebitis.",
            ),
            ch(
                20, 4, "1 John 1:5",
                "Et hæc est annuntiatio, quam audivimus ab eo, et annuntiamus vobis: quoniam Deus lux est, et tenebræ in eo non sunt ullæ.",
                "Translate this unseen passage from 1 John 1:5:",
                "And this is the message which we have heard from him and declare to you: that God is light, and in him there is no darkness at all.",
                [
                    "And this is the message which we hear from him and declared to you: that God is light, and in him there is no darkness at all.",
                    "And this is the message which he heard from us and declares to you: that God is light, and in him there is no darkness at all.",
                    "And these are the messages which we have heard from him and declare to you: that God is light, and in him there was no darkness at all.",
                ],
                "Right! Feminine singular haec ... annuntiatio (with accusative relative quam), perfect audivimus ('we have heard') vs. present annuntiamus ('we declare'), and plural tenebrae ... sunt ('there is no darkness').",
                "Check the tenses and subjects: audivimus is 1st-person plural perfect ('we have heard'), annuntiamus is present ('we declare'), and haec annuntiatio is feminine singular.",
            ),
            ch(
                20, 5, "1 John 1:7",
                "Si autem in ___ ambulamus sicut et ipse est in luce, societatem habemus ad invicem.",
                'Complete 1 John 1:7 for "But if we walk in the light":',
                "luce",
                ["lux", "lucem", "lucis"],
                "Correct! After in meaning location ('in'), 3rd-declension lux, lucis takes the ablative singular ending -e: in luce.",
                "With in ('in', place where), 3rd-declension lux requires the ablative singular luce — not nominative lux, accusative lucem, or genitive lucis.",
            ),
            ti(
                20, 6, "Review Composition",
                "“On that day the Spirit of God gave light and life to men.”",
                "Assemble the Latin sentence:",
                ["die", "illo", "Spiritus", "Dei", "lucem", "et", "vitam", "hominibus", "dedit"],
                "Masterful! All five declensions in one sentence: 5th (die), 4th (Spiritus), 2nd (Dei), 3rd (lucem, hominibus), and 1st (vitam).",
                "Order: die illo Spiritus Dei lucem et vitam hominibus dedit.",
            ),
            ti(
                20, 7, "Review Composition",
                "“Follow me, brother; come and see the king of Israel.”",
                "Assemble the Latin sentence:",
                ["sequere", "me", "frater", "veni", "et", "vide", "regem", "Israel"],
                "Clean! Deponent singular imperative sequere pairs with active singular imperatives veni and vide.",
                "Order: sequere me frater veni et vide regem Israel.",
            ),
            ti(
                20, 8, "Review Composition",
                "“The disciples confessed that Jesus is the Son of God.”",
                "Assemble the Latin sentence:",
                ["discipuli", "confessi", "sunt", "quia", "Jesus", "est", "Filius", "Dei"],
                "Exact! Plural deponent perfect confessi sunt ('confessed') + Vulgate quia ('that') introducing indirect speech.",
                "Order: discipuli confessi sunt quia Jesus est Filius Dei.",
            ),
            ti(
                20, 9, "Review Composition",
                "“You shall be called a true prophet of the Lord.”",
                "Assemble the Latin sentence:",
                ["tu", "vocaberis", "propheta", "verus", "Domini"],
                "Yes! Future passive vocaberis + 1st-declension masculine propheta with agreeing masculine verus.",
                "Order: tu vocaberis propheta verus Domini.",
            ),
            ti(
                20, 10, "Review Composition",
                "“The two disciples asked where the Lord was dwelling.”",
                "Assemble the Latin sentence:",
                ["duo", "discipuli", "interrogaverunt", "ubi", "Dominus", "habitaret"],
                "Well done! Past interrogaverunt governs the indirect question ubi Dominus habitaret (imperfect subjunctive).",
                "Order: duo discipuli interrogaverunt ubi Dominus habitaret.",
            ),
            ti(
                20, 11, "Review Composition",
                "“When he was in the wilderness, John was baptizing in water.”",
                "Assemble the Latin sentence:",
                ["cum", "esset", "in", "deserto", "Joannes", "in", "aqua", "baptizabat"],
                "Spot on! Circumstantial cum + imperfect subjunctive esset + imperfect active baptizabat (-ba-).",
                "Order: cum esset in deserto Joannes in aqua baptizabat.",
            ),
            ti(
                20, 12, "Review Composition",
                "“We saw the Holy Spirit descending from heaven so that the Son of God may be revealed.”",
                "Assemble the Latin sentence:",
                ["vidimus", "Spiritum", "Sanctum", "de", "caelo", "descendentem", "ut", "Filius", "Dei", "manifestetur"],
                "Bravo! Accusative + participle (Spiritum Sanctum ... descendentem) combined with a passive purpose clause (ut Filius Dei manifestetur).",
                "Order: vidimus Spiritum Sanctum de caelo descendentem ut Filius Dei manifestetur.",
            ),
        ],
    }
    return batch


JARGON_PROMPT_PATTERNS = [
    r"\bwhat case\b",
    r"\bwhat tense\b",
    r"\bwhat mood\b",
    r"\bwhat declension\b",
    r"\bwhat gender\b",
    r"\bwhat voice\b",
    r"\bwhat grammatical\b",
    r"\bwhat form\b",
    r"\bwhat person\b",
    r"\bwhat number\b",
    r"\bclassify\b",
    r"\bidentify the\b",
    r"\bwhy does\b",
    r"\bsubjunctive\b",
    r"\bindicative\b",
    r"\bimperative\b",
    r"\bdeponent\b",
    r"\bpassive\b",
    r"\bablative\b",
    r"\bgenitive\b",
    r"\bdative\b",
    r"\baccusative\b",
    r"\bnominative\b",
    r"\bparticiple\b",
    r"\bpluperfect\b",
    r"\bfuture perfect\b",
    r"\binfinitive\b",
    r"\bconjugation\b",
    r"\bdeclension\b",
    r"\bnom\.\b",
    r"\bacc\.\b",
    r"\bgen\.\b",
    r"\bdat\.\b",
    r"\babl\.\b",
    r"\bsg\.\b",
    r"\bpl\.\b",
]


def verify(batch):
    seen_ids = set()
    counts = {}
    for lid in range(11, 21):
        k = str(lid)
        assert k in batch, f"Missing lesson {k}"
        exs = batch[k]
        choose_n = sum(1 for e in exs if e["kind"] == "choose")
        tiles_n = sum(1 for e in exs if e["kind"] == "tiles")
        counts[k] = (len(exs), choose_n, tiles_n)

        if lid < 20:
            assert 8 <= len(exs) <= 10, f"Lesson {k} has {len(exs)} exercises (expected 8-10)"
            assert 5 <= choose_n <= 6, f"Lesson {k} has {choose_n} choose (expected 5-6)"
            assert 3 <= tiles_n <= 4, f"Lesson {k} has {tiles_n} tiles (expected 3-4)"
        else:
            assert len(exs) == 12, f"Lesson 20 has {len(exs)} exercises (expected 12)"
            assert choose_n == 5, f"Lesson 20 has {choose_n} choose (expected 5)"
            assert tiles_n == 7, f"Lesson 20 has {tiles_n} tiles (expected 7)"

        for idx, e in enumerate(exs, 1):
            expected_id = f"hl{lid}_{idx}"
            assert e["id"] == expected_id, f"Expected id {expected_id}, got {e['id']}"
            assert e["id"] not in seen_ids, f"Duplicate id {e['id']}"
            seen_ids.add(e["id"])

            prompt_low = e["prompt"].lower()
            for pat in JARGON_PROMPT_PATTERNS:
                assert not re.search(pat, prompt_low), (
                    f"Jargon/hint matched '{pat}' in {e['id']} prompt: {e['prompt']}"
                )

            if e["kind"] == "choose":
                opts = e["options"]
                assert len(opts) == 4 and len(set(opts)) == 4, f"Bad options in {e['id']}"
                assert e["answer"] in opts, f"Answer not in options in {e['id']}"
                assert e["greek"].strip(), f"Empty latin text in {e['id']}"
            elif e["kind"] == "tiles":
                assert sorted(e["tiles"]) == sorted(e["target"]), f"Tiles mismatch in {e['id']}"
                assert e["tiles"] != e["target"], f"Tiles not shuffled in {e['id']}"
                assert e["english"].strip(), f"Empty english in {e['id']}"
            else:
                raise AssertionError(f"Unknown kind {e['kind']} in {e['id']}")

            assert e["yes"].strip() and e["no"].strip(), f"Missing feedback in {e['id']}"

    return counts


def main():
    batch = build_batch()
    counts = verify(batch)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(batch, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Wrote {OUT_PATH}")
    total = 0
    for k, (n, c, t) in counts.items():
        print(f"  Lesson {k}: {n} exercises ({c} choose, {t} tiles)")
        total += n
    print(f"Total: {total} exercises. ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
