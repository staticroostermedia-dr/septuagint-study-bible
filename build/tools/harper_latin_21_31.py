#!/usr/bin/env python3
"""Generate pure Harper-style applied Latin exercises for Batch 3 (Lessons 21-31).

Writes build/tools/harper_latin_batches/batch_3.json without modifying
workbook/data/latin_unit1.json directly.
"""
import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "build", "tools", "harper_latin_batches")
OUT_PATH = os.path.join(OUT_DIR, "batch_3.json")

RNG = random.Random(20262131)


def shuffled_options(ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4, f"Bad options: {opts}"
    RNG.shuffle(opts)
    return opts


def shuffled_tiles(target):
    tiles = list(target)
    if len(tiles) > 1:
        for _ in range(10):
            RNG.shuffle(tiles)
            if tiles != target:
                break
        if tiles == target:
            tiles[0], tiles[-1] = tiles[-1], tiles[0]
    return tiles


def ch(lid, idx, ref_label, latin, prompt, ans, distractors, yes, no):
    opts = shuffled_options(ans, distractors)
    return {
        "id": f"hl{lid}_{idx}",
        "kind": "choose",
        "ref": f"Exercise {lid}.{idx} · {ref_label}",
        "greek": latin,
        "prompt": prompt,
        "options": opts,
        "answer": ans,
        "yes": yes,
        "no": no,
    }


def ti(lid, idx, ref_label, eng, target, yes_note=None):
    sent = " ".join(target)
    disp = sent if sent.endswith((".", "?", "!")) else sent + "."
    yes_txt = f"Yes! {disp}" + (f" ({yes_note})" if yes_note else "")
    return {
        "id": f"hl{lid}_{idx}",
        "kind": "tiles",
        "ref": f"Exercise {lid}.{idx} · {ref_label}",
        "english": f"“{eng}”",
        "prompt": "Build the Latin sentence:",
        "tiles": shuffled_tiles(target),
        "target": list(target),
        "yes": yes_txt,
        "no": f"Order: {disp}",
    }


BATCH_3 = {
    "21": [
        ch(
            21, 1, "Inflection",
            "Nuptiae ___ in civitate Galilaeae.",
            "Complete the Latin for “A wedding took place in a city of Galilee”:",
            "factae sunt",
            ["factus est", "factum est", "facti sunt"],
            "Yes! Nuptiae is feminine plural, so the perfect passive participle agrees as factae + sunt.",
            "Nuptiae (“wedding”) is feminine plural, requiring the feminine plural perfect passive factae sunt.",
        ),
        ch(
            21, 2, "Inflection",
            "Verbum Dei ___ caro in principio.",
            "Complete the Latin for “The Word of God became flesh in the beginning”:",
            "factum est",
            ["factus est", "facta est", "facta sunt"],
            "Yes! Verbum is neuter singular, so the perfect passive of fio agrees as factum est.",
            "Verbum is neuter singular, so the participle must be neuter singular: factum est.",
        ),
        ch(
            21, 3, "Inflection",
            "___ mater discipuli venit in civitatem.",
            "Complete the Latin for “On the third day the mother of the disciple came into the city”:",
            "Die tertia",
            ["Dies tertia", "Diem tertiam", "Diei tertiae"],
            "Yes! Die tertia is ablative of time when (“on the third day”) with no preposition.",
            "Time when uses the ablative case without a preposition: Die tertia (“on the third day”).",
        ),
        ch(
            21, 4, "Applied Reading",
            "Die tertia vinum in hydriis defecit.",
            "Read the Latin and choose the exact English translation:",
            "On the third day the wine in the water-jars ran out.",
            [
                "For three days the wine in the water-jars ran out.",
                "The third day ran out of wine in the water-jars.",
                "On the third day the wine in the water-jars is running out.",
            ],
            "Yes! Die tertia is ablative of time when (“on the third day”), and defecit is perfect active (“ran out”).",
            "Check the case and tense: die tertia (ablative of time = “on the third day”) and defecit (perfect = “ran out”).",
        ),
        ch(
            21, 5, "Applied Reading",
            "Hora decima multi discipuli facti sunt filii lucis.",
            "Read the Latin and choose the exact English translation:",
            "At the tenth hour many disciples became sons of light.",
            [
                "At the tenth hour many disciples are becoming sons of light.",
                "At the tenth hour the sons of light made many disciples.",
                "For ten hours many disciples became sons of light.",
            ],
            "Yes! Hora decima is ablative of time when (“at the tenth hour”), and facti sunt is masculine plural perfect passive (“became”).",
            "Hora decima (ablative of time = “at the tenth hour”) + facti sunt (masculine plural perfect passive of fio = “became”).",
        ),
        ch(
            21, 6, "Applied Reading",
            "Hydriae in civitate a patre factae sunt.",
            "Read the Latin and choose the exact English translation:",
            "The water-jars were made in the city by the father.",
            [
                "The water-jars made the father in the city.",
                "A single water-jar was made in the city by the father.",
                "The water-jars are being made in the city by the father.",
            ],
            "Yes! Hydriae (feminine plural) + factae sunt (perfect passive) + a patre (ablative of agent) = “were made by the father.”",
            "Factae sunt is feminine plural perfect passive (“were made”), matching plural hydriae with agent a patre.",
        ),
        ti(
            21, 7, "Latin Composition",
            "On the third day the mother of the disciple was there.",
            ["Die", "tertia", "mater", "discipuli", "erat", "ibi"],
            "Die tertia = ablative of time when",
        ),
        ti(
            21, 8, "Latin Composition",
            "A wedding took place in the city at the tenth hour.",
            ["Nuptiae", "factae", "sunt", "in", "civitate", "hora", "decima"],
            "factae sunt agrees with feminine plural nuptiae",
        ),
        ti(
            21, 9, "Latin Composition",
            "The wine ran out, and the mother spoke to the disciples.",
            ["Vinum", "defecit,", "et", "mater", "dixit", "discipulis"],
            "defecit = perfect active; discipulis = dative plural",
        ),
    ],
    "22": [
        ch(
            22, 1, "Inflection",
            "Magister dicit discipulis: “___ hydrias aqua!”",
            "Complete the Latin for “Fill the water-jars with water!”:",
            "Implete",
            ["Imple", "Implevit", "Implent"],
            "Yes! Implete is the 2nd person plural imperative (“Fill!”) addressed to the disciples.",
            "Because the teacher addresses multiple disciples, use the plural imperative ending -te: Implete.",
        ),
        ch(
            22, 2, "Inflection",
            "Discipuli impleverunt hydrias ___ bona.",
            "Complete the Latin for “The disciples filled the water-jars with good water”:",
            "aqua",
            ["aquam", "aquae", "aquas"],
            "Yes! Verbs of filling take the ablative of means with no preposition: aqua bona (“with good water”).",
            "“With water” as instrument/material uses the ablative of means without a preposition: aqua.",
        ),
        ch(
            22, 3, "Inflection",
            "Architriclinus dicit fratribus: “___ vinum et ferte patri!”",
            "Complete the Latin for “Draw the wine and bring it to the father!”:",
            "Haurite",
            ["Hauri", "Hausit", "Hauriunt"],
            "Yes! Haurite is the 2nd person plural imperative of haurio (“Draw!”), matching plural ferte.",
            "Add -te to the stem for a plural imperative addressed to the brothers: Haurite.",
        ),
        ch(
            22, 4, "Applied Reading",
            "Haurite aquam et implete hydrias vino!",
            "Read the Latin and choose the exact English translation:",
            "Draw water and fill the water-jars with wine!",
            [
                "They drew water and filled the water-jars with wine.",
                "Draw the wine and fill the water-jars with water!",
                "You are drawing water and filling the water-jars with wine.",
            ],
            "Yes! Haurite and implete are plural imperatives, aquam is accusative direct object, and vino is ablative of means (“with wine”).",
            "Haurite and implete are plural commands (“Draw… fill!”), and vino is ablative of means (“with wine”).",
        ),
        ch(
            22, 5, "Applied Reading",
            "Propter hoc signum discipuli crediderunt in magistrum.",
            "Read the Latin and choose the exact English translation:",
            "Because of this sign the disciples believed in the teacher.",
            [
                "Because of this sign the teacher believed in the disciples.",
                "Because of this sign the disciples believe in the teacher.",
                "Because of these signs the disciple believed in the teacher.",
            ],
            "Yes! Discipuli (nominative plural) is subject, crediderunt is perfect active (“believed”), and in magistrum (accusative) is the object of credo.",
            "Check subject, number, and tense: nominative plural discipuli + perfect crediderunt (“believed”) + in magistrum.",
        ),
        ch(
            22, 6, "Applied Reading",
            "Magister manifestavit gloriam suam hoc signo.",
            "Read the Latin and choose the exact English translation:",
            "The teacher revealed his glory by this sign.",
            [
                "The teacher revealed this sign by his glory.",
                "This sign revealed the glory of the teacher.",
                "The teacher is revealing his glory by this sign.",
            ],
            "Yes! Gloriam suam is the accusative direct object, and hoc signo is ablative of means (“by this sign”).",
            "Gloriam suam (accusative) is what he revealed; hoc signo (ablative of means) tells how (“by this sign”).",
        ),
        ti(
            22, 7, "Latin Composition",
            "Fill the water-jars with water and bring them to the chief steward.",
            ["Implete", "hydrias", "aqua", "et", "ferte", "architriclino"],
            "implete/ferte = plural imperatives; aqua = ablative of means",
        ),
        ti(
            22, 8, "Latin Composition",
            "By this sign the disciples saw the glory of the Lord.",
            ["Hoc", "signo", "discipuli", "viderunt", "gloriam", "Domini"],
            "Hoc signo = ablative of means",
        ),
        ti(
            22, 9, "Latin Composition",
            "The brothers drew water and believed in the Word.",
            ["Fratres", "hauserunt", "aquam", "et", "crediderunt", "in", "Verbum"],
            "credo + in + accusative",
        ),
    ],
    "23": [
        ch(
            23, 1, "Inflection",
            "Fratres, ___ vendere vinum in templo!",
            "Complete the Latin for “Brothers, do not sell wine in the temple!”:",
            "nolite",
            ["noli", "non", "nolunt"],
            "Yes! Latin expresses a plural prohibition with nolite + present infinitive (vendere).",
            "Addressing multiple brothers requires the plural prohibition nolite + infinitive (not non or singular noli).",
        ),
        ch(
            23, 2, "Inflection",
            "Frater, ___ facere domum patris domum negotiationis!",
            "Complete the Latin for “Brother, do not make the father's house a house of trade!”:",
            "noli",
            ["nolite", "non", "noluit"],
            "Yes! Addressing one brother requires the singular prohibition noli + present infinitive (facere).",
            "For a negative command to one person, use singular noli + present infinitive.",
        ),
        ch(
            23, 3, "Inflection",
            "Homines fecerunt ___ domum negotiationis.",
            "Complete the Latin for “The men made the temple a house of trade”:",
            "templum",
            ["templi", "templo", "templorum"],
            "Yes! Facio (“make X into Y”) takes a double accusative: templum (X) and domum negotiationis (Y).",
            "With facio (“make X into Y”), both the object and its predicate noun stand in the accusative: templum … domum.",
        ),
        ch(
            23, 4, "Applied Reading",
            "Nolite auferre hydrias de domo patris!",
            "Read the Latin and choose the exact English translation:",
            "Do not take away the water-jars from the father's house!",
            [
                "They did not take away the water-jars from the father's house.",
                "Take away the water-jars from the father's house!",
                "You are unwilling to take away the water-jars from the father's house.",
            ],
            "Yes! Nolite + infinitive (auferre) is a plural prohibition (“Do not take away!”); de domo uses the 4th-declension ablative.",
            "Nolite + present infinitive is a negative command (“Do not take away!”), not a statement or positive command.",
        ),
        ch(
            23, 5, "Applied Reading",
            "Frater, noli vendere aquam in civitate!",
            "Read the Latin and choose the exact English translation:",
            "Brother, do not sell water in the city!",
            [
                "Brother, you do not sell water in the city.",
                "Brother, sell water in the city!",
                "Brother, you did not sell water in the city.",
            ],
            "Yes! Noli + infinitive (vendere) forms a singular prohibition (“do not sell!”).",
            "Noli + infinitive is a negative command (“do not sell!”), not an indicative statement.",
        ),
        ch(
            23, 6, "Applied Reading",
            "Fecerunt domum Dei domum negotiationis.",
            "Read the Latin and choose the exact English translation:",
            "They made the house of God a house of trade.",
            [
                "They made a house of trade into the house of God.",
                "The house of God made a house of trade.",
                "They are making the house of God a house of trade.",
            ],
            "Yes! Fecerunt (perfect) takes a double accusative: domum Dei (direct object) + domum negotiationis (predicate accusative).",
            "Fecerunt is perfect active (“they made”) with double accusative: “the house of God” into “a house of trade.”",
        ),
        ti(
            23, 7, "Latin Composition",
            "Do not make this temple a house of trade.",
            ["Nolite", "facere", "hoc", "templum", "domum", "negotiationis"],
            "nolite + infinitive; double accusative with facio",
        ),
        ti(
            23, 8, "Latin Composition",
            "Take away the wine from the house of the Lord.",
            ["Auferte", "vinum", "de", "domo", "Domini"],
            "auferte = plural imperative; de + ablative domo",
        ),
        ti(
            23, 9, "Latin Composition",
            "Brother, do not sell water in the temple.",
            ["Frater,", "noli", "vendere", "aquam", "in", "templo"],
            "noli + infinitive for a singular prohibition",
        ),
    ],
    "24": [
        ch(
            24, 1, "Inflection",
            "In tribus diebus ___ templum hoc.",
            "Complete the Latin for “In three days I will raise up this temple”:",
            "excitabo",
            ["excito", "excitavi", "excitabit"],
            "Yes! 1st-conjugation excito forms the 1st singular future active with -bo: excitabo (“I will raise up”).",
            "1st-conjugation future active 1st singular ends in -bo: excitabo (not present excito or perfect excitavi).",
        ),
        ch(
            24, 2, "Inflection",
            "Dicebat autem de templo ___ sui.",
            "Complete the Latin for “But he was speaking about the temple of his body”:",
            "corporis",
            ["corpus", "corpori", "corpora"],
            "Yes! Corpus, corporis is a 3rd-declension neuter noun; the genitive singular (“of the body”) is corporis.",
            "3rd-declension neuter corpus has stem corpor-, giving genitive singular corporis (“of the body”).",
        ),
        ch(
            24, 3, "Inflection",
            "Die tertia Dominus ___ homines de tenebris.",
            "Complete the Latin for “On the third day the Lord will call men out of darkness”:",
            "vocabit",
            ["vocat", "vocavit", "vocabo"],
            "Yes! 1st-conjugation future active 3rd singular ends in -bit: vocabit (“will call”).",
            "For 3rd singular future active in the 1st conjugation, use -bit: vocabit (not 1st sg. vocabo or past vocavit).",
        ),
        ch(
            24, 4, "Applied Reading",
            "Manifestabo gloriam Patris in hoc templo.",
            "Read the Latin and choose the exact English translation:",
            "I will reveal the glory of the Father in this temple.",
            [
                "I revealed the glory of the Father in this temple.",
                "I am revealing the glory of the Father in this temple.",
                "He will reveal the glory of the Father in this temple.",
            ],
            "Yes! Manifestabo has the 1st-conjugation future marker -bo (“I will reveal”).",
            "The ending -bo marks 1st person singular future active: “I will reveal.”",
        ),
        ch(
            24, 5, "Applied Reading",
            "Non erat opus ei ut homo perhiberet testimonium de corpore.",
            "Read the Latin and choose the exact English translation:",
            "There was no need for him that a man bear witness about the body.",
            [
                "There is no need for him that a man bear witness about the body.",
                "There was no need for the body to bear witness about a man.",
                "He had a great work to bear witness about the body.",
            ],
            "Yes! Opus erat + dative (ei) means “there was need for him,” and de corpore is 3rd-declension ablative (“about the body”).",
            "Opus erat (imperfect) = “there was need”; de corpore = “about the body” (ablative of 3rd-declension corpus).",
        ),
        ch(
            24, 6, "Applied Reading",
            "In tribus diebus excitabis templum corporis.",
            "Read the Latin and choose the exact English translation:",
            "In three days you will raise up the temple of the body.",
            [
                "In three days I will raise up the temple of the body.",
                "In three days you raised up the temple of the body.",
                "In three days he will raise up the temple of the body.",
            ],
            "Yes! Excitabis is 2nd singular future active (-bis = “you will raise up”), and corporis is genitive singular (“of the body”).",
            "Check the personal ending -bis: 2nd singular future active (“you will raise up”).",
        ),
        ti(
            24, 7, "Latin Composition",
            "In three days I will raise up this house.",
            ["In", "tribus", "diebus", "excitabo", "domum", "hanc"],
            "excitabo = 1st sg. future active in -bo",
        ),
        ti(
            24, 8, "Latin Composition",
            "He was speaking about the temple of his body.",
            ["Dicebat", "de", "templo", "corporis", "sui"],
            "corporis = 3rd-declension neuter genitive singular",
        ),
        ti(
            24, 9, "Latin Composition",
            "Destroy this temple, and I will raise it up.",
            ["Solvite", "templum", "hoc,", "et", "excitabo", "illud"],
            "solvite = plural imperative; excitabo = future active",
        ),
    ],
    "25": [
        ch(
            25, 1, "Inflection",
            "Homo non potest ___ regnum Dei nisi renatus fuerit.",
            "Complete the Latin for “A man cannot see the kingdom of God unless he is born again”:",
            "videre",
            ["videt", "vidit", "videbit"],
            "Yes! Possum (“be able”) takes a complementary infinitive: non potest videre (“cannot see”).",
            "Potest completes its meaning with a complementary infinitive: videre (not a finite verb).",
        ),
        ch(
            25, 2, "Inflection",
            "Nisi quis ___ denuo, non potest videre lucem.",
            "Complete the Latin for “Unless someone is born again, he cannot see the light”:",
            "renatus fuerit",
            ["renatus est", "renascitur", "renati sunt"],
            "Yes! In a future-looking condition after nisi, Latin uses the future perfect: renatus fuerit (“shall have been born again”).",
            "After nisi with singular quis, Latin uses the singular future perfect renatus fuerit.",
        ),
        ch(
            25, 3, "Inflection",
            "Discipuli non ___ comprehendere hoc signum sine Spiritu.",
            "Complete the Latin for “The disciples cannot grasp this sign without the Spirit”:",
            "possunt",
            ["potest", "possum", "potuit"],
            "Yes! Plural subject discipuli takes 3rd plural possunt (“are able”) + complementary infinitive comprehendere.",
            "Match plural subject discipuli with 3rd plural present possunt (not singular potest or 1st sg. possum).",
        ),
        ch(
            25, 4, "Applied Reading",
            "Homo qui natus est ex Spiritu potest videre regnum Dei.",
            "Read the Latin and choose the exact English translation:",
            "The man who has been born of the Spirit can see the kingdom of God.",
            [
                "The man who has been born of the Spirit cannot see the kingdom of God.",
                "The Spirit who has been born of man can see the kingdom of God.",
                "The man who will be born of the Spirit sees the kingdom of God.",
            ],
            "Yes! Natus est is deponent perfect (“has been born”), ex Spiritu is 4th-declension ablative, and potest videre = “can see.”",
            "Check subject and verb: homo qui natus est ex Spiritu (“the man who has been born of the Spirit”) + potest videre (“can see”).",
        ),
        ch(
            25, 5, "Applied Reading",
            "Nisi frater in domum venerit, non possumus audire verbum.",
            "Read the Latin and choose the exact English translation:",
            "Unless the brother comes into the house, we cannot hear the word.",
            [
                "Because the brother came into the house, we can hear the word.",
                "Unless the brother comes into the house, he cannot hear the word.",
                "If the brother comes into the house, we cannot hear the word.",
            ],
            "Yes! Nisi = “unless,” venerit is future perfect (“comes / shall have come”), and non possumus audire = “we cannot hear.”",
            "Nisi means “unless,” and 1st plural possumus + complementary infinitive audire means “we can hear.”",
        ),
        ch(
            25, 6, "Applied Reading",
            "Vocem Spiritus audimus, sed Spiritum videre non possumus.",
            "Read the Latin and choose the exact English translation:",
            "We hear the voice of the Spirit, but we cannot see the Spirit.",
            [
                "The Spirit hears our voice, but cannot see us.",
                "We heard the voice of the Spirit, but we did not see the Spirit.",
                "You hear the voice of the Spirit, but you cannot see the Spirit.",
            ],
            "Yes! Spiritus here is 4th-declension genitive singular (“of the Spirit”), Spiritum is accusative, and audimus / possumus are 1st plural present.",
            "Both audimus and possumus are 1st person plural present (“we hear … we cannot see”); Spiritus is genitive singular.",
        ),
        ti(
            25, 7, "Latin Composition",
            "Unless someone is born again, he cannot see the kingdom of God.",
            ["Nisi", "quis", "renatus", "fuerit", "denuo,", "non", "potest", "videre", "regnum", "Dei"],
            "nisi + future perfect; potest + complementary infinitive",
        ),
        ti(
            25, 8, "Latin Composition",
            "Without the Spirit a man cannot see the kingdom of God.",
            ["Sine", "Spiritu", "homo", "non", "potest", "videre", "regnum", "Dei"],
            "Spiritu = 4th-declension ablative singular",
        ),
        ti(
            25, 9, "Latin Composition",
            "The Spirit gives life to the flesh.",
            ["Spiritus", "dat", "vitam", "carni"],
            "carni = 3rd-declension dative singular of caro",
        ),
    ],
    "26": [
        ch(
            26, 1, "Inflection",
            "Pater misit Filium in mundum, ut ___ mundum.",
            "Complete the Latin for “The Father sent the Son into the world so that he might save the world”:",
            "salvet",
            ["salvat", "salvavit", "salvabit"],
            "Yes! Ut introduces a purpose clause with the present subjunctive; 1st-conjugation salvo shifts -a- to -e-: salvet.",
            "Purpose clauses use ut + subjunctive. 1st-conjugation present subjunctive shifts -a- to -e-: salvet.",
        ),
        ch(
            26, 2, "Inflection",
            "Omnis qui credit in eum non pereat, sed ___ vitam aeternam.",
            "Complete the Latin for “Everyone who believes in him may not perish, but may have eternal life”:",
            "habeat",
            ["habet", "habuit", "habebit"],
            "Yes! 2nd-conjugation habeo shifts -e- to -ea- in the present subjunctive: habeat (“may have”).",
            "In a purpose clause, 2nd-conjugation present subjunctive shifts -e- to -ea-: habeat (not indicative habet).",
        ),
        ch(
            26, 3, "Inflection",
            "Non misit Deus Filium suum ut ___ mundum.",
            "Complete the Latin for “God did not send his Son in order to judge the world”:",
            "judicet",
            ["judicat", "judicavit", "judicabit"],
            "Yes! Ut + present subjunctive expresses purpose; 1st-conjugation judico shifts -a- to -e-: judicet.",
            "After ut of purpose, 1st-conjugation judico uses the present subjunctive vowel -e-: judicet.",
        ),
        ch(
            26, 4, "Applied Reading",
            "Pater mittit Verbum ut homines lucem videant.",
            "Read the Latin and choose the exact English translation:",
            "The Father sends the Word so that men may see the light.",
            [
                "The Father sends the Word because men see the light.",
                "The Father sent the Word, and men saw the light.",
                "The Father sends the Word so that the light may see men.",
            ],
            "Yes! Ut + present subjunctive (videant) expresses purpose (“so that men may see the light”).",
            "Ut + subjunctive videant expresses purpose (“so that … may see”), with nominative homines and accusative lucem.",
        ),
        ch(
            26, 5, "Applied Reading",
            "Deus dilexit mundum, ut omnis qui credit non pereat.",
            "Read the Latin and choose the exact English translation:",
            "God loved the world, so that everyone who believes may not perish.",
            [
                "God loves the world, because everyone who believes does not perish.",
                "The world loved God, so that everyone who believes may not perish.",
                "God loved the world, so that everyone who believes will perish.",
            ],
            "Yes! Dilexit is perfect active (“loved”), and ut … non pereat is a negative purpose clause with present subjunctive.",
            "Deus (nom.) dilexit (perf.) mundum (acc.) + purpose clause ut … non pereat (“so that … may not perish”).",
        ),
        ch(
            26, 6, "Applied Reading",
            "Filius venit in mundum ut salvet, non ut judicet homines.",
            "Read the Latin and choose the exact English translation:",
            "The Son came into the world to save, not to judge men.",
            [
                "The Son came into the world to judge, not to save men.",
                "The Son came into the world because he saves and judges men.",
                "Men came into the world so that the Son might save and judge.",
            ],
            "Yes! Both ut salvet (“to save”) and non ut judicet (“not to judge”) are purpose clauses with 1st-conjugation present subjunctives.",
            "Notice the negation on the second purpose clause: ut salvet (“to save”), non ut judicet (“not to judge”).",
        ),
        ti(
            26, 7, "Latin Composition",
            "God sent his only-begotten Son so that he might save the world.",
            ["Deus", "misit", "Filium", "suum", "unigenitum", "ut", "salvet", "mundum"],
            "ut + present subjunctive salvet",
        ),
        ti(
            26, 8, "Latin Composition",
            "He came so that the disciples might have eternal life.",
            ["Venit", "ut", "discipuli", "habeant", "vitam", "aeternam"],
            "ut + 2nd-conjugation present subjunctive habeant",
        ),
        ti(
            26, 9, "Latin Composition",
            "The Father loves the Son and does not judge the world.",
            ["Pater", "diligit", "Filium", "et", "non", "judicat", "mundum"],
            "indicative diligit and judicat in a simple statement",
        ),
    ],
    "27": [
        ch(
            27, 1, "Inflection",
            "___ oportet crescere, me autem minui.",
            "Complete the Latin for “He must increase, but I must decrease”:",
            "Illum",
            ["Ille", "Illi", "Illo"],
            "Yes! Impersonal oportet takes an accusative subject with an infinitive: Illum oportet crescere.",
            "With impersonal oportet, the person who “must” act stands in the accusative case: Illum.",
        ),
        ch(
            27, 2, "Inflection",
            "Illum oportet crescere, me autem ___.",
            "Complete the Latin for “He must increase, but I must decrease”:",
            "minui",
            ["minuere", "minuit", "minuet"],
            "Yes! 3rd-conjugation present passive infinitive replaces -ere with -i: minui (“to be lessened / decrease”).",
            "Minuere is active (“to lessen something”); the passive infinitive “to be lessened / decrease” is minui.",
        ),
        ch(
            27, 3, "Inflection",
            "Amicum sponsi oportet ___ vocem ejus cum gaudio.",
            "Complete the Latin for “The friend of the bridegroom must hear his voice with joy”:",
            "audire",
            ["audit", "audivit", "audiat"],
            "Yes! Oportet takes accusative (amicum) + infinitive (audire).",
            "Impersonal oportet requires an infinitive (audire), not a finite verb.",
        ),
        ch(
            27, 4, "Applied Reading",
            "Nos oportet credere in Filium Dei.",
            "Read the Latin and choose the exact English translation:",
            "We must believe in the Son of God.",
            [
                "The Son of God must believe in us.",
                "We believed in the Son of God.",
                "You must believe in the Son of God.",
            ],
            "Yes! Nos (accusative) + oportet + credere (infinitive) = “it is necessary for us to believe” = “We must believe.”",
            "Nos is the accusative subject of infinitive credere with impersonal oportet: “We must believe.”",
        ),
        ch(
            27, 5, "Applied Reading",
            "Discipulos oportet videre gloriam sponsi, non iram.",
            "Read the Latin and choose the exact English translation:",
            "The disciples must see the glory of the bridegroom, not wrath.",
            [
                "The bridegroom must see the glory of the disciples, not wrath.",
                "The disciples saw the glory of the bridegroom, not wrath.",
                "A single disciple must see the glory of the bridegroom, not wrath.",
            ],
            "Yes! Discipulos (accusative plural) + oportet + videre = “the disciples must see”; gloriam sponsi = “the glory of the bridegroom.”",
            "Discipulos is plural accusative subject of oportet videre (“the disciples must see”); sponsi is genitive (“of the bridegroom”).",
        ),
        ch(
            27, 6, "Applied Reading",
            "Gaudium amici oportet crescere, iram autem minui.",
            "Read the Latin and choose the exact English translation:",
            "The joy of the friend must increase, but wrath must decrease.",
            [
                "The wrath of the friend must increase, but joy must decrease.",
                "The joy of the friend increases, and wrath decreases.",
                "The friend must increase joy and decrease wrath.",
            ],
            "Yes! Gaudium (acc.) oportet crescere (“joy must increase”) contrasts with iram (acc.) minui (“wrath must be lessened / decrease”).",
            "Oportet governs both accusative + infinitive clauses: gaudium … crescere (“joy must increase”) and iram … minui (“wrath must decrease”).",
        ),
        ti(
            27, 7, "Latin Composition",
            "We must hear the voice of the bridegroom.",
            ["Nos", "oportet", "audire", "vocem", "sponsi"],
            "oportet + accusative nos + infinitive audire",
        ),
        ti(
            27, 8, "Latin Composition",
            "He must increase, and we must decrease.",
            ["Illum", "oportet", "crescere,", "et", "nos", "oportet", "minui"],
            "minui = 3rd-conjugation present passive infinitive",
        ),
        ti(
            27, 9, "Latin Composition",
            "The friend of the bridegroom has full joy.",
            ["Amicus", "sponsi", "habet", "gaudium", "plenum"],
            "sponsi = genitive; gaudium plenum = neuter accusative",
        ),
    ],
    "28": [
        ch(
            28, 1, "Inflection",
            "Qui biberit ex aqua quam ego dabo ei, non ___ in aeternum.",
            "Complete the Latin for “Whoever drinks from the water that I will give him will not thirst forever”:",
            "sitiet",
            ["sitit", "sitivit", "sitibit"],
            "Yes! 4th-conjugation sitio forms the future active with -a-/-e- (not -b-): sitiet (“will thirst”).",
            "3rd and 4th conjugations form the future with -am, -es, -et (never -bit): sitiet.",
        ),
        ch(
            28, 2, "Inflection",
            "Qui ___ de hoc fonte, iterum sitiet.",
            "Complete the Latin for “Whoever drinks from this spring will thirst again”:",
            "biberit",
            ["bibit", "bibet", "bibere"],
            "Yes! Latin uses the future perfect (biberit = “shall have drunk”) for an action completed before a future main verb (sitiet).",
            "Before future sitiet, Latin uses the future perfect in the relative clause: qui biberit.",
        ),
        ch(
            28, 3, "Inflection",
            "Dominus ___ mulieri aquam vivam.",
            "Complete the Latin for “The Lord will give the woman living water”:",
            "dabit",
            ["dat", "dedit", "det"],
            "Yes! 1st-conjugation do uses the -b- future: dabit (“will give”), contrasting with 4th-conjugation sitiet.",
            "1st-conjugation future active 3rd singular ends in -bit: dabit (not present dat or perfect dedit).",
        ),
        ch(
            28, 4, "Applied Reading",
            "Mulier audiet vocem Domini et bibet aquam vivam.",
            "Read the Latin and choose the exact English translation:",
            "The woman will hear the voice of the Lord and will drink living water.",
            [
                "The woman hears the voice of the Lord and drinks living water.",
                "The woman heard the voice of the Lord and drank living water.",
                "The women will hear the voice of the Lord and will drink living water.",
            ],
            "Yes! Audiet (4th conj.) and bibet (3rd conj.) are both 3rd singular future active (-et = “will hear … will drink”).",
            "The -et ending on 4th-conjugation audiet and 3rd-conjugation bibet marks the future tense (“will hear … will drink”).",
        ),
        ch(
            28, 5, "Applied Reading",
            "Qui acceperit donum Dei, non sitiet iterum.",
            "Read the Latin and choose the exact English translation:",
            "Whoever receives the gift of God will not thirst again.",
            [
                "Whoever received the gift of God did not thirst again.",
                "Whoever will receive the gift of God is thirsting again.",
                "He who does not receive the gift of God will not thirst again.",
            ],
            "Yes! Acceperit is future perfect (“shall have received / receives”) paired with future active non sitiet (“will not thirst”).",
            "Acceperit (future perfect) + non sitiet (4th-conjugation future) points to the future: “Whoever receives … will not thirst.”",
        ),
        ch(
            28, 6, "Applied Reading",
            "Donum Dei majus est quam aqua hujus fontis.",
            "Read the Latin and choose the exact English translation:",
            "The gift of God is greater than the water of this spring.",
            [
                "The water of this spring is greater than the gift of God.",
                "The gift of God was as great as the water of this spring.",
                "The gifts of God are greater than the water of this spring.",
            ],
            "Yes! Majus is the neuter singular comparative (“greater”) agreeing with donum, followed by quam (“than”).",
            "Donum Dei (neuter singular subject) + majus est quam (“is greater than”) + aqua hujus fontis.",
        ),
        ti(
            28, 7, "Latin Composition",
            "Whoever drinks from this spring will thirst again.",
            ["Qui", "biberit", "de", "hoc", "fonte,", "iterum", "sitiet"],
            "biberit = future perfect; sitiet = 4th-conjugation future",
        ),
        ti(
            28, 8, "Latin Composition",
            "I will give the woman living water.",
            ["Ego", "dabo", "mulieri", "aquam", "vivam"],
            "dabo = 1st-conjugation future; mulieri = dative singular",
        ),
        ti(
            28, 9, "Latin Composition",
            "The gift of God is greater than this spring.",
            ["Donum", "Dei", "majus", "est", "quam", "hic", "fons"],
            "majus = neuter comparative agreeing with donum",
        ),
    ],
    "29": [
        ch(
            29, 1, "Inflection",
            "Ego sum, qui ___ tecum.",
            "Complete the Latin for “I am he, who speak with you”:",
            "loquor",
            ["loquitur", "loquuntur", "loqui"],
            "Yes! Loquor is a deponent verb: passive in form (-or = 1st singular) but active in meaning (“I speak”).",
            "Deponent loquor uses passive endings with active meaning; 1st person singular (“I speak”) is loquor.",
        ),
        ch(
            29, 2, "Inflection",
            "Dominus manet ___ in hac civitate.",
            "Complete the Latin for “The Lord remains with us in this city”:",
            "nobiscum",
            ["cum nos", "nobis", "nostrum"],
            "Yes! Latin attaches enclitic -cum to the ablative of personal pronouns: nobiscum (“with us”).",
            "Personal pronouns attach -cum to the end in the ablative: nobiscum (never *cum nos).",
        ),
        ch(
            29, 3, "Inflection",
            "Multi homines ___ Salvatorem mundi in spiritu et veritate.",
            "Complete the Latin for “Many men worship the Savior of the world in spirit and truth”:",
            "adorant",
            ["adorat", "adoravit", "adorent"],
            "Yes! Plural subject multi homines takes 3rd plural present indicative adorant (“worship”).",
            "Match plural subject multi homines with 3rd plural present indicative adorant.",
        ),
        ch(
            29, 4, "Applied Reading",
            "Mulier loquitur cum discipulis de sermone Salvatoris.",
            "Read the Latin and choose the exact English translation:",
            "The woman speaks with the disciples about the word of the Savior.",
            [
                "The woman is spoken to by the disciples about the word of the Savior.",
                "The woman spoke with the disciples about the word of the Savior.",
                "The disciples speak with the woman about the word of the Savior.",
            ],
            "Yes! Loquitur is a deponent verb (passive ending -tur, active meaning “speaks”), with singular subject mulier.",
            "Loquitur is deponent: passive in form (-tur) but active in meaning (“speaks”), present tense.",
        ),
        ch(
            29, 5, "Applied Reading",
            "Discipuli sequuntur magistrum qui loquitur vobiscum.",
            "Read the Latin and choose the exact English translation:",
            "The disciples follow the teacher who speaks with you.",
            [
                "The disciples are followed by the teacher who speaks with you.",
                "The disciples follow the teacher who speaks with us.",
                "The teacher follows the disciples who speak with you.",
            ],
            "Yes! Both sequuntur (“follow”) and loquitur (“speaks”) are deponent verbs, and vobiscum = “with you (pl.).”",
            "Sequuntur and loquitur are deponent (active meaning), and enclitic vobiscum means “with you (pl.).”",
        ),
        ch(
            29, 6, "Applied Reading",
            "Patrem adoramus in spiritu et veritate, quia ipse est nobiscum.",
            "Read the Latin and choose the exact English translation:",
            "We worship the Father in spirit and truth, because he himself is with us.",
            [
                "You worship the Father in spirit and truth, because he himself is with us.",
                "We worship the Father in spirit and truth, because he himself is with you.",
                "We worshipped the Father in spirit and truth, because he himself was with us.",
            ],
            "Yes! Adoramus is 1st plural present (“we worship”), est is present (“is”), and nobiscum = “with us.”",
            "Check person and tense: adoramus (1st pl. present = “we worship”), est (“is”), and nobiscum (“with us”).",
        ),
        ti(
            29, 7, "Latin Composition",
            "I speak with you about the Savior of the world.",
            ["Ego", "loquor", "tecum", "de", "Salvatore", "mundi"],
            "loquor = deponent; tecum = enclitic -cum",
        ),
        ti(
            29, 8, "Latin Composition",
            "Many men in the city believed because of his word.",
            ["Multi", "homines", "in", "civitate", "crediderunt", "propter", "sermonem", "ejus"],
            "propter + accusative sermonem",
        ),
        ti(
            29, 9, "Latin Composition",
            "We worship the Father in spirit and truth.",
            ["Adoramus", "Patrem", "in", "spiritu", "et", "veritate"],
            "in + ablative spiritu et veritate",
        ),
    ],
    "30": [
        ch(
            30, 1, "Inflection",
            "Regulus rogabat eum ut ___ in domum suam.",
            "Complete the Latin for “The royal official was asking him to come down into his house”:",
            "descenderet",
            ["descendit", "descendet", "descendat"],
            "Yes! After past-tense rogabat, sequence of tenses calls for the imperfect subjunctive: full infinitive descendere + -t = descenderet.",
            "After past main verb rogabat, use the imperfect subjunctive (infinitive + -t): descenderet.",
        ),
        ch(
            30, 2, "Inflection",
            "Venit ad Jesum ut ___ filium ejus.",
            "Complete the Latin for “He came to Jesus so that he might heal his son”:",
            "sanaret",
            ["sanat", "sanavit", "sanabit"],
            "Yes! After past-tense venit, the purpose clause uses the imperfect subjunctive: full infinitive sanare + -t = sanaret.",
            "Form the imperfect subjunctive by adding -t to the full present infinitive: sanare + -t = sanaret.",
        ),
        ch(
            30, 3, "Inflection",
            "Pater misit Filium ut mundus per eum ___.",
            "Complete the Latin for “The Father sent the Son so that the world might live through him”:",
            "viveret",
            ["vivit", "vivet", "vixit"],
            "Yes! After past-tense misit, the imperfect subjunctive is full infinitive vivere + -t = viveret.",
            "Imperfect subjunctive = full infinitive + personal ending: vivere + -t = viveret.",
        ),
        ch(
            30, 4, "Applied Reading",
            "Regulus rogabat Dominum ut descenderet et sanaret filium suum.",
            "Read the Latin and choose the exact English translation:",
            "The royal official was asking the Lord to come down and heal his son.",
            [
                "The royal official is asking the Lord to come down and heal his son.",
                "The Lord was asking the royal official to come down and heal his son.",
                "The royal official came down and healed his son for the Lord.",
            ],
            "Yes! Rogabat is imperfect indicative (“was asking”), followed by ut + imperfect subjunctives descenderet et sanaret.",
            "Regulus (nom.) rogabat (imperfect = “was asking”) Dominum (acc.) + ut + imperfect subjunctives descenderet et sanaret.",
        ),
        ch(
            30, 5, "Applied Reading",
            "Febris reliquit filium reguli hora septima, et pater credidit.",
            "Read the Latin and choose the exact English translation:",
            "The fever left the royal official's son at the seventh hour, and the father believed.",
            [
                "The royal official's son left the fever at the seventh hour, and the father believed.",
                "The fever leaves the royal official's son at the seventh hour, and the father believes.",
                "For seven hours the fever left the royal official's son, and the father believed.",
            ],
            "Yes! Febris (nom.) is the subject, reliquit and credidit are perfect active, and hora septima is ablative of time when.",
            "Febris (nom.) left (reliquit, perfect) filium (acc.) at the seventh hour (hora septima, ablative of time).",
        ),
        ch(
            30, 6, "Applied Reading",
            "Discipuli venerunt ad civitatem ut verbum veritatis audirent.",
            "Read the Latin and choose the exact English translation:",
            "The disciples came to the city so that they might hear the word of truth.",
            [
                "The disciples came to the city because they heard the word of truth.",
                "The disciples come to the city so that he may hear the word of truth.",
                "The disciples came to the city so that they might speak the word of truth.",
            ],
            "Yes! Venerunt (perfect) + ut + imperfect subjunctive audirent (audire + -nt) expresses purpose in secondary sequence.",
            "Ut + imperfect subjunctive audirent (infinitive audire + -nt) expresses purpose: “so that they might hear.”",
        ),
        ti(
            30, 7, "Latin Composition",
            "He was asking him to come down and heal his son.",
            ["Rogabat", "eum", "ut", "descenderet", "et", "sanaret", "filium", "suum"],
            "secondary sequence: rogabat + ut + imperfect subjunctives",
        ),
        ti(
            30, 8, "Latin Composition",
            "The fever left the son, and his father believed.",
            ["Febris", "reliquit", "filium,", "et", "pater", "ejus", "credidit"],
            "reliquit and credidit = perfect active",
        ),
        ti(
            30, 9, "Latin Composition",
            "Your son lives, because the Lord healed him.",
            ["Filius", "tuus", "vivit,", "quia", "Dominus", "sanavit", "eum"],
            "vivit = present; sanavit = perfect",
        ),
    ],
    "31": [
        ch(
            31, 1, "1 John 2:1 · Inflection",
            "Filioli mei, haec scribo vobis, ut non ___.",
            "Complete the Latin from 1 John 2:1 for “My little children, I write these things to you, so that you may not sin”:",
            "peccetis",
            ["peccatis", "peccabitis", "peccavistis"],
            "Yes! After present-tense scribo, ut non + present subjunctive expresses negative purpose; 1st-conjugation pecco shifts -a- to -e-: peccetis.",
            "Purpose clauses use ut + subjunctive. 1st-conjugation present subjunctive shifts -a- to -e-: peccetis (not indicative peccatis).",
        ),
        ch(
            31, 2, "1 John 2:5 · Applied Reading",
            "Qui autem servat verbum ejus, vere in hoc caritas Dei perfecta est.",
            "Read the Latin from 1 John 2:5 and choose the exact English translation:",
            "But whoever keeps his word, truly in this person the love of God has been perfected.",
            [
                "But whoever kept his word, truly in this person the love of God will be perfected.",
                "But whoever keeps his word, truly this person has perfected the love of God.",
                "But whoever keeps his words, truly the love of God is perfecting this person.",
            ],
            "Yes! Servat is present active (“keeps”), and perfecta est is feminine singular perfect passive agreeing with caritas (“has been perfected”).",
            "Caritas (feminine singular) + perfecta est (perfect passive) = “the love of God has been perfected”; servat is present (“keeps”).",
        ),
        ch(
            31, 3, "1 John 2:6 · Applied Reading",
            "Qui dicit se in ipso manere, debet, sicut ille ambulavit, et ipse ambulare.",
            "Read the Latin from 1 John 2:6 and choose the exact English translation:",
            "He who says that he abides in him ought himself also to walk just as that one walked.",
            [
                "He who says that he abode in him walked just as that one ought to walk.",
                "He who says that he will abide in him ought to walk just as that one walks.",
                "He who abides in him says that that one ought to walk just as he himself walked.",
            ],
            "Yes! Dicit se … manere is accusative + infinitive (“says that he abides”), debet … ambulare takes a complementary infinitive (“ought to walk”), and ambulavit is perfect (“walked”).",
            "Check each verb: dicit se manere (acc. + inf.), debet ambulare (complementary inf. = “ought to walk”), ambulavit (perfect = “walked”).",
        ),
        ch(
            31, 4, "1 John 2:15 · Inflection",
            "___ diligere mundum, neque ea quae in mundo sunt.",
            "Complete the Latin from 1 John 2:15 for “Do not love the world, nor the things that are in the world”:",
            "Nolite",
            ["Noli", "Non", "Nolunt"],
            "Yes! Plural prohibition in Latin uses nolite + present infinitive (diligere) = “Do not love!”",
            "A negative command to multiple readers uses plural nolite + infinitive (not non or singular noli).",
        ),
        ch(
            31, 5, "1 John 2:17 · Applied Reading",
            "Et mundus transit, et concupiscentia ejus: qui autem facit voluntatem Dei manet in aeternum.",
            "Read the Latin from 1 John 2:17 and choose the exact English translation:",
            "And the world passes away, and its desire; but he who does the will of God abides forever.",
            [
                "And the world passed away, and its desire; but he who did the will of God abode forever.",
                "And the world will pass away, and its desire; but he who does the will of God will abide forever.",
                "And the world passes away, and its desire; but the will of God does what abides forever.",
            ],
            "Yes! Transit, facit, and manet are all 3rd singular present indicative (“passes away … does … abides”), with voluntatem Dei as accusative direct object.",
            "All three verbs (transit, facit, manet) are present tense, and voluntatem Dei (“the will of God”) is the accusative object of facit.",
        ),
        ti(
            31, 6, "Review Composition",
            "On the third day the disciples filled the water-jars with water.",
            ["Die", "tertia", "discipuli", "impleverunt", "hydrias", "aqua"],
            "ablative of time (die tertia) + ablative of means (aqua)",
        ),
        ti(
            31, 7, "Review Composition",
            "Do not make the house of God a house of trade.",
            ["Nolite", "facere", "domum", "Dei", "domum", "negotiationis"],
            "plural prohibition nolite + double accusative",
        ),
        ti(
            31, 8, "Review Composition",
            "I will give him living water, and he will not thirst forever.",
            ["Dabo", "ei", "aquam", "vivam,", "et", "non", "sitiet", "in", "aeternum"],
            "1st-conj. future dabo vs. 4th-conj. future sitiet",
        ),
        ti(
            31, 9, "Review Composition",
            "Unless a man is born of the Spirit, he cannot see the kingdom.",
            ["Nisi", "homo", "natus", "fuerit", "ex", "Spiritu,", "non", "potest", "videre", "regnum"],
            "nisi + future perfect + complementary infinitive",
        ),
        ti(
            31, 10, "Review Composition",
            "God sent his Son so that the world might have eternal life.",
            ["Deus", "misit", "Filium", "suum", "ut", "mundus", "habeat", "vitam", "aeternam"],
            "ut + present subjunctive habeat",
        ),
        ti(
            31, 11, "Review Composition",
            "The Son must increase, and wrath must decrease.",
            ["Filium", "oportet", "crescere,", "et", "iram", "oportet", "minui"],
            "oportet + accusative & infinitive + passive infinitive minui",
        ),
        ti(
            31, 12, "Review Composition",
            "The royal official was asking the Savior to come down with us.",
            ["Regulus", "rogabat", "Salvatorem", "ut", "descenderet", "nobiscum"],
            "imperfect subjunctive descenderet + enclitic nobiscum",
        ),
    ],
}

BANNED_PROMPT_RE = re.compile(
    r"\b(what case|what tense|what mood|what grammatical|classify|identify|"
    r"which pair|grammar rule|perfect passive|imperative|subjunctive|"
    r"infinitive|ablative|accusative|genitive|dative|nominative|deponent|"
    r"conjugation|declension|feminine|masculine|neuter|singular|plural)\b",
    re.IGNORECASE,
)


def verify(batch):
    seen_ids = set()
    for lid in range(21, 32):
        key = str(lid)
        assert key in batch, f"Missing lesson {key}"
        exs = batch[key]
        choose_n = sum(1 for e in exs if e["kind"] == "choose")
        tiles_n = sum(1 for e in exs if e["kind"] == "tiles")
        if lid == 31:
            assert len(exs) == 12 and choose_n == 5 and tiles_n == 7, (
                f"Lesson 31 counts wrong: total={len(exs)}, choose={choose_n}, tiles={tiles_n}"
            )
        else:
            assert 8 <= len(exs) <= 10, f"Lesson {lid} total={len(exs)}"
            assert 5 <= choose_n <= 6, f"Lesson {lid} choose={choose_n}"
            assert 3 <= tiles_n <= 4, f"Lesson {lid} tiles={tiles_n}"

        for ex in exs:
            eid = ex["id"]
            assert eid not in seen_ids, f"Duplicate ID: {eid}"
            seen_ids.add(eid)
            assert not BANNED_PROMPT_RE.search(ex["prompt"]), (
                f"Jargon/hint in prompt for {eid}: {ex['prompt']}"
            )
            if ex["kind"] == "choose":
                opts = ex["options"]
                assert len(opts) == 4 and len(set(opts)) == 4, f"Bad options in {eid}"
                assert ex["answer"] in opts, f"Answer not in options in {eid}"
            elif ex["kind"] == "tiles":
                assert sorted(ex["tiles"]) == sorted(ex["target"]), f"Tiles mismatch in {eid}"
                assert ex["tiles"] != ex["target"], f"Tiles not shuffled in {eid}"
            else:
                raise AssertionError(f"Unknown kind in {eid}: {ex['kind']}")

    print(f"ALL CHECKS PASSED: {len(seen_ids)} exercises across Lessons 21-31.")
    for lid in range(21, 32):
        exs = batch[str(lid)]
        c = sum(1 for e in exs if e["kind"] == "choose")
        t = sum(1 for e in exs if e["kind"] == "tiles")
        print(f"  Lesson {lid}: {len(exs)} total ({c} choose, {t} tiles)")


def main():
    verify(BATCH_3)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(BATCH_3, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
