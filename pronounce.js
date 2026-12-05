/* Plain-English pronunciation helper for Old English, Ancient Greek, and Classical Latin.
 * Zero dependencies; exposed as window.GallicantusPronounce (and CommonJS for Node tests).
 */
(function (root) {
  "use strict";

  // ── OLD ENGLISH (West Saxon) ─────────────────────────────────────────────
  const OE_OVERRIDES = {
    "fæder": "FA-der",
    "ūre": "OO-reh",
    "ure": "OO-reh",
    "þū": "thoo",
    "þu": "thoo",
    "þe": "theh",
    "eart": "eh-art",
    "on": "on",
    "heofonum": "HEH-o-vo-num",
    "sīe": "SEE-eh",
    "sie": "SEE-eh",
    "sī": "see",
    "þīn": "theen",
    "þin": "theen",
    "nama": "NAH-mah",
    "ġehālgod": "yeh-HAHL-god",
    "gehalgod": "yeh-HAHL-god",
    "tōbecume": "toh-beh-KOO-meh",
    "tobecume": "toh-beh-KOO-meh",
    "rīċe": "REE-cheh",
    "rice": "REE-cheh",
    "ġewurþe": "yeh-WUR-theh",
    "gewurþe": "yeh-WUR-theh",
    "willa": "WIL-lah",
    "eorþan": "EH-or-than",
    "swā": "swah",
    "swa": "swah",
    "ūrne": "OOR-neh",
    "urne": "OOR-neh",
    "ġedæġhwāmlīċan": "yeh-day-HWAHM-lee-chan",
    "dæġhwāmlīċan": "day-HWAHM-lee-chan",
    "hlāf": "hlahf",
    "hlaf": "hlahf",
    "syle": "SIL-eh",
    "ūs": "oos",
    "us": "oos",
    "tōdæġ": "toh-DAY",
    "todæg": "toh-DAY",
    "and": "and",
    "forġyf": "for-YIF",
    "forgyf": "for-YIF",
    "gyltas": "GIL-tahs",
    "wē": "way",
    "we": "way",
    "forġyfaþ": "for-YIV-ahth",
    "forgyfaþ": "for-YIV-ahth",
    "ūrum": "OO-rum",
    "urum": "OO-rum",
    "gyltendum": "GIL-ten-dum",
    "ne": "neh",
    "ġelǣd": "yeh-LAD",
    "gelæd": "yeh-LAD",
    "in": "in",
    "costnunge": "KOST-nung-eh",
    "ac": "ahk",
    "ālȳs": "ah-LEES",
    "alys": "ah-LEES",
    "of": "ov",
    "yfele": "IV-eh-leh",
    "sōþlīċe": "SOHTH-lee-cheh",
    "soþlice": "SOHTH-lee-cheh",
    "fruman": "FROO-mahn",
    "wæs": "was",
    "word": "word",
    "þæt": "that",
    "mid": "mid",
    "gode": "GO-deh",
    "god": "god",
    "hē": "hay",
    "he": "hay",
    "him": "him",
    "ealle": "EH-ahl-leh",
    "þing": "thing",
    "wǣron": "WA-ron",
    "wæron": "WA-ron",
    "ġeworhte": "yeh-WORKH-teh",
    "geworhte": "yeh-WORKH-teh",
    "būtan": "BOO-tahn",
    "butan": "BOO-tahn",
    "nān": "nahn",
    "nan": "nahn",
    "nū": "noo",
    "nu": "noo",
    "sculon": "SHOO-lon",
    "heriġean": "HER-yeh-ahn",
    "herigean": "HER-yeh-ahn",
    "heofonrīċes": "HEH-o-von-ree-ches",
    "weard": "weh-ard",
    "meotodes": "MEH-o-to-des",
    "meahte": "MEH-akh-teh",
    "mōdġeþanc": "MOHD-yeh-thank",
    "weorc": "weh-ork",
    "wuldorfæder": "WUL-dor-fa-der",
    "ēċe": "AY-cheh",
    "ece": "AY-cheh",
    "drihten": "DRIKH-ten",
    "ōr": "ohr",
    "onstealde": "on-STEH-ahl-deh",
  };

  function pronounceOE(raw) {
    const clean = raw.replace(/[^A-Za-zÀ-ÿĀ-žÞþÐðÆæĊċĠġ]/g, "");
    if (!clean) return "";
    const low = clean.toLowerCase();
    if (OE_OVERRIDES[low]) return OE_OVERRIDES[low];

    // Check unstressed prefixes
    let prefix = "";
    let stem = low;
    const preMatch = low.match(/^(ġe|ge|be|for|tō|to)(.{3,})$/);
    if (preMatch) {
      const pMap = { "ġe": "yeh", "ge": "yeh", "be": "beh", "for": "for", "tō": "toh", "to": "toh" };
      prefix = pMap[preMatch[1]];
      stem = preMatch[2];
    }

    const vowels = "aāæǣeēiīoōuūyȳ";
    const isV = (ch) => ch && vowels.includes(ch);

    // Tokenize into phonological units
    const units = [];
    for (let i = 0; i < stem.length; i++) {
      const ch = stem[i];
      const nx = stem[i + 1] || "";
      const prev = i > 0 ? stem[i - 1] : "";
      const two = ch + nx;
      if (two === "sc") { units.push({ t: "c", s: "sh" }); i++; continue; }
      if (two === "cg") { units.push({ t: "c", s: "dg" }); i++; continue; }
      if (two === "ng") { units.push({ t: "c", s: "ng" }); i++; continue; }
      if (two === "hw") { units.push({ t: "c", s: "hw" }); i++; continue; }
      if (two === "ea" || two === "ēa") { units.push({ t: "v", s: "eh-ah" }); i++; continue; }
      if (two === "eo" || two === "ēo") { units.push({ t: "v", s: "eh-o" }); i++; continue; }
      if (two === "ie" || two === "īe") { units.push({ t: "v", s: "ee-eh" }); i++; continue; }
      if (isV(ch)) {
        const vm = {
          "a": "ah", "ā": "ah", "æ": "a", "ǣ": "ah",
          "e": "eh", "ē": "ay", "i": "ih", "ī": "ee",
          "o": "oh", "ō": "oh", "u": "oo", "ū": "oo",
          "y": "ih", "ȳ": "ee",
        };
        units.push({ t: "v", s: vm[ch] || ch });
      } else {
        const voicedAround = isV(prev) && isV(nx);
        let cs = ch;
        if (ch === "þ" || ch === "ð") cs = "th";
        else if (ch === "ċ") cs = "ch";
        else if (ch === "ġ") cs = "y";
        else if (ch === "c") cs = "k";
        else if (ch === "f") cs = voicedAround ? "v" : "f";
        else if (ch === "s") cs = voicedAround ? "z" : "s";
        else if (ch === "h") cs = (i === 0 || isV(nx)) ? "h" : "kh";
        units.push({ t: "c", s: cs });
      }
    }

    const syls = syllabifyUnits(units);
    if (!syls.length) return low;
    if (syls.length === 1 && !prefix) return syls[0];
    syls[0] = syls[0].toUpperCase();
    return (prefix ? prefix + "-" : "") + syls.join("-");
  }

  // ── ANCIENT / KOINE GREEK (Restored / Erasmian) ──────────────────────────
  function pronounceGreek(raw) {
    const letters = raw.replace(/[^\p{L}\p{Mn}]/gu, "");
    if (!letters) return "";

    // Parse each base Greek letter + its combining marks (stress, rough breathing, diaeresis)
    const chars = [];
    for (const ch of letters.normalize("NFD")) {
      if (/\p{Mn}/u.test(ch)) {
        if (!chars.length) continue;
        const last = chars[chars.length - 1];
        if (ch === "\u0301" || ch === "\u0342" || ch === "\u0300") last.accent = true;
        if (ch === "\u0314") last.rough = true;
        if (ch === "\u0308") last.diaeresis = true;
        continue;
      }
      const lo = ch.toLowerCase().replace("ς", "σ");
      if (lo >= "α" && lo <= "ω") {
        chars.push({ c: lo, accent: false, rough: false, diaeresis: false });
      }
    }
    if (!chars.length) return "";

    const VOW = "αεηιουω";
    const isV = (o) => o && VOW.includes(o.c);
    const DIPH = {
      "αι": "eye", "ει": "ay", "οι": "oy", "αυ": "ow",
      "ευ": "eh-oo", "ηυ": "ay-oo", "ου": "oo", "υι": "wee",
    };

    const units = [];
    for (let i = 0; i < chars.length; i++) {
      const cur = chars[i];
      const nxt = chars[i + 1];
      if (isV(cur) && isV(nxt) && !nxt.diaeresis && DIPH[cur.c + nxt.c]) {
        const rough = cur.rough || nxt.rough;
        const accent = cur.accent || nxt.accent;
        if (rough) units.push({ t: "c", s: "h" });
        units.push({ t: "v", s: DIPH[cur.c + nxt.c], accent });
        i++;
        continue;
      }
      if (isV(cur)) {
        if (cur.rough) units.push({ t: "c", s: "h" });
        const vm = { "α": "ah", "ε": "eh", "η": "ay", "ι": "ee", "ο": "oh", "υ": "oo", "ω": "oh" };
        units.push({ t: "v", s: vm[cur.c], accent: cur.accent });
      } else {
        let cs = cur.c;
        if (cur.c === "γ" && nxt && "γκξχ".includes(nxt.c)) cs = "n";
        else if (cur.c === "β") cs = "b";
        else if (cur.c === "γ") cs = "g";
        else if (cur.c === "δ") cs = "d";
        else if (cur.c === "ζ") cs = "dz";
        else if (cur.c === "θ") cs = "th";
        else if (cur.c === "κ") cs = "k";
        else if (cur.c === "λ") cs = "l";
        else if (cur.c === "μ") cs = "m";
        else if (cur.c === "ν") cs = "n";
        else if (cur.c === "ξ") { units.push({ t: "c", s: "k" }, { t: "c", s: "s" }); continue; }
        else if (cur.c === "π") cs = "p";
        else if (cur.c === "ρ") cs = cur.rough ? "rh" : "r";
        else if (cur.c === "σ") cs = "s";
        else if (cur.c === "τ") cs = "t";
        else if (cur.c === "φ") cs = "f";
        else if (cur.c === "χ") cs = "kh";
        else if (cur.c === "ψ") cs = "ps";
        units.push({ t: "c", s: cs });
      }
    }

    const sylObjs = syllabifyWithMeta(units);
    if (!sylObjs.length) return "";
    if (sylObjs.length === 1) return sylObjs[0].text;
    const hasAcc = sylObjs.some((s) => s.accent);
    return sylObjs
      .map((s) => (hasAcc && s.accent ? s.text.toUpperCase() : s.text))
      .join("-");
  }

  // ── CLASSICAL LATIN ──────────────────────────────────────────────────────
  const LAT_OVERRIDES = {
    "est": "ehst",
    "et": "eht",
    "in": "in",
    "ad": "ahd",
    "ex": "ehks",
    "ab": "ahb",
    "cum": "koom",
    "per": "pehr",
    "sed": "sehd",
    "non": "nohn",
    "nōn": "nohn",
    "qui": "kwee",
    "quī": "kwee",
    "quae": "kwye",
    "quod": "kwohd",
    "caesar": "KYE-sahr",
    "caesaris": "KYE-sah-ris",
    "caesari": "KYE-sah-ree",
    "caesarem": "KYE-sah-rem",
    "caesare": "KYE-sah-reh",
    "gallia": "GAHL-lee-ah",
    "galliae": "GAHL-lee-eye",
    "galliam": "GAHL-lee-ahm",
    "galli": "GAHL-lee",
    "omnis": "OHM-nis",
    "divisa": "dee-WEE-sah",
    "dīvīsa": "dee-WEE-sah",
    "partes": "PAHR-tays",
    "tres": "trays",
    "trēs": "trays",
    "belgae": "BEL-gye",
    "aquitani": "ah-kwee-TAH-nee",
    "helvetii": "hel-WAY-tee-ee",
    "principio": "prin-KIP-ee-oh",
    "verbum": "WEHR-boom",
    "deus": "DEH-oos",
    "deum": "DEH-oom",
    "dominus": "DOH-mih-noos",
    "pater": "PAH-tehr",
    "noster": "NOHS-tehr",
    "caelis": "KYE-lees",
    "caelo": "KYE-loh",
    "terra": "TEHR-rah",
    "regnum": "REG-noom",
    "voluntas": "woh-LOON-tahs",
    "panem": "PAH-nem",
    "amen": "AH-men",
  };

  function pronounceLatin(raw) {
    const clean = raw.replace(/[^A-Za-zÀ-ÿĀ-ž]/g, "");
    if (!clean) return "";
    const low = clean.toLowerCase();
    if (LAT_OVERRIDES[low]) return LAT_OVERRIDES[low];

    const VOW = "aāeēiīoōuūyȳ";
    const LONG_VOW = "āēīōūȳ";
    const isV = (ch) => ch && VOW.includes(ch);
    const DIPH = { "ae": "eye", "oe": "oy", "au": "ow", "eu": "eh-oo" };

    const units = [];
    for (let i = 0; i < low.length; i++) {
      const ch = low[i];
      const nx = low[i + 1] || "";
      const two = ch + nx;
      if (two === "qu") { units.push({ t: "c", s: "kw" }); i++; continue; }
      if (two === "ch") { units.push({ t: "c", s: "k" }); i++; continue; }
      if (two === "ph") { units.push({ t: "c", s: "f" }); i++; continue; }
      if (two === "th") { units.push({ t: "c", s: "t" }); i++; continue; }
      if (two === "gu" && isV(low[i + 2])) { units.push({ t: "c", s: "gw" }); i++; continue; }
      if (DIPH[two]) {
        units.push({ t: "v", s: DIPH[two], long: true });
        i++;
        continue;
      }
      // Consonantal i at start before vowel (iam, iubeo, Iulius)
      if (i === 0 && ch === "i" && isV(nx)) {
        units.push({ t: "c", s: "y" });
        continue;
      }
      if (isV(ch)) {
        const vm = {
          "a": "ah", "ā": "ah", "e": "eh", "ē": "ay",
          "i": "ih", "ī": "ee", "o": "oh", "ō": "oh",
          "u": "oo", "ū": "oo", "y": "ih", "ȳ": "ee",
        };
        // Word-final -i sounds like "ee"
        const s = (ch === "i" && i === low.length - 1) ? "ee" : vm[ch];
        units.push({ t: "v", s, long: LONG_VOW.includes(ch) });
      } else {
        let cs = ch;
        if (ch === "c") cs = "k";
        else if (ch === "v") cs = "w";
        else if (ch === "j") cs = "y";
        else if (ch === "x") { units.push({ t: "c", s: "k" }, { t: "c", s: "s" }); continue; }
        units.push({ t: "c", s: cs, double: ch === "z" });
      }
    }

    const sylObjs = syllabifyWithMeta(units);
    if (!sylObjs.length) return "";
    if (sylObjs.length === 1) return sylObjs[0].text;

    // Classical Latin stress rule:
    // 2 syllables -> first (index 0)
    // 3+ syllables -> penult (len-2) if heavy (long vowel, closed coda, or double consonant), else antepenult (len-3)
    let stressIdx = 0;
    if (sylObjs.length === 2) {
      stressIdx = 0;
    } else {
      const penult = sylObjs[sylObjs.length - 2];
      stressIdx = penult.heavy ? sylObjs.length - 2 : sylObjs.length - 3;
    }
    return sylObjs
      .map((s, idx) => (idx === stressIdx ? s.text.toUpperCase() : s.text))
      .join("-");
  }

  // ── SHARED SYLLABIFIER ───────────────────────────────────────────────────
  const ONSET_CLUSTERS = new Set([
    "bl", "br", "cl", "cr", "dr", "fl", "fr", "gl", "gr", "hl", "hn", "hr", "hw",
    "kl", "kr", "pl", "pr", "sk", "sl", "sm", "sn", "sp", "st", "sw", "tr", "tw",
    "th", "thr", "kh", "khr", "ph", "phr", "sh", "kw", "gw", "ps", "pt", "kt", "mn",
  ]);

  function syllabifyWithMeta(units) {
    // Find indices of vowel units
    const vIdx = [];
    for (let i = 0; i < units.length; i++) {
      if (units[i].t === "v") vIdx.push(i);
    }
    if (!vIdx.length) return [];

    const syls = [];
    let start = 0;
    for (let k = 0; k < vIdx.length; k++) {
      const vi = vIdx[k];
      const nextVi = vIdx[k + 1];
      let end;
      if (nextVi === undefined) {
        end = units.length;
      } else {
        const consCount = nextVi - vi - 1;
        if (consCount === 0) {
          end = vi + 1;
        } else if (consCount === 1) {
          end = vi + 1;
        } else {
          // 2+ consonants between vowels: keep valid 2-consonant onset cluster with next syllable
          const c1 = units[nextVi - 2].s;
          const c2 = units[nextVi - 1].s;
          if (ONSET_CLUSTERS.has(c1 + c2)) {
            end = nextVi - 2;
          } else {
            end = nextVi - 1;
          }
        }
      }
      const slice = units.slice(start, end);
      const text = slice.map((u) => u.s).join("");
      const vUnit = units[vi];
      const hasCoda = end > vi + 1;
      const heavy = !!vUnit.long || hasCoda || slice.some((u) => u.double);
      syls.push({ text, accent: !!vUnit.accent, heavy });
      start = end;
    }
    return syls;
  }

  function syllabifyUnits(units) {
    return syllabifyWithMeta(units).map((s) => s.text);
  }

  // ── BIBLICAL HEBREW (Sephardi / Academic) ───────────────────────────────
  const HEB_OVERRIDES = {
    "בְּרֵאשִׁית": "beh-ray-SHEET",
    "רֵאשִׁית": "ray-SHEET",
    "בָּרָא": "bah-RAH",
    "אֱלֹהִים": "eh-loh-HEEM",
    "אֵת": "ayt",
    "הַשָּׁמַיִם": "hah-shah-MAH-yim",
    "שָׁמַיִם": "shah-MAH-yim",
    "וְאֵת": "veh-AYT",
    "הָאָרֶץ": "hah-AH-rets",
    "אֶרֶץ": "EH-rets",
    "יְהוָה": "ah-doh-NYE",
    "שְׁמַע": "sheh-MAH",
    "יִשְׂרָאֵל": "yis-rah-AYL",
    "אֶחָד": "eh-KHAHD",
    "מִזְמוֹר": "miz-MOHR",
    "לְדָוִד": "leh-dah-WEED",
    "רֹעִי": "roh-EE",
    "אוֹר": "ohr",
    "טוֹב": "tohv",
    "רוּחַ": "ROO-akh",
    "חֶסֶד": "KHEH-sed",
    "שָׁלוֹם": "shah-LOHM",
  };
  function pronounceHebrew(raw) {
    const clean = raw.replace(/[׃.,;:!?]/g, "").trim();
    if (!clean) return "";
    if (HEB_OVERRIDES[clean]) return HEB_OVERRIDES[clean];
    const CONS = {
      "א": "", "ב": "v", "ג": "g", "ד": "d", "ה": "h", "ו": "v", "ז": "z", "ח": "kh",
      "ט": "t", "י": "y", "כ": "kh", "ך": "kh", "ל": "l", "מ": "m", "ם": "m", "נ": "n",
      "ן": "n", "ס": "s", "ע": "", "פ": "f", "ף": "f", "צ": "ts", "ץ": "ts", "ק": "k",
      "ר": "r", "ש": "sh", "ת": "t",
    };
    const HARD = { "ב": "b", "כ": "k", "פ": "p" };
    const VOW = {
      "\u05b0": "eh", "\u05b1": "eh", "\u05b2": "ah", "\u05b3": "oh",
      "\u05b4": "ee", "\u05b5": "ay", "\u05b6": "eh", "\u05b7": "ah",
      "\u05b8": "ah", "\u05b9": "oh", "\u05bb": "oo",
    };
    let out = "";
    const chars = Array.from(clean);
    for (let i = 0; i < chars.length; i++) {
      const c = chars[i];
      if (c === "־") { out += "-"; continue; }
      if (CONS[c] !== undefined) {
        let dagesh = false, sinDot = false, v = "";
        let j = i + 1;
        while (j < chars.length && chars[j] >= "\u0591" && chars[j] <= "\u05c7") {
          const m = chars[j];
          if (m === "\u05bc") dagesh = true;
          else if (m === "\u05c2") sinDot = true;
          else if (VOW[m]) v = VOW[m];
          j++;
        }
        i = j - 1;
        if (c === "ו" && dagesh && !v) { out += "oo"; continue; }
        let cs = (dagesh && HARD[c]) ? HARD[c] : (c === "ש" && sinDot ? "s" : CONS[c]);
        out += cs + v;
      }
    }
    return out.replace(/-+/g, "-").replace(/^-|-$/g, "");
  }

  // ── GOTHIC (Wulfila, 4th c. AD) ─────────────────────────────────────────
  function pronounceGothic(raw) {
    const clean = raw.replace(/[^A-Za-zÞþ]/g, "");
    if (!clean) return "";
    let s = clean.toLowerCase()
      .replace(/gg/g, "ng")
      .replace(/gk/g, "nk")
      .replace(/þ/g, "th")
      .replace(/ei/g, "ee")
      .replace(/ai/g, "eh")
      .replace(/au/g, "oh")
      .replace(/q/g, "kw")
      .replace(/j/g, "y")
      .replace(/x/g, "kh");
    return s;
  }

  // ── SYRIAC (Peshitta) & OLD CHURCH SLAVONIC ─────────────────────────────
  const SYR_OVERRIDES = {
    "ܐܒܘܢ": "ah-BOON", "ܕܒܫܡܝܐ": "deh-vah-shmah-YOH", "ܢܬܩܕܫ": "net-kah-DAHSH", "ܫܡܟ": "shmahkh",
    "ܬܐܬܐ": "teh-TAY", "ܡܠܟܘܬܟ": "mahl-koo-TAHKH", "ܢܗܘܐ": "neh-WEH", "ܨܒܝܢܟ": "sev-yah-NAHKH",
    "ܒܐܪܥܐ": "bah-ar-AH", "ܠܚܡܐ": "lahkh-MAH", "ܝܘܡܢܐ": "yow-mah-NAH", "ܒܪܫܝܬ": "beh-ray-SHEET",
    "ܡܠܬܐ": "mel-TAH", "ܐܠܗܐ": "ah-lah-HAH", "ܚܝܐ": "khah-YAY", "ܢܘܗܪܐ": "nooh-RAH",
  };
  function pronounceSyriac(raw) {
    const clean = raw.trim();
    if (SYR_OVERRIDES[clean]) return SYR_OVERRIDES[clean];
    const M = {
      "ܐ":"a","ܒ":"b","ܓ":"g","ܕ":"d","ܗ":"h","ܘ":"w","ܙ":"z","ܚ":"kh","ܛ":"t","ܝ":"y",
      "ܟ":"k","ܠ":"l","ܡ":"m","ܢ":"n","ܣ":"s","ܥ":"'","ܦ":"p","ܨ":"ts","ܩ":"q","ܪ":"r","ܫ":"sh","ܬ":"t"
    };
    return Array.from(clean).map((c) => M[c] || "").join("");
  }
  function pronounceOCS(raw) {
    const clean = raw.replace(/[.,;:!?]/g, "").toLowerCase();
    const M = {
      "а":"a","б":"b","в":"v","г":"g","д":"d","е":"ye","ж":"zh","з":"z","и":"ee","і":"ee","к":"k",
      "л":"l","м":"m","н":"n","о":"o","п":"p","р":"r","с":"s","т":"t","у":"oo","ф":"f","х":"kh",
      "ц":"ts","ч":"ch","ш":"sh","щ":"sht","ъ":"","ы":"y","ь":"","ѣ":"ye","ю":"yu","я":"ya","ѧ":"en","ѫ":"on"
    };
    return Array.from(clean).map((c) => M[c] !== undefined ? M[c] : "").join("");
  }

  function forWord(word, lang) {
    if (!word) return "";
    const l = String(lang || "").toLowerCase();
    if (l === "ang" || l === "old-english" || l === "oe") return pronounceOE(word);
    if (l === "heb" || l === "hebrew") return pronounceHebrew(word);
    if (l === "got" || l === "gothic") return pronounceGothic(word);
    if (l === "syr" || l === "syriac") return pronounceSyriac(word);
    if (l === "chu" || l === "ocs") return pronounceOCS(word);
    if (l === "latin" || l === "lat") return pronounceLatin(word);
    if (l === "greek" || l === "grc") return pronounceGreek(word);
    // Auto-detect by script if lang omitted
    if (/[\u0700-\u074f]/.test(word)) return pronounceSyriac(word);
    if (/[\u0400-\u04ff]/.test(word)) return pronounceOCS(word);
    if (/[\u0590-\u05ff]/.test(word)) return pronounceHebrew(word);
    if (/[\u0370-\u03ff\u1f00-\u1fff]/.test(word)) return pronounceGreek(word);
    if (/[þðæǣċġ]/i.test(word)) return pronounceOE(word);
    return pronounceLatin(word);
  }

  const api = { forWord, pronounceOE, pronounceGreek, pronounceLatin, pronounceHebrew, pronounceGothic, pronounceSyriac, pronounceOCS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.GallicantusPronounce = api;
})(typeof window !== "undefined" ? window : globalThis);
