#!/usr/bin/env python3
"""Replace verbatim John 1 exercises in workbook/data/latin_unit1.json with fresh,
grammatically accurate Latin recombinations across all 20 lessons so learners must
actually read Latin forms and endings rather than guess from Bible memory.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATH = os.path.join(ROOT, "workbook", "data", "latin_unit1.json")

def ch(lid, idx, lat, ans, distractors, note=None):
    opts = [ans] + list(distractors)
    assert len(opts) == 4 and len(set(opts)) == 4, f"Bad options in l{lid}_{idx}: {opts}"
    return {
        "id": f"l{lid}_{idx}",
        "kind": "choose",
        "ref": f"Exercise 1.{idx}",
        "greek": lat,
        "prompt": "Translate into English:",
        "options": opts,
        "answer": ans,
        "yes": f"Yes. {lat} = {ans}" + (f" ({note})" if note else ""),
        "no": f"Check the Latin: {lat} = {ans}" + (f" ({note})" if note else ""),
    }

def ti(lid, idx, eng, target, clauses=None):
    sent = " ".join(target)
    if not sent.endswith((".", "?", "!")):
        disp = sent + "."
    else:
        disp = sent
    item = {
        "id": f"l{lid}_{idx}",
        "kind": "tiles",
        "ref": f"Exercise 2.{idx}",
        "english": f"“{eng}”",
        "prompt": "Translate into Latin:",
        "tiles": list(target),
        "target": list(target),
        "yes": f"Yes. {disp}",
        "no": f"Order: {disp}",
    }
    if clauses:
        item["clauses"] = clauses
    return item

# Fresh, non-memorized recombinations strictly using cumulative vocabulary per lesson
NEW_PRACTICE = {
    "1": [
        ch(1, 1, "In principio erat Deus.", "In the beginning was God.", [
            "In the beginning was the Word.",
            "God was with the Word.",
            "This was in the beginning.",
        ]),
        ch(1, 2, "Hoc Verbum erat apud Deum.", "This Word was with God.", [
            "God was with this Word.",
            "This was in the beginning with God.",
            "The Word was God.",
        ]),
        ch(1, 3, "Apud Deum erat in principio.", "It was with God in the beginning.", [
            "God was in the beginning.",
            "In the beginning was the Word.",
            "And the Word was God.",
        ]),
        ch(1, 4, "Deus erat in principio, et hoc erat Verbum.", "God was in the beginning, and this was the Word.", [
            "The Word was in the beginning, and this was God.",
            "In the beginning was the Word, and the Word was with God.",
            "This was with God in the beginning.",
        ]),
        ch(1, 5, "Et hoc Verbum erat Deus.", "And this Word was God.", [
            "And God was with this Word.",
            "And this was in the beginning.",
            "And the Word was in the beginning.",
        ]),
        ti(1, 6, "In the beginning was God.", ["in", "principio", "erat", "Deus"]),
        ti(1, 7, "This Word was with God.", ["hoc", "Verbum", "erat", "apud", "Deum"]),
        ti(1, 8, "And this was in the beginning.", ["et", "hoc", "erat", "in", "principio"]),
        ti(1, 9, "God was with the Word.", ["Deus", "erat", "apud", "Verbum"]),
    ],
    "2": [
        ch(2, 1, "Vita erat in principio apud Deum.", "Life was in the beginning with God.", [
            "The Word was in the beginning with God.",
            "The light was the life of men.",
            "All things were made through life.",
        ]),
        ch(2, 2, "Sine Verbo factum est nihil.", "Without the Word nothing was made.", [
            "Through the Word all things were made.",
            "Nothing was in the Word.",
            "Without God the Word was not made.",
        ]),
        ch(2, 3, "Lux hominum erat apud Deum.", "The light of men was with God.", [
            "The life of God was in men.",
            "Men were in the light of God.",
            "The light was made by men.",
        ]),
        ch(2, 4, "Omnia per Deum facta sunt.", "All things were made through God.", [
            "God was made through all things.",
            "Nothing was made through God.",
            "All things were in God.",
        ]),
        ch(2, 5, "Quod per ipsum factum est, vita erat.", "What was made through him was life.", [
            "All things that were made were light.",
            "Without him nothing was life.",
            "He was made through life.",
        ]),
        ti(2, 6, "Without the Word nothing was made.", ["sine", "Verbo", "factum", "est", "nihil"]),
        ti(2, 7, "All things were made through God.", ["omnia", "per", "Deum", "facta", "sunt"]),
        ti(2, 8, "Life was in the Word.", ["vita", "erat", "in", "Verbo"]),
        ti(2, 9, "The light of men was with God.", ["lux", "hominum", "erat", "apud", "Deum"]),
    ],
    "3": [
        ch(3, 1, "Homo missus a Deo non erat lux.", "The man sent from God was not the light.", [
            "The light was sent from God to men.",
            "The man sent from God shone in the darkness.",
            "God sent the light to the man.",
        ]),
        ch(3, 2, "In tenebris lucet vita hominum.", "The life of men shines in the darkness.", [
            "The darkness shines in the life of men.",
            "The darkness comprehended the light of men.",
            "Life was not in the darkness.",
        ]),
        ch(3, 3, "Tenebræ Verbum non comprehenderunt.", "The darkness did not comprehend the Word.", [
            "The Word did not comprehend the darkness.",
            "The darkness was made through the Word.",
            "The Word was not in the darkness.",
        ]),
        ch(3, 4, "Fuit homo apud Deum, cui nomen erat Joannes.", "There was a man with God, whose name was John.", [
            "John was the name of the light of God.",
            "There was a man sent from John to God.",
            "God was the name of the man John.",
        ]),
        ch(3, 5, "Sine Deo nihil lucet in tenebris.", "Without God nothing shines in the darkness.", [
            "Without the darkness nothing shines in God.",
            "Through God all things are in darkness.",
            "God does not shine without light.",
        ]),
        ti(3, 6, "The man was not the light.", ["homo", "non", "erat", "lux"]),
        ti(3, 7, "The light of men shines in the darkness.", ["lux", "hominum", "in", "tenebris", "lucet"]),
        ti(3, 8, "The darkness did not comprehend the Word.", ["tenebræ", "Verbum", "non", "comprehenderunt"]),
        ti(3, 9, "John was a man sent from God.", ["Joannes", "fuit", "homo", "missus", "a", "Deo"]),
    ],
    "4": [
        ch(4, 1, "Hic homo venit a Deo ut omnes crederent.", "This man came from God so that all might believe.", [
            "All men came from God to believe this man.",
            "This man did not believe God.",
            "He came into the darkness without a witness.",
        ]),
        ch(4, 2, "Non erat Joannes lux, sed venit de lumine.", "John was not the light, but he came concerning the light.", [
            "John was the light, and he came to all men.",
            "The light was not John, but darkness.",
            "John did not come concerning the light.",
        ]),
        ch(4, 3, "Ille testimonium perhiberet de Verbo Dei.", "That man was to bear witness concerning the Word of God.", [
            "The Word of God bore witness concerning that man.",
            "All men believed without witness.",
            "He came from the Word into darkness.",
        ]),
        ch(4, 4, "Per illum hominem omnes in tenebris crederent.", "Through that man all in the darkness might believe.", [
            "Through the darkness all men believed him.",
            "That man did not believe all things.",
            "All men were sent through him.",
        ]),
        ch(4, 5, "Venit hoc Verbum, sed tenebræ non crederent.", "This Word came, but the darkness would not believe.", [
            "The darkness came, and the Word believed.",
            "This Word did not come into the darkness.",
            "All believed this Word in the beginning.",
        ]),
        ti(4, 6, "John was not the light.", ["Joannes", "non", "erat", "lux"]),
        ti(4, 7, "This man came from God.", ["hic", "homo", "venit", "a", "Deo"]),
        ti(4, 8, "That all might believe through the Word.", ["ut", "omnes", "crederent", "per", "Verbum"]),
        ti(4, 9, "But he came for a witness.", ["sed", "venit", "in", "testimonium"]),
    ],
    "5": [
        ch(5, 1, "Homo non cognovit Deum, sed Deus cognovit hominem.", "Man did not know God, but God knew man.", [
            "God did not know man, but man knew God.",
            "Man knew the world, and the world knew God.",
            "God was not known by the light.",
        ], "notice nominative vs. accusative: homo/hominem, Deus/Deum"),
        ch(5, 2, "Lux vera illuminat omnes qui in mundo sunt.", "The true light enlightens all who are in the world.", [
            "The world enlightens the true light.",
            "The true light was made by the world.",
            "All who are in the world knew the light.",
        ]),
        ch(5, 3, "Mundus per Verbum factus est, sed Verbum non recepit.", "The world was made through the Word, but did not receive the Word.", [
            "The Word was made through the world and received it.",
            "Nothing in the world was made through the Word.",
            "The Word did not know the world.",
        ]),
        ch(5, 4, "Sui non cognoverunt eum, quia in tenebris erant.", "His own did not know him, because they were in darkness.", [
            "He did not know his own in the darkness.",
            "His own received him in the light.",
            "Because he was in darkness, he came to his own.",
        ]),
        ch(5, 5, "In mundum venit lux vera ut omnes illuminaret.", "The true light came into the world to enlighten all.", [
            "The world came into the true light.",
            "The true light left the world in darkness.",
            "All men came into the world without light.",
        ]),
        ti(5, 6, "God knew the man.", ["Deus", "cognovit", "hominem"]),
        ti(5, 7, "The man did not know God.", ["homo", "non", "cognovit", "Deum"]),
        ti(5, 8, "The true light enlightens the world.", ["lux", "vera", "illuminat", "mundum"]),
        ti(5, 9, "His own did not receive him.", ["sui", "eum", "non", "receperunt"]),
    ],
    "6": [
        ch(6, 1, "Deus dedit hominibus potestatem in nomine Verbi.", "God gave men power in the name of the Word.", [
            "Men gave God power in his name.",
            "The Word received power from men.",
            "In the name of men God was born.",
        ]),
        ch(6, 2, "Quotquot credunt in Deo, filii Dei fiunt.", "As many as believe in God become sons of God.", [
            "Only a few who believe become sons of men.",
            "The sons of God do not believe in his name.",
            "God gave power to those who did not believe.",
        ]),
        ch(6, 3, "Non ex voluntate hominis, sed ex Deo natus est.", "He was born not of the will of man, but of God.", [
            "He was born of the will of man and not of God.",
            "The will of God was born from flesh.",
            "Man received the will of God.",
        ]),
        ch(6, 4, "His qui Verbum receperunt, dedit vitam.", "To those who received the Word, he gave life.", [
            "Those who gave life received the Word.",
            "The Word did not receive those who believed.",
            "He gave the world to those who did not receive him.",
        ]),
        ch(6, 5, "Neque ex carne neque ex mundo venit lux vera.", "Neither from flesh nor from the world comes the true light.", [
            "Both from flesh and from the world comes the light.",
            "The true light was born from the will of man.",
            "Flesh and the world received the true light.",
        ]),
        ti(6, 6, "He gave them power.", ["dedit", "eis", "potestatem"]),
        ti(6, 7, "They were born of God.", ["ex", "Deo", "nati", "sunt"]),
        ti(6, 8, "Those who believe in his name.", ["qui", "credunt", "in", "nomine", "ejus"]),
        ti(6, 9, "Not of the will of man.", ["non", "ex", "voluntate", "viri"]),
    ],
    "7": [
        ch(7, 1, "Gloriam Patris vidimus in Verbo ejus.", "We saw the glory of the Father in his Word.", [
            "The Father saw our glory in the world.",
            "We did not see the Word of the Father.",
            "His glory dwelt in the darkness.",
        ]),
        ch(7, 2, "Verbum plenum veritatis habitavit in mundo.", "The Word full of truth dwelt in the world.", [
            "The world full of truth dwelt in the Word.",
            "Truth did not dwell in the flesh.",
            "The Word became darkness among us.",
        ]),
        ch(7, 3, "Joannes clamat et de gloria Dei testimonium perhibet.", "John cries out and bears witness concerning the glory of God.", [
            "God cries out concerning the glory of John.",
            "John saw the darkness and did not speak.",
            "We cried out to John concerning the truth.",
        ]),
        ch(7, 4, "Unigenitus a Patre venit plenum gratiæ.", "The only-begotten came from the Father full of grace.", [
            "The Father came from the only-begotten without grace.",
            "Grace came from men to the Father.",
            "We dwelt with the Father in the beginning.",
        ]),
        ch(7, 5, "In nobis habitavit lux, et vidimus veritatem.", "The light dwelt in us, and we saw the truth.", [
            "We dwelt in the darkness and saw no light.",
            "The truth dwelt in flesh without grace.",
            "The light saw us and departed.",
        ]),
        ti(7, 6, "We saw the glory of God.", ["vidimus", "gloriam", "Dei"]),
        ti(7, 7, "The Word dwelt in us.", ["Verbum", "habitavit", "in", "nobis"]),
        ti(7, 8, "Full of grace and truth.", ["plenum", "gratiæ", "et", "veritatis"]),
        ti(7, 9, "John bears witness concerning him.", ["Joannes", "testimonium", "perhibet", "de", "ipso"]),
    ],
    "8": [
        ch(8, 1, "Lex per Moysen data est, sed gratia per Christum venit.", "The law was given through Moses, but grace came through Christ.", [
            "Grace was given through Moses, and the law through Christ.",
            "Moses gave grace and truth to Christ.",
            "Neither law nor grace came through Moses.",
        ]),
        ch(8, 2, "Nos omnes de gratia ejus accepimus.", "We all have received from his grace.", [
            "He received all grace from us.",
            "None of us received from his fullness.",
            "Moses received the law from us.",
        ]),
        ch(8, 3, "Qui post Joannem venit, prior Joanne erat.", "He who comes after John was before John.", [
            "John came after him and was before him.",
            "He who was before John did not come.",
            "John was greater than the one who came after him.",
        ]),
        ch(8, 4, "Veritas non per legem, sed per Jesum Christum facta est.", "Truth came not through the law, but through Jesus Christ.", [
            "The law came through Jesus Christ without truth.",
            "Moses made truth through the law.",
            "Jesus Christ received the law from truth.",
        ]),
        ch(8, 5, "Ante me factus est, quia in principio apud Deum erat.", "He was made before me, because in the beginning he was with God.", [
            "I was made before him because I was in the world.",
            "He came after me and was not with God.",
            "In the beginning he came after Moses.",
        ]),
        ti(8, 6, "The law was given through Moses.", ["lex", "per", "Moysen", "data", "est"]),
        ti(8, 7, "Grace and truth came through Jesus Christ.", ["gratia", "et", "veritas", "per", "Jesum", "Christum", "facta", "est"]),
        ti(8, 8, "We all have received from his fullness.", ["de", "plenitudine", "ejus", "nos", "omnes", "accepimus"]),
        ti(8, 9, "Because he was before me.", ["quia", "prior", "me", "erat"]),
    ],
    "9": [
        ch(9, 1, "Nemo hominum vidit Patrem umquam.", "No one of men has ever seen the Father.", [
            "The Father has never seen any man.",
            "All men have seen the Father.",
            "John saw the Father in Jerusalem.",
        ]),
        ch(9, 2, "Filius, qui apud Patrem est, nobis veritatem enarravit.", "The Son, who is with the Father, declared the truth to us.", [
            "The Father declared the Son to the priests.",
            "We declared the truth to the Son.",
            "The priests who were in Jerusalem declared the Father.",
        ]),
        ch(9, 3, "Sacerdotes et Levitæ ad Joannem venerunt ab Jerosolymis.", "Priests and Levites came to John from Jerusalem.", [
            "John sent priests and Levites to Jerusalem.",
            "The Jews came to the Father from John.",
            "Priests and Levites did not know Jerusalem.",
        ]),
        ch(9, 4, "Interrogaverunt Joannem sacerdotes: Quis es tu?", "The priests asked John: Who are you?", [
            "John asked the priests: Who are you?",
            "The priests told John who he was.",
            "John sent the priests to ask the Jews.",
        ]),
        ch(9, 5, "Hoc testimonium de Filio Dei enarravit Joannes.", "John declared this witness concerning the Son of God.", [
            "The Son of God declared this witness concerning John.",
            "The Levites bore witness concerning the Father.",
            "No one declared the witness of John.",
        ]),
        ti(9, 6, "No one has ever seen God.", ["Deum", "nemo", "vidit", "umquam"]),
        ti(9, 7, "The Jews sent priests to him.", ["miserunt", "Judæi", "sacerdotes", "ad", "eum"]),
        ti(9, 8, "Who are you?", ["tu", "quis", "es"]),
        ti(9, 9, "The only-begotten Son declared him.", ["unigenitus", "Filius", "ipse", "enarravit"]),
    ],
    "10": [
        ch(10, 1, "Verbum, per quod mundus factus est, caro factum est.", "The Word, through whom the world was made, became flesh.", [
            "The world, through which the Word was made, became light.",
            "Flesh made the Word in the beginning.",
            "The Word did not become flesh in the world.",
        ]),
        ch(10, 2, "Lux vera, quam tenebræ non comprehenderunt, in nobis habitavit.", "The true light, which the darkness did not grasp, dwelt in us.", [
            "The darkness, which grasped the light, dwelt in us.",
            "We did not grasp the darkness in the world.",
            "The true light did not dwell among men.",
        ]),
        ch(10, 3, "Joannes, missus a Deo, non erat lux, sed testis luminis.", "John, sent from God, was not the light, but a witness of the light.", [
            "John was the light sent to witness to God.",
            "God sent the light to witness to John.",
            "John was sent by the priests from Jerusalem.",
        ]),
        ch(10, 4, "Quia lex per Moysen data est, gratiam per Christum accepimus.", "Whereas the law was given through Moses, we received grace through Christ.", [
            "We received the law through Christ and grace through Moses.",
            "Moses gave us grace and truth in the beginning.",
            "Neither law nor grace was given to men.",
        ]),
        ch(10, 5, "Deum nemo vidit, sed Filius Patrem nobis enarravit.", "No one has seen God, but the Son declared the Father to us.", [
            "No one saw the Son, so the Father declared him.",
            "The priests saw God and declared him to John.",
            "We saw God before the Son came.",
        ]),
        ti(10, 6, "The Word became flesh and dwelt in us.", ["Verbum", "caro", "factum", "est", "et", "habitavit", "in", "nobis"]),
        ti(10, 7, "The world did not know the true light.", ["mundus", "lucem", "veram", "non", "cognovit"]),
        ti(10, 8, "To those who believe he gave power.", ["his", "qui", "credunt", "dedit", "potestatem"]),
        ti(10, 9, "We saw the glory of the Son of God.", ["vidimus", "gloriam", "Filii", "Dei"]),
    ],
    "11": [
        ch(11, 1, "Confessus est Joannes et non negavit veritatem.", "John confessed and did not deny the truth.", [
            "John denied the truth and did not confess.",
            "The priests confessed that John was the Christ.",
            "John refused to answer those who sent him.",
        ]),
        ch(11, 2, "Tu non es Christus, neque propheta es.", "You are not the Christ, nor are you a prophet.", [
            "I am the Christ and a prophet.",
            "Are you the Christ or a prophet?",
            "He confessed that he was a prophet.",
        ]),
        ch(11, 3, "Quid respondes his qui nos miserunt?", "What do you answer to those who sent us?", [
            "Who sent us to answer you?",
            "Why did you send those who answered us?",
            "What did they say about themselves?",
        ]),
        ch(11, 4, "Ego non sum Elias, respondit Joannes sacerdotibus.", "I am not Elijah, John answered the priests.", [
            "The priests answered John: You are Elijah.",
            "Elijah answered that he was not John.",
            "John asked the priests if they were Elijah.",
        ]),
        ch(11, 5, "Dic nobis quis es, ut responsum Patris demus.", "Tell us who you are, so that we may give an answer of the Father.", [
            "We tell you who we are without an answer.",
            "Do not tell us who sent you.",
            "Give us power so that we may deny him.",
        ]),
        ti(11, 6, "I am not the Christ.", ["non", "sum", "ego", "Christus"]),
        ti(11, 7, "He confessed and did not deny.", ["confessus", "est", "et", "non", "negavit"]),
        ti(11, 8, "What do you say about yourself?", ["quid", "dicis", "de", "teipso"]),
        ti(11, 9, "Are you a prophet? He answered: No.", ["propheta", "es", "tu", "respondit", "Non"]),
    ],
    "12": [
        ch(12, 1, "Vox prophetæ in deserto clamat: Dirigite viam Dei.", "The voice of the prophet cries in the wilderness: Make straight the way of God.", [
            "The Lord cries in the wilderness to the prophet.",
            "The Pharisees made straight the way in the desert.",
            "Isaiah did not speak concerning the way of the Lord.",
        ]),
        ch(12, 2, "Qui ab Jerosolymis missi fuerant, Joannem interrogaverunt.", "Those who had been sent from Jerusalem questioned John.", [
            "John questioned those who sent him from the desert.",
            "The Pharisees were sent by John to Jerusalem.",
            "No one had been sent from the Pharisees.",
        ]),
        ch(12, 3, "Si tu non es propheta, quid ergo in deserto clamas?", "If you are not a prophet, why then do you cry in the wilderness?", [
            "Because you are a prophet, you baptize in the wilderness.",
            "If you are the Christ, do not cry in the wilderness.",
            "Why did Isaiah baptize in the wilderness?",
        ]),
        ch(12, 4, "Sicut dixit Isaias, viam Domini dirigimus.", "Just as Isaiah said, we make straight the way of the Lord.", [
            "Isaiah said that no one makes straight the way.",
            "The Lord said to Isaiah: Baptize in the desert.",
            "Just as John said, the Pharisees came.",
        ]),
        ti(12, 5, "I am the voice of one crying in the wilderness.", ["ego", "vox", "clamantis", "in", "deserto"]),
        ti(12, 6, "Make straight the way of the Lord.", ["dirigite", "viam", "Domini"]),
        ti(12, 7, "Why then do you baptize?", ["quid", "ergo", "baptizas"]),
        ti(12, 8, "Those who had been sent were from the Pharisees.", ["qui", "missi", "fuerant", "erant", "ex", "pharisæis"]),
    ],
    "13": [
        ch(13, 1, "Joannes in aqua baptizat, sed quem vos nescitis apud vos stat.", "John baptizes in water, but the one whom you do not know stands among you.", [
            "You know the one who baptizes in water.",
            "John stands in Bethania and does not baptize.",
            "He who comes after John does not know you.",
        ]),
        ch(13, 2, "Non sum dignus ut nomen Domini enarrem.", "I am not worthy to declare the name of the Lord.", [
            "I am worthy to untie his sandal.",
            "The Lord is not worthy of our witness.",
            "No one is worthy to baptize in water.",
        ]),
        ch(13, 3, "Trans Jordanem in Bethania hæc verba dixit Joannes.", "Across the Jordan in Bethany John spoke these words.", [
            "In Jerusalem John spoke these words to the Pharisees.",
            "These things were done before John came to the Jordan.",
            "The priests baptized across the Jordan.",
        ]),
        ch(13, 4, "Medius vestrum stetit Filius Dei, et eum non cognovistis.", "In the midst of you stood the Son of God, and you did not know him.", [
            "We stood in the midst of the Jordan and knew him.",
            "The Son of God did not stand among you.",
            "You knew him who stood in the wilderness.",
        ]),
        ti(13, 5, "I baptize in water.", ["ego", "baptizo", "in", "aqua"]),
        ti(13, 6, "In the midst of you stood one whom you do not know.", ["medius", "vestrum", "stetit", "quem", "vos", "nescitis"]),
        ti(13, 7, "I am not worthy.", ["ego", "non", "sum", "dignus"]),
        ti(13, 8, "These things were done in Bethany across the Jordan.", ["hæc", "in", "Bethania", "facta", "sunt", "trans", "Jordanem"]),
    ],
    "14": [
        ch(14, 1, "Agnus Dei peccatum mundi tollit.", "The Lamb of God takes away the sin of the world.", [
            "The world takes away the Lamb of God.",
            "The sin of the world overcame the Lamb.",
            "John takes away sin in water.",
        ]),
        ch(14, 2, "Altera die vidit populus Jesum in deserto venientem.", "The next day the people saw Jesus coming in the wilderness.", [
            "Jesus saw John coming from Jerusalem.",
            "The next day John left the wilderness.",
            "No one saw Jesus coming to the Jordan.",
        ]),
        ch(14, 3, "Nescivi eum, sed in aqua baptizavi ut manifestetur.", "I did not know him, but I baptized in water so that he might be revealed.", [
            "I knew him before I baptized in water.",
            "I baptized in water so that I might be revealed to Israel.",
            "Israel knew him without John’s witness.",
        ]),
        ch(14, 4, "Ecce vir qui post me venit, quia prior me erat.", "Behold the man who comes after me, because he was before me.", [
            "Behold the man who came before me into Egypt.",
            "He who comes after me was not before me.",
            "Behold John, who came before Jesus.",
        ]),
        ti(14, 5, "Behold the Lamb of God.", ["ecce", "agnus", "Dei"]),
        ti(14, 6, "Who takes away the sin of the world.", ["qui", "tollit", "peccatum", "mundi"]),
        ti(14, 7, "And I did not know him.", ["et", "ego", "nesciebam", "eum"]),
        ti(14, 8, "So that he might be revealed in Israel.", ["ut", "manifestetur", "in", "Israël"]),
    ],
    "15": [
        ch(15, 1, "Spiritus Sanctus de cælo descendit et super Jesum mansit.", "The Holy Spirit came down from heaven and remained upon Jesus.", [
            "Jesus came down from heaven and remained upon John.",
            "The Spirit did not remain upon him.",
            "A dove remained in the wilderness with John.",
        ]),
        ch(15, 2, "Qui me misit baptizare in aqua, ipse mihi veritatem dixit.", "He who sent me to baptize in water, he himself told me the truth.", [
            "I sent him to baptize in the Holy Spirit.",
            "He who baptizes in water did not send me.",
            "I told him who sent me what I saw.",
        ]),
        ch(15, 3, "Non in aqua tantum, sed in Spiritu Sancto hic baptizat.", "Not in water only, but in the Holy Spirit this one baptizes.", [
            "This one baptizes in water and not in the Spirit.",
            "John baptizes in the Holy Spirit.",
            "No one baptizes in the Holy Spirit.",
        ]),
        ch(15, 4, "Vidi et testimonium perhibui quod Jesus est Filius Dei.", "I saw and bore witness that Jesus is the Son of God.", [
            "Jesus saw and bore witness that John is a prophet.",
            "I did not see, yet I bore witness.",
            "The Spirit bore witness that John is the Son of God.",
        ]),
        ti(15, 5, "The Spirit came down from heaven.", ["Spiritus", "descendit", "de", "cælo"]),
        ti(15, 6, "And he remained upon him.", ["et", "mansit", "super", "eum"]),
        ti(15, 7, "This one baptizes in the Holy Spirit.", ["hic", "baptizat", "in", "Spiritu", "Sancto"]),
        ti(15, 8, "I saw and bore witness that this is the Son of God.", ["vidi", "et", "testimonium", "perhibui", "quia", "hic", "est", "Filius", "Dei"]),
    ],
    "16": [
        ch(16, 1, "Duo discipuli Joannis audierunt eum et Jesum secuti sunt.", "Two disciples of John heard him and followed Jesus.", [
            "Jesus heard two disciples and followed John.",
            "John followed two disciples of Jesus.",
            "Two Pharisees heard Jesus and did not follow.",
        ]),
        ch(16, 2, "Conversus Jesus vidit discipulos sequentes se.", "Turning around, Jesus saw the disciples following him.", [
            "The disciples turned around and saw John.",
            "Jesus followed the disciples into the wilderness.",
            "Turning around, John asked: What do you seek?",
        ]),
        ch(16, 3, "Dixerunt discipuli: Rabbi, ubi manes?", "The disciples said: Rabbi, where are you staying?", [
            "Jesus said to the disciples: Where do you live?",
            "The disciples asked: Who are you seeking?",
            "Rabbi, why do you follow us?",
        ]),
        ch(16, 4, "Quid quæritis apud me? interrogavit eos Jesus.", "What do you seek with me? Jesus asked them.", [
            "They asked Jesus: What do you seek?",
            "Where do you dwell? Jesus asked John.",
            "They did not answer what they sought.",
        ]),
        ti(16, 5, "Two disciples followed Jesus.", ["duo", "discipuli", "secuti", "sunt", "Jesum"]),
        ti(16, 6, "What do you seek?", ["quid", "quæritis"]),
        ti(16, 7, "Rabbi, where do you dwell?", ["Rabbi", "ubi", "habitas"]),
        ti(16, 8, "They heard him speaking.", ["audierunt", "eum", "loquentem"]),
    ],
    "17": [
        ch(17, 1, "Venite mecum et videte ubi Filius Dei maneat.", "Come with me and see where the Son of God stays.", [
            "Go away and do not see where he stays.",
            "They came and did not find where he stayed.",
            "Stay with John until the tenth hour.",
        ]),
        ch(17, 2, "Apud Jesum manserunt discipuli die illo.", "The disciples stayed with Jesus that day.", [
            "Jesus stayed with John for ten days.",
            "The disciples left Jesus at the tenth hour.",
            "Andrew stayed in Jerusalem that day.",
        ]),
        ch(17, 3, "Andreas fratrem suum Simonem invenit et ei dixit: Invenimus Christum.", "Andrew found his brother Simon and told him: We have found the Christ.", [
            "Simon found Andrew and told him about John.",
            "Andrew did not find his brother that day.",
            "Simon told Jesus: We have found Andrew.",
        ]),
        ch(17, 4, "Hora erat quasi decima cum ad eum venerunt.", "It was about the tenth hour when they came to him.", [
            "They left him at the first hour.",
            "Ten disciples came to him that day.",
            "It was the tenth day since John baptized.",
        ]),
        ti(17, 5, "Come and see.", ["venite", "et", "videte"]),
        ti(17, 6, "They stayed with him that day.", ["apud", "eum", "manserunt", "die", "illo"]),
        ti(17, 7, "We have found the Messiah.", ["invenimus", "Messiam"]),
        ti(17, 8, "It was about the tenth hour.", ["hora", "erat", "quasi", "decima"]),
    ],
    "18": [
        ch(18, 1, "Jesus intuitus Simonem dixit: Tu vocaberis Petrus.", "Looking at Simon, Jesus said: You shall be called Peter.", [
            "Simon looked at Jesus and called him Peter.",
            "Philip called Simon the son of Jonah.",
            "You were called Cephas before you came.",
        ]),
        ch(18, 2, "In Galilæam voluit Jesus exire, et invenit Philippum.", "Jesus wanted to go out into Galilee, and he found Philip.", [
            "Philip wanted to go out into Judea to find Jesus.",
            "Jesus left Galilee and went to Bethany.",
            "Andrew found Philip in Nazareth.",
        ]),
        ch(18, 3, "Dixit ei Dominus: Sequere me in Galilæam.", "The Lord said to him: Follow me into Galilee.", [
            "Philip said to the Lord: Follow me.",
            "The Lord followed Philip into Bethsaida.",
            "Do not follow me into Galilee.",
        ]),
        ch(18, 4, "De quo Moyses in lege scripsit, ipsum invenimus.", "The very one of whom Moses wrote in the law, we have found.", [
            "Moses wrote that we would not find him.",
            "We wrote in the law concerning Philip.",
            "The prophets did not write concerning Jesus.",
        ]),
        ti(18, 5, "You shall be called Cephas.", ["tu", "vocaberis", "Cephas"]),
        ti(18, 6, "Jesus says to him: Follow me.", ["dicit", "ei", "Jesus", "sequere", "me"]),
        ti(18, 7, "He wanted to go out into Galilee.", ["voluit", "exire", "in", "Galilæam"]),
        ti(18, 8, "We have found him of whom Moses wrote.", ["quem", "scripsit", "Moyses", "invenimus"]),
    ],
    "19": [
        ch(19, 1, "Potestne aliquid boni a Nazareth venire? Veni et vide!", "Can anything good come from Nazareth? Come and see!", [
            "Nothing good can come from Galilee.",
            "Philip said: Nothing good is in Nazareth.",
            "Nathanael went to Nazareth to see Philip.",
        ]),
        ch(19, 2, "Sub ficu te vidi antequam Philippus te vocavit.", "I saw you under the fig tree before Philip called you.", [
            "Philip saw me under the fig tree before you came.",
            "You saw me under the fig tree in Galilee.",
            "After Philip called you, I saw the fig tree.",
        ]),
        ch(19, 3, "In hoc homine dolus non est, dixit Jesus de Nathanaël.", "In this man there is no deceit, Jesus said about Nathanael.", [
            "Nathanael said about Philip: There is no deceit in him.",
            "Jesus found deceit in the Pharisees.",
            "There is no truth in this Israelite.",
        ]),
        ch(19, 4, "Confessus est Nathanaël: Tu es Filius Dei, rex Israël.", "Nathanael confessed: You are the Son of God, the King of Israel.", [
            "Jesus confessed to Nathanael that he was a prophet.",
            "Nathanael denied that Jesus was King of Israel.",
            "Philip called Nathanael the King of Israel.",
        ]),
        ti(19, 5, "Come and see!", ["veni", "et", "vide"]),
        ti(19, 6, "When you were under the fig tree, I saw you.", ["cum", "esses", "sub", "ficu", "vidi", "te"]),
        ti(19, 7, "In whom there is no deceit.", ["in", "quo", "dolus", "non", "est"]),
        ti(19, 8, "You are the Son of God, you are the King of Israel.", ["tu", "es", "Filius", "Dei", "tu", "es", "rex", "Israël"]),
    ],
    "20": [
        ch(20, 1, "Verbum quod in principio apud Deum erat, agnus Dei est.", "The Word who was with God in the beginning is the Lamb of God.", [
            "The Lamb of God was not with God in the beginning.",
            "John was the Word and the Lamb of God.",
            "In the beginning the world knew the Lamb of God.",
        ]),
        ch(20, 2, "Qui in nomine Filii Dei credunt, lucem veram vident.", "Those who believe in the name of the Son of God see the true light.", [
            "Those who see the world do not believe in the Son.",
            "The true light does not know those who believe.",
            "No one who believes sees the glory of God.",
        ]),
        ch(20, 3, "Joannes in aqua baptizavit, sed Jesus in Spiritu Sancto baptizat.", "John baptized in water, but Jesus baptizes in the Holy Spirit.", [
            "Jesus baptized in water and John in the Spirit.",
            "Neither John nor Jesus baptized across the Jordan.",
            "The Pharisees baptized in the Holy Spirit.",
        ]),
        ch(20, 4, "Discipuli vocem Joannis audierunt et Christum invenerunt.", "The disciples heard the voice of John and found the Christ.", [
            "John heard the disciples and left the wilderness.",
            "The Christ followed the disciples to Bethany.",
            "The disciples did not hear the voice of the prophet.",
        ]),
        ch(20, 5, "Cælum apertum videbitis et angelos Dei super Filium hominis.", "You shall see heaven opened and the angels of God upon the Son of Man.", [
            "The angels of God closed heaven to the disciples.",
            "You saw heaven opened under the fig tree.",
            "No one shall see greater things than these.",
        ]),
        ti(20, 6, "The Word who was with God became flesh.", ["Verbum", "quod", "apud", "Deum", "erat", "caro", "factum", "est"]),
        ti(20, 7, "John bore witness concerning the true light.", ["Joannes", "testimonium", "perhibuit", "de", "lumine", "vero"]),
        ti(20, 8, "The disciples followed Jesus and stayed with him.", ["discipuli", "secuti", "sunt", "Jesum", "et", "apud", "eum", "manserunt"]),
        ti(20, 9, "You are the Son of God and King of Israel.", ["tu", "es", "Filius", "Dei", "et", "rex", "Israël"]),
    ],
}

with open(PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

total_choose = 0
total_tiles = 0
for lid, items in NEW_PRACTICE.items():
    assert lid in data["lessons"], f"Missing lesson {lid}"
    data["lessons"][lid]["practice"] = items
    total_choose += sum(1 for x in items if x["kind"] == "choose")
    total_tiles += sum(1 for x in items if x["kind"] == "tiles")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Updated all 20 Latin lessons: {total_choose} choose + {total_tiles} tiles = {total_choose + total_tiles} fresh recombined exercises.")
