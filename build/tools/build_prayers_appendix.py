#!/usr/bin/env python3
"""
Build the 5-chapter 'Prayers & Creeds' Early Christian Appendix book for Gallicantus Study Bible:
  Ch. 1: The Lord's Prayer (Matthew 6:9–13, Greek + English)
  Ch. 2: The Nicene-Constantinopolitan Creed (381 AD, Greek + English)
  Ch. 3: The Magnificat (Luke 1:46–55, Greek + English)
  Ch. 4: The Nunc Dimittis (Luke 2:29–32, Greek + English)
  Ch. 5: Psalm 23 / LXX Psalm 22 ("The Lord Is My Shepherd", Greek + English)
"""
import json
import os
import sys

sys.path.insert(0, "/Users/babble/.gemini/antigravity/scratch/gallicantus-classics/build")
import build_classics as bc

GAL_ROOT = "/Users/babble/.gemini/antigravity/scratch/septuagint-workbook"
GAL_DATA = f"{GAL_ROOT}/data"
OUT_DIR = f"{GAL_DATA}/Prayers"

NICENE_CREED = [
    ("1", "Πιστεύομεν εἰς ἕνα Θεόν, Πατέρα παντοκράτορα, ποιητὴν οὐρανοῦ καὶ γῆς, ὁρατῶν τε πάντων καὶ ἀοράτων.",
     "We believe in one God, the Father Almighty, Maker of heaven and earth, and of all things visible and invisible."),
    ("2", "Καὶ εἰς ἕνα Κύριον Ἰησοῦν Χριστόν, τὸν Υἱὸν τοῦ Θεοῦ τὸν μονογενῆ, τὸν ἐκ τοῦ Πατρὸς γεννηθέντα πρὸ πάντων τῶν αἰώνων·",
     "And in one Lord Jesus Christ, the only-begotten Son of God, begotten of the Father before all ages;"),
    ("3", "φῶς ἐκ φωτός, Θεὸν ἀληθινὸν ἐκ Θεοῦ ἀληθινοῦ, γεννηθέντα, οὐ ποιηθέντα, ὁμοούσιον τῷ Πατρί, δι’ οὗ τὰ πάντα ἐγένετο.",
     "Light of Light, true God of true God, begotten, not made, of one essence with the Father, through whom all things were made."),
    ("4", "Τὸν δι’ ἡμᾶς τοὺς ἀνθρώπους καὶ διὰ τὴν ἡμετέραν σωτηρίαν κατελθόντα ἐκ τῶν οὐρανῶν καὶ σαρκωθέντα ἐκ Πνεύματος Ἁγίου καὶ Μαρίας τῆς παρθένου καὶ ἐνανθρωπήσαντα.",
     "Who for us men and for our salvation came down from heaven, and was incarnate by the Holy Spirit and the Virgin Mary, and became man."),
    ("5", "Σταυρωθέντα τε ὑπὲρ ἡμῶν ἐπὶ Ποντίου Πιλάτου, καὶ παθόντα καὶ ταφέντα.",
     "And was crucified for us under Pontius Pilate, and suffered and was buried."),
    ("6", "Καὶ ἀναστάντα τῇ τρίτῃ ἡμέρᾳ κατὰ τὰς Γραφάς.",
     "And rose again on the third day according to the Scriptures."),
    ("7", "Καὶ ἀνελθόντα εἰς τοὺς οὐρανοὺς καὶ καθεζόμενον ἐκ δεξιῶν τοῦ Πατρός.",
     "And ascended into heaven, and sits at the right hand of the Father."),
    ("8", "Καὶ πάλιν ἐρχόμενον μετὰ δόξης κρῖναι ζῶντας καὶ νεκρούς, οὗ τῆς βασιλείας οὐκ ἔσται τέλος.",
     "And shall come again with glory to judge the living and the dead, whose kingdom shall have no end."),
    ("9", "Καὶ εἰς τὸ Πνεῦμα τὸ Ἅγιον, τὸ κύριον, τὸ ζωοποιόν, τὸ ἐκ τοῦ Πατρὸς ἐκπορευόμενον, τὸ σὺν Πατρὶ καὶ Υἱῷ συμπροσκυνούμενον καὶ συνδοξαζόμενον, τὸ λαλῆσαν διὰ τῶν προφητῶν.",
     "And in the Holy Spirit, the Lord, the Giver of life, who proceeds from the Father, who with the Father and the Son is worshiped and glorified, who spoke through the prophets."),
    ("10", "Εἰς μίαν, ἁγίαν, καθολικὴν καὶ ἀποστολικὴν Ἐκκλησίαν. Ὁμολογοῦμεν ἓν βάπτισμα εἰς ἄφεσιν ἁμαρτιῶν. Προσδοκῶμεν ἀνάστασιν νεκρῶν, καὶ ζωὴν τοῦ μέλλοντος αἰῶνος. Ἀμήν.",
     "In one, holy, catholic, and apostolic Church. We confess one baptism for the forgiveness of sins. We look for the resurrection of the dead, and the life of the age to come. Amen."),
]


