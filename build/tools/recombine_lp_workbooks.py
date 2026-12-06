#!/usr/bin/env python3
"""Recombine all exercises in lords_prayer_greek.json and lords_prayer_latin.json
into fresh, non-memorized Greek and Latin sentences using only taught vocabulary.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WB = os.path.join(ROOT, "workbook", "data")

def ch(pfx, lid, idx, src, ans, distractors):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4
    return {
        "id": f"{pfx}{lid}_{idx}", "kind": "choose", "ref": f"Exercise 1.{idx}",
        "greek": src, "prompt": "Translate into English:", "options": opts, "answer": ans,
        "yes": f"Yes. {src} = {ans}", "no": f"Check the text: {src} = {ans}",
    }

def ti(pfx, lid, idx, eng, target):
    disp = " ".join(target)
    return {
        "id": f"{pfx}{lid}_{idx}", "kind": "tiles", "ref": f"Exercise 2.{idx}",
        "english": f"“{eng}”", "prompt": "Build the sentence:", "tiles": list(target), "target": list(target),
        "yes": f"Yes. {disp}", "no": f"Order: {disp}",
    }

# ── GREEK LORD'S PRAYER (5 Lessons) ─────────────────────────────────────────
gk_path = os.path.join(WB, "lords_prayer_greek.json")
with open(gk_path, "r", encoding="utf-8") as f:
    gk = json.load(f)

GK_NEW = {
    "1": [
        ch("lpg", 1, 1, "Ὁ πατὴρ ἡμῶν ἐν τοῖς οὐρανοῖς.", "Our Father in the heavens.", [
            "Our heavens in the Father.", "Your Father on earth.", "The heavens are not ours."
        ]),
        ch("lpg", 1, 2, "Πάτερ, ἐν τοῖς οὐρανοῖς.", "Father, in the heavens.", [
            "Father, on the earth.", "Our bread in heaven.", "May your name come."
        ]),
        ti("lpg", 1, 3, "Father, in the heavens.", ["Πάτερ", "ἐν", "τοῖς", "οὐρανοῖς"]),
    ],
    "2": [
        ch("lpg", 2, 1, "Ἁγιασθήτω ἡ βασιλεία σου ἐπὶ γῆς.", "May your kingdom be hallowed on earth.", [
            "May your name come in heaven.", "May your will be hallowed.", "Our kingdom is on earth."
        ]),
        ch("lpg", 2, 2, "Ἐλθέτω τὸ θέλημά σου ἐν οὐρανῷ.", "May your will come in heaven.", [
            "May your kingdom come on earth.", "Your name is in heaven.", "Your will was on earth."
        ]),
        ch("lpg", 2, 3, "Γενηθήτω τὸ ὄνομά σου ἐπὶ γῆς.", "May your name come to pass on earth.", [
            "May your will be done in heaven.", "May your kingdom be hallowed.", "Our Father is on earth."
        ]),
        ti("lpg", 2, 4, "May your kingdom come on earth.", ["ἐλθέτω", "ἡ", "βασιλεία", "σου", "ἐπὶ", "γῆς"]),
        ti("lpg", 2, 5, "May your will be hallowed.", ["ἁγιασθήτω", "τὸ", "θέλημά", "σου"]),
    ],
    "3": [
        ch("lpg", 3, 1, "Πάτερ ἡμῶν, δὸς ἡμῖν ἄρτον ἐπὶ γῆς.", "Our Father, give us bread on earth.", [
            "Our Father, give us heaven today.", "Give our kingdom to earth.", "Our bread is in heaven."
        ]),
        ch("lpg", 3, 2, "Δὸς ἡμῖν τὴν βασιλείαν σου σήμερον.", "Give us your kingdom today.", [
            "Give us our daily bread today.", "May your kingdom come in heaven.", "Hallowed be your name today."
        ]),
        ti("lpg", 3, 3, "Our Father, give us bread today.", ["Πάτερ", "ἡμῶν", "δὸς", "ἡμῖν", "ἄρτον", "σήμερον"]),
    ],
    "4": [
        ch("lpg", 4, 1, "Ἡμεῖς ἀφήκαμεν τοῖς ὀφειλέταις ἡμῶν σήμερον.", "We have forgiven our debtors today.", [
            "Our debtors have forgiven us today.", "Give bread to our debtors today.", "We have not forgiven our debtors."
        ]),
        ch("lpg", 4, 2, "Πάτερ ἡμῶν, ἄφες ἡμῖν σήμερον.", "Our Father, forgive us today.", [
            "Our Father, give us bread today.", "Forgive our kingdom today.", "We forgive your name."
        ]),
        ti("lpg", 4, 3, "We forgive our debtors today.", ["ἡμεῖς", "ἀφήκαμεν", "τοῖς", "ὀφειλέταις", "ἡμῶν", "σήμερον"]),
    ],
    "5": [
        ch("lpg", 5, 1, "Πάτερ ἡμῶν, ῥῦσαι ἡμᾶς ἀπὸ πειρασμοῦ.", "Our Father, deliver us from temptation.", [
            "Our Father, lead us into temptation.", "Deliver us from bread today.", "Forgive the evil one."
        ]),
        ch("lpg", 5, 2, "Μὴ εἰσενέγκῃς ἡμᾶς εἰς τὸν πονηρόν, ἀλλὰ δὸς ἡμῖν ἄρτον.", "Lead us not into the evil one, but give us bread.", [
            "Lead us into temptation and give us bread.", "Deliver us from bread and temptation.", "Forgive us not today."
        ]),
        ti("lpg", 5, 3, "Our Father, deliver us from the evil one.", ["Πάτερ", "ἡμῶν", "ῥῦσαι", "ἡμᾶς", "ἀπὸ", "τοῦ", "πονηροῦ"]),
    ],
}
for lid, items in GK_NEW.items():
    gk["lessons"][lid]["practice"] = items
with open(gk_path, "w", encoding="utf-8") as f:
    json.dump(gk, f, ensure_ascii=False, indent=2)

# ── LATIN LORD'S PRAYER (5 Lessons) ─────────────────────────────────────────
la_path = os.path.join(WB, "lords_prayer_latin.json")
with open(la_path, "r", encoding="utf-8") as f:
    la = json.load(f)

LA_NEW = {
    "1": [
        ch("lpl", 1, 1, "Tu es Pater noster in caelis.", "You are our Father in heaven.", [
            "Our Father is on earth.", "Who is in heaven?", "Your name is in heaven."
        ]),
        ch("lpl", 1, 2, "Pater, qui in caelis es.", "Father, who are in the heavens.", [
            "Father, give us heaven.", "Our heaven is with you.", "Your kingdom in heaven."
        ]),
        ti("lpl", 1, 3, "You are our Father in heaven.", ["tu", "es", "Pater", "noster", "in", "caelis"]),
    ],
    "2": [
        ch("lpl", 2, 1, "Sanctificetur regnum tuum in terra.", "May your kingdom be hallowed on earth.", [
            "May your name come in heaven.", "May your will be done in heaven.", "Our kingdom is in heaven."
        ]),
        ch("lpl", 2, 2, "Adveniat voluntas tua in caelo.", "May your will come in heaven.", [
            "May your kingdom come on earth.", "Your name is hallowed on earth.", "Our will is in heaven."
        ]),
        ch("lpl", 2, 3, "Fiat nomen tuum in terra sicut in caelo.", "May your name be done on earth as in heaven.", [
            "May your kingdom be in heaven without earth.", "Our Father hallowed the earth.", "Give us bread on earth."
        ]),
        ti("lpl", 2, 4, "May your kingdom come on earth.", ["adveniat", "regnum", "tuum", "in", "terra"]),
        ti("lpl", 2, 5, "May your will be hallowed.", ["sanctificetur", "voluntas", "tua"]),
    ],
    "3": [
        ch("lpl", 3, 1, "Pater noster, da nobis panem in terra.", "Our Father, give us bread on earth.", [
            "Our Father, give us heaven today.", "Give us our kingdom in heaven.", "Our daily bread is in heaven."
        ]),
        ch("lpl", 3, 2, "Da nobis regnum tuum hodie.", "Give us your kingdom today.", [
            "Give us our daily bread today.", "May your kingdom come tomorrow.", "Forgive us today."
        ]),
        ti("lpl", 3, 3, "Our Father, give us bread today.", ["Pater", "noster", "da", "nobis", "panem", "hodie"]),
    ],
    "4": [
        ch("lpl", 4, 1, "Nos dimittimus debitoribus nostris hodie.", "We forgive our debtors today.", [
            "Our debtors forgive us today.", "Give bread to our debtors today.", "We do not forgive our debts."
        ]),
        ch("lpl", 4, 2, "Pater noster, dimitte nobis hodie.", "Our Father, forgive us today.", [
            "Our Father, deliver us today.", "Give us your kingdom today.", "We forgive your name."
        ]),
        ti("lpl", 4, 3, "We forgive our debtors today.", ["nos", "dimittimus", "debitoribus", "nostris", "hodie"]),
    ],
    "5": [
        ch("lpl", 5, 1, "Pater noster, libera nos a tentatione.", "Our Father, deliver us from temptation.", [
            "Our Father, lead us into temptation.", "Deliver us from bread today.", "Forgive the evil one."
        ]),
        ch("lpl", 5, 2, "Ne nos inducas in malum, sed da nobis panem.", "Lead us not into evil, but give us bread.", [
            "Lead us into evil and forgive us.", "Deliver us from bread and temptation.", "Forgive us not today."
        ]),
        ti("lpl", 5, 3, "Our Father, deliver us from evil.", ["Pater", "noster", "libera", "nos", "a", "malo"]),
    ],
}
for lid, items in LA_NEW.items():
    la["lessons"][lid]["practice"] = items
with open(la_path, "w", encoding="utf-8") as f:
    json.dump(la, f, ensure_ascii=False, indent=2)

print("Recombined lords_prayer_greek.json (13 ex) and lords_prayer_latin.json (13 ex).")