def slice_verses(book_id, ch, start_v, end_v):
    rows = json.load(open(f"{GAL_DATA}/{book_id}/{ch}.json", encoding="utf-8"))
    out = []
    for r in rows:
        try:
            vn = int(str(r[0]).rstrip("abc"))
        except ValueError:
            continue
        if start_v <= vn <= end_v:
            out.append(r)
    return out


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    _, _, _, _, _, _, _, tag_grc = bc.build_greek_tagger()

    # Ch 1: Lord's Prayer (Matt 6:9–13)
    ch1 = slice_verses("Matt", 6, 9, 13)
    json.dump(ch1, open(f"{OUT_DIR}/1.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Ch 2: Nicene Creed (tagged)
    ch2 = []
    tagged, total = 0, 0
    for sn, grc, eng in NICENE_CREED:
        gtoks = []
        for w, after in bc.tokenize_text(grc, is_greek=True):
            total += 1
            surf = w + (after or "").strip()
            res = tag_grc(w)
            if res is not None:
                tagged += 1
                gtoks.append([surf, res[0], res[1]])
            else:
                gtoks.append([surf, -1, 0])
        ch2.append([sn, gtoks, eng])
    json.dump(ch2, open(f"{OUT_DIR}/2.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Ch 3: Magnificat (Luke 1:46–55)
    ch3 = slice_verses("Luke", 1, 46, 55)
    json.dump(ch3, open(f"{OUT_DIR}/3.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Ch 4: Nunc Dimittis (Luke 2:29–32)
    ch4 = slice_verses("Luke", 2, 29, 32)
    json.dump(ch4, open(f"{OUT_DIR}/4.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Ch 5: Psalm 23 / LXX Psalm 22
    ch5 = json.load(open(f"{GAL_DATA}/Ps/22.json", encoding="utf-8"))
    json.dump(ch5, open(f"{OUT_DIR}/5.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    # Update books.json
    bpath = f"{GAL_DATA}/books.json"
    books = json.load(open(bpath, encoding="utf-8"))
    books = [b for b in books if b["id"] != "Prayers"]
    # Insert Prayers right before Didache
    did_idx = next((i for i, b in enumerate(books) if b["id"] == "Didache"), len(books))
    books.insert(did_idx, {
        "id": "Prayers",
        "name": "Prayers & Creeds",
        "chapters": [1, 2, 3, 4, 5],
        "en": True,
        "af": True,
    })
    json.dump(books, open(bpath, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))

    print(f"Built Prayers & Creeds (5 chapters): Ch1={len(ch1)}v, Ch2(Nicene)={tagged}/{total} tagged ({100*tagged/total:.1f}%), Ch3={len(ch3)}v, Ch4={len(ch4)}v, Ch5={len(ch5)}v.")


if __name__ == "__main__":
    main()
