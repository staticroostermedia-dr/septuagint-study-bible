/* Full Reader-parity Word Inspector for the Gallicantus Workbook.
   Reads ../data/ls/, ../data/lsj/, ../data/letym/, ../data/etym/, ../data/ldesc/,
   ../data/desc/, ../data/lforms/, and ../data/forms/ directly so tapping any word
   in the Workbook gives the exact same rich card as the Study Bible Reader. */
(function () {
  const jsonCache = new Map();
  const lookupCache = new Map();

  function fetchJson(url) {
    if (!jsonCache.has(url)) {
      jsonCache.set(
        url,
        fetch(url)
          .then((r) => (r.ok ? r.json() : null))
          .catch(() => null),
      );
    }
    return jsonCache.get(url);
  }

  function normLat(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/æ/g, "ae")
      .replace(/œ/g, "oe")
      .replace(/j/g, "i")
      .replace(/v/g, "u")
      .replace(/[^a-z]/g, "");
  }

  function normGrc(s) {
    return String(s || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .replace(/ς/g, "σ")
      .replace(/[^α-ω]/g, "");
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function parseRef(ref) {
    const m = String(ref || "").match(/(\d+):(\d+)/);
    if (!m) return null;
    return { ch: Number(m[1]), v: Number(m[2]) };
  }

  function fmtCells(forms, curNorm, normFn) {
    if (!forms || !forms.length) return '<span class="wb-p-empty">—</span>';
    const seen = new Set();
    const out = [];
    for (const f of forms) {
      const key = normFn(f);
      if (seen.has(key)) continue;
      seen.add(key);
      const hit = curNorm && key === curNorm;
      out.push(hit ? `<mark class="wb-p-hit">${esc(f)}</mark>` : esc(f));
      if (out.length >= 2) break;
    }
    return out.join(", ");
  }

  const GRAM = {
    present: 'Present: action viewed as ongoing or repeated, usually in present time ("is doing", "does").',
    imperfect: 'Imperfect: ongoing or repeated action in the PAST ("was doing", "used to do").',
    future: 'Future: action in the future ("will do").',
    'future perfect': 'Future perfect: action that will have been completed before another future point ("will have done").',
    aorist: 'Aorist: action viewed as a simple whole event, without focusing on duration — in the indicative usually a simple past ("did", "made").',
    perfect: 'Perfect: a completed action whose result still stands ("has done", "stands written").',
    pluperfect: 'Pluperfect: a completed past action with a past result ("had done").',
    active: 'Active voice: the subject does the action ("he made").',
    middle: 'Middle voice: the subject acts for or on itself, or is involved in the action. Many verbs are middle in form but active in meaning ("deponent").',
    passive: 'Passive voice: the subject receives the action ("it was made").',
    'middle/passive': 'Middle/passive voice: form shared by middle (acting for/on oneself, or deponent) and passive (subject receives the action); context decides which.',
    indicative: 'Indicative mood: a statement or question about what is/was/will be.',
    subjunctive: 'Subjunctive mood: what may/might happen — purpose (ἵνα / ut), conditions (ἐάν), "let us…", prohibitions.',
    optative: 'Optative mood: a wish or remote possibility ("may it be…", μὴ γένοιτο "may it not be").',
    imperative: 'Imperative mood: a command or request ("do!", "let him do!").',
    infinitive: 'Infinitive: the verb as a noun — "to do", "doing".',
    participle: 'Participle: a verbal adjective — "doing", "having done", "the one who does". It has case, number and gender like an adjective.',
    nominative: 'Nominative case: usually the SUBJECT of the sentence (who/what does the action), or after "is".',
    genitive: 'Genitive case: "of" — possession, source, part ("the word OF God").',
    dative: 'Dative case: "to/for" (indirect object), "in/with/by" (location, means).',
    accusative: 'Accusative case: usually the DIRECT OBJECT (who/what receives the action).',
    vocative: 'Vocative case: direct address ("O Lord!").',
    ablative: 'Ablative case (Latin): "by, with, from, in" — expresses means, manner, separation, time, or place.',
    locative: 'Locative case (Latin): "at / in" for city names and domus ("home").',
    comparative: 'Comparative degree: "more …" or "-er", comparing two things.',
    superlative: 'Superlative degree: "most …" or "-est", the highest degree.',
    deponent: 'Deponent verb: middle/passive in form, but ACTIVE in meaning (e.g., γίνομαι "I become", loquor "I speak").',
    gerund: 'Gerund (Latin): a verbal noun ("-ing"), often with ad to express purpose.',
    gerundive: 'Gerundive (Latin): a verbal adjective in -ndus expressing necessity or purpose ("to be done").',
    supine: 'Supine (Latin): a verbal noun in -um after a verb of motion to express purpose.',
    singular: 'Singular: one person or thing.',
    plural: 'Plural: more than one.',
    dual: 'Dual: exactly two.',
    masculine: 'Masculine grammatical gender.',
    feminine: 'Feminine grammatical gender.',
    neuter: 'Neuter grammatical gender.',
    '1st person': '1st person: I / we.',
    '2nd person': '2nd person: you.',
    '3rd person': '3rd person: he / she / it / they.',
  };

  function wbPill(txt) {
    const low = String(txt || "").toLowerCase().replace(/[^a-z0-9/ ]/g, "").trim();
    const key = GRAM[low] ? low
      : low === "1st" ? "1st person"
      : low === "2nd" ? "2nd person"
      : low === "3rd" ? "3rd person"
      : "";
    return key
      ? `<button type="button" class="wb-pill" data-g="${esc(key)}">${esc(txt)}</button>`
      : `<span class="wb-pill">${esc(txt)}</span>`;
  }

  function latinMorphBadges(surf, mstr) {
    if (!mstr) return "";
    const parts = mstr.split("|");
    const posMap = {
      VERB: "verb", AUX: "verb", NOUN: "noun", PROPN: "proper noun",
      ADJ: "adjective", PRON: "pronoun", DET: "determiner", ADV: "adverb",
      ADP: "preposition", CCONJ: "conjunction", SCONJ: "conjunction",
      NUM: "numeral", INTJ: "interjection", PART: "particle",
    };
    const kv = {};
    for (let i = 1; i < parts.length; i++) {
      const eq = parts[i].indexOf("=");
      if (eq > 0) kv[parts[i].slice(0, eq)] = parts[i].slice(eq + 1);
    }
    const pos = posMap[parts[0]] || parts[0].toLowerCase();
    const pills = [];
    const pill = wbPill;
    if (parts[0] === "VERB" || parts[0] === "AUX") {
      const t = kv.Tense === "Past" && kv.Aspect === "Imp" ? "imperfect" : kv.Tense === "Past" ? "perfect" : kv.Tense === "Fut" && kv.Aspect === "Perf" ? "future perfect" : kv.Tense === "Fut" ? "future" : kv.Tense === "Pqp" ? "pluperfect" : kv.Tense === "Pres" ? "present" : "";
      if (t) pills.push(pill(t));
      if (kv.Voice) pills.push(pill(kv.Voice === "Pass" ? "passive" : "active"));
      if (kv.VerbForm === "Inf") pills.push(pill("infinitive"));
      else if (kv.VerbForm === "Part") pills.push(pill("participle"));
      else if (kv.VerbForm === "Ger") pills.push(pill("gerund"));
      else if (kv.VerbForm === "Gdv") pills.push(pill("gerundive"));
      else if (kv.Mood) pills.push(pill(kv.Mood === "Sub" ? "subjunctive" : kv.Mood === "Imp" ? "imperative" : "indicative"));
      if (kv.Person) pills.push(pill(kv.Person === "1" ? "1st" : kv.Person === "2" ? "2nd" : "3rd") + " person");
      if (kv.Case) pills.push(pill(kv.Case.toLowerCase()));
      if (kv.Number) pills.push(pill(kv.Number === "Plur" ? "plural" : "singular"));
      if (kv.Gender) pills.push(pill(kv.Gender === "Masc" ? "masculine" : kv.Gender === "Fem" ? "feminine" : "neuter"));
    } else {
      const cMap = { Nom: "nominative", Gen: "genitive", Dat: "dative", Acc: "accusative", Abl: "ablative", Voc: "vocative", Loc: "locative" };
      if (kv.Case && cMap[kv.Case]) pills.push(pill(cMap[kv.Case]));
      if (kv.Number) pills.push(pill(kv.Number === "Plur" ? "plural" : "singular"));
      if (kv.Gender) pills.push(pill(kv.Gender === "Masc" ? "masculine" : kv.Gender === "Fem" ? "feminine" : "neuter"));
    }
    return `<div class="wb-morph-line"><strong>${esc(surf)}</strong> <span class="wb-pos">${esc(pos)}${pills.length ? ":" : ""}</span> ${pills.join(" ")}</div><div class="wb-ghelp" hidden></div>`;
  }

  function greekMorphBadges(surf, desc) {
    if (!desc) return "";
    const colon = desc.indexOf(":");
    const pos = colon > 0 ? desc.slice(0, colon).trim() : desc;
    const rest = colon > 0 ? desc.slice(colon + 1).trim() : "";
    const words = rest
      .replace(/,/g, "")
      .split(/\s+/)
      .filter(Boolean)
      .map((w) => (w === "person" ? "person" : wbPill(w)));
    return `<div class="wb-morph-line"><strong>${esc(surf)}</strong> <span class="wb-pos">${esc(pos)}${words.length ? ":" : ""}</span> ${words.join(" ")}</div><div class="wb-ghelp" hidden></div>`;
  }

  function buildLatinParadigm(list, latmorph, curForm, lemmaPos) {
    if (!list || !list.length) return "";
    const curN = normLat(curForm);
    const parsed = list.map((x) => {
      const raw = latmorph[x[1]] || "";
      const parts = raw.split("|");
      const kv = { pos: parts[0] };
      for (let i = 1; i < parts.length; i++) {
        const eq = parts[i].indexOf("=");
        if (eq > 0) kv[parts[i].slice(0, eq)] = parts[i].slice(eq + 1);
      }
      return { f: x[0], kv };
    });

    const isVerb = lemmaPos === "VERB" || lemmaPos === "AUX";
    if (isVerb) {
      const byVoice = { Act: [], Pass: [] };
      for (const r of parsed) {
        const v = r.kv.Voice === "Pass" ? "Pass" : "Act";
        byVoice[v].push(r);
      }
      const voices = [
        ["Act", "Active", byVoice.Act],
        ["Pass", "Passive", byVoice.Pass],
      ].filter((x) => x[2].length);

      const renderVoice = (rows) => {
        const tenseLabel = (kv) => {
          const t = kv.Tense || "";
          const a = kv.Aspect || "";
          const m = kv.Mood || "Ind";
          const vf = kv.VerbForm || "Fin";
          if (vf === "Inf") return `Infinitive (${t === "Past" ? "Perf." : "Pres."})`;
          if (vf === "Part") return `Participle (${t === "Past" ? "Perf." : t === "Fut" ? "Fut." : "Pres."})`;
          if (vf === "Ger" || vf === "Gdv") return vf === "Gdv" ? "Gerundive" : "Gerund";
          const tn = t === "Past" && a === "Imp" ? "Imperfect" : t === "Past" ? "Perfect" : t === "Fut" && a === "Perf" ? "Fut. Perf." : t === "Fut" ? "Future" : t === "Pqp" ? "Pluperfect" : "Present";
          const mn = m === "Sub" ? "Subj." : m === "Imp" ? "Impv." : "Ind.";
          return `${tn} ${mn}`;
        };
        const order = ["Present Ind.", "Imperfect Ind.", "Future Ind.", "Perfect Ind.", "Pluperfect Ind.", "Fut. Perf. Ind.", "Present Subj.", "Imperfect Subj.", "Perfect Subj.", "Pluperfect Subj.", "Present Impv."];
        const finite = new Map();
        const nonFinite = new Map();
        for (const r of rows) {
          const lbl = tenseLabel(r.kv);
          if (r.kv.Person && r.kv.Number) {
            const slot = (r.kv.Number === "Plur" ? 3 : 0) + (Number(r.kv.Person) - 1);
            if (!finite.has(lbl)) finite.set(lbl, [[], [], [], [], [], []]);
            finite.get(lbl)[slot].push(r.f);
          } else {
            if (!nonFinite.has(lbl)) nonFinite.set(lbl, []);
            nonFinite.get(lbl).push(r.f);
          }
        }
        const keys = [...finite.keys()].sort((a, b) => (order.indexOf(a) < 0 ? 99 : order.indexOf(a)) - (order.indexOf(b) < 0 ? 99 : order.indexOf(b)));
        let h = "";
        if (keys.length) {
          h += '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Tense / Mood</th><th>1 sg.</th><th>2 sg.</th><th>3 sg.</th><th>1 pl.</th><th>2 pl.</th><th>3 pl.</th></tr></thead><tbody>';
          for (const k of keys) {
            h += `<tr><th scope="row">${esc(k)}</th>${finite.get(k).map((arr) => `<td>${fmtCells(arr, curN, normLat)}</td>`).join("")}</tr>`;
          }
          h += "</tbody></table></div>";
        }
        if (nonFinite.size) {
          h += '<div class="wb-p-nf">';
          for (const [k, arr] of nonFinite.entries()) {
            h += `<div><strong>${esc(k)}:</strong> ${fmtCells(arr.slice(0, 8), curN, normLat)}</div>`;
          }
          h += "</div>";
        }
        return h;
      };

      if (voices.length <= 1) return voices.length ? renderVoice(voices[0][2]) : "";
      const activeIdx = voices.findIndex((v) => v[2].some((r) => normLat(r.f) === curN));
      const def = activeIdx >= 0 ? activeIdx : 0;
      let out = '<div class="wb-subtabs">';
      voices.forEach((v, idx) => {
        out += `<button type="button" class="wb-subtab${idx === def ? " on" : ""}" data-sub="${idx}">${v[1]}</button>`;
      });
      out += "</div>";
      voices.forEach((v, idx) => {
        out += `<div class="wb-subpane" data-sub="${idx}"${idx === def ? "" : " hidden"}>${renderVoice(v[2])}</div>`;
      });
      return out;
    }

    // Declension with Gender sub-tabs when multiple genders exist (e.g., is, bonus, hic)
    const genders = ["Masc", "Fem", "Neut"];
    const gLabels = { Masc: "Masculine", Fem: "Feminine", Neut: "Neuter" };
    const byG = new Map();
    for (const r of parsed) {
      const g = genders.includes(r.kv.Gender) ? r.kv.Gender : "All";
      if (!byG.has(g)) byG.set(g, []);
      byG.get(g).push(r);
    }
    const realG = genders.filter((g) => byG.has(g));
    const cases = [["Nom", "Nom."], ["Gen", "Gen."], ["Dat", "Dat."], ["Acc", "Acc."], ["Abl", "Abl."], ["Voc", "Voc."]];
    const renderCases = (rows) => {
      const grid = new Map(cases.map(([k]) => [k, { Sing: [], Plur: [] }]));
      let any = false;
      for (const r of rows) {
        if (r.kv.Case && grid.has(r.kv.Case)) {
          grid.get(r.kv.Case)[r.kv.Number === "Plur" ? "Plur" : "Sing"].push(r.f);
          any = true;
        }
      }
      if (!any) return "";
      let h = '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Case</th><th>Singular</th><th>Plural</th></tr></thead><tbody>';
      for (const [k, label] of cases) {
        const row = grid.get(k);
        if (!row.Sing.length && !row.Plur.length) continue;
        h += `<tr><th scope="row">${label}</th><td>${fmtCells(row.Sing, curN, normLat)}</td><td>${fmtCells(row.Plur, curN, normLat)}</td></tr>`;
      }
      return h + "</tbody></table></div>";
    };

    if (realG.length > 1) {
      const def = Math.max(0, realG.findIndex((g) => byG.get(g).some((r) => normLat(r.f) === curN)));
      let out = '<div class="wb-subtabs">';
      realG.forEach((g, idx) => {
        out += `<button type="button" class="wb-subtab${idx === def ? " on" : ""}" data-sub="${idx}">${gLabels[g]}</button>`;
      });
      out += "</div>";
      realG.forEach((g, idx) => {
        out += `<div class="wb-subpane" data-sub="${idx}"${idx === def ? "" : " hidden"}>${renderCases(byG.get(g))}</div>`;
      });
      return out;
    }
    return renderCases(parsed);
  }

  function buildGreekParadigm(list, morph, curForm, isVerb) {
    if (!list || !list.length) return "";
    const curN = normGrc(curForm);
    const parsed = list.map((x) => {
      const m = morph[x[1]] || ["", ""];
      return { f: x[0], code: m[0] || "", desc: m[1] || "" };
    });

    if (isVerb) {
      const tMap = { P: "Present", I: "Imperfect", F: "Future", A: "Aorist", X: "Perfect", Y: "Pluperfect" };
      const vMap = { A: "Active", M: "Middle", P: "Passive", D: "Deponent" };
      const mMap = { I: "Ind.", S: "Subj.", O: "Opt.", D: "Impv.", N: "Inf.", P: "Ptcp." };
      const byV = new Map();
      for (const r of parsed) {
        const m = r.code.match(/^V\.([PIFAXY])([AMPD])([ISODNP])(?:([123])([SP]))?/);
        if (!m) continue;
        const v = m[2];
        if (!byV.has(v)) byV.set(v, []);
        byV.get(v).push({ f: r.f, t: m[1], m: m[3], p: m[4], n: m[5] });
      }
      const voices = ["A", "M", "P", "D"].filter((v) => byV.has(v));
      const renderV = (rows) => {
        const finite = new Map();
        const nonFinite = new Map();
        for (const r of rows) {
          const lbl = `${tMap[r.t] || r.t} ${mMap[r.m] || r.m}`;
          if (r.p && r.n) {
            const slot = (r.n === "P" ? 3 : 0) + (Number(r.p) - 1);
            if (!finite.has(lbl)) finite.set(lbl, [[], [], [], [], [], []]);
            finite.get(lbl)[slot].push(r.f);
          } else {
            if (!nonFinite.has(lbl)) nonFinite.set(lbl, []);
            nonFinite.get(lbl).push(r.f);
          }
        }
        let h = "";
        if (finite.size) {
          h += '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Tense / Mood</th><th>1 sg.</th><th>2 sg.</th><th>3 sg.</th><th>1 pl.</th><th>2 pl.</th><th>3 pl.</th></tr></thead><tbody>';
          for (const [k, slots] of finite.entries()) {
            h += `<tr><th scope="row">${esc(k)}</th>${slots.map((arr) => `<td>${fmtCells(arr, curN, normGrc)}</td>`).join("")}</tr>`;
          }
          h += "</tbody></table></div>";
        }
        if (nonFinite.size) {
          h += '<div class="wb-p-nf">';
          for (const [k, arr] of nonFinite.entries()) {
            h += `<div><strong>${esc(k)}:</strong> ${fmtCells(arr.slice(0, 8), curN, normGrc)}</div>`;
          }
          h += "</div>";
        }
        return h;
      };
      if (voices.length <= 1) return voices.length ? renderV(byV.get(voices[0])) : "";
      const def = Math.max(0, voices.findIndex((v) => byV.get(v).some((r) => normGrc(r.f) === curN)));
      let out = '<div class="wb-subtabs">';
      voices.forEach((v, idx) => {
        out += `<button type="button" class="wb-subtab${idx === def ? " on" : ""}" data-sub="${idx}">${vMap[v]}</button>`;
      });
      out += "</div>";
      voices.forEach((v, idx) => {
        out += `<div class="wb-subpane" data-sub="${idx}"${idx === def ? "" : " hidden"}>${renderV(byV.get(v))}</div>`;
      });
      return out;
    }

    // Greek Noun / Pronoun / Adjective with Gender sub-tabs (e.g. οὗτος: Masc / Fem / Neut!)
    const gMap = { M: "Masculine", F: "Feminine", N: "Neuter" };
    const byG = new Map();
    for (const r of parsed) {
      const m = r.code.match(/^[A-Z]+\.([NGDAV])([SP])([MFN])?/);
      if (!m) continue;
      const g = m[3] || "All";
      if (!byG.has(g)) byG.set(g, []);
      byG.get(g).push({ f: r.f, c: m[1], n: m[2] });
    }
    const realG = ["M", "F", "N"].filter((g) => byG.has(g));
    const cases = [["N", "Nom."], ["G", "Gen."], ["D", "Dat."], ["A", "Acc."], ["V", "Voc."]];
    const renderCases = (rows) => {
      const grid = new Map(cases.map(([k]) => [k, { S: [], P: [] }]));
      let any = false;
      for (const r of rows) {
        if (grid.has(r.c)) {
          grid.get(r.c)[r.n].push(r.f);
          any = true;
        }
      }
      if (!any) return "";
      let h = '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Case</th><th>Singular</th><th>Plural</th></tr></thead><tbody>';
      for (const [k, label] of cases) {
        const row = grid.get(k);
        if (!row.S.length && !row.P.length) continue;
        h += `<tr><th scope="row">${label}</th><td>${fmtCells(row.S, curN, normGrc)}</td><td>${fmtCells(row.P, curN, normGrc)}</td></tr>`;
      }
      return h + "</tbody></table></div>";
    };

    if (realG.length > 1) {
      const def = Math.max(0, realG.findIndex((g) => byG.get(g).some((r) => normGrc(r.f) === curN)));
      let out = '<div class="wb-subtabs">';
      realG.forEach((g, idx) => {
        out += `<button type="button" class="wb-subtab${idx === def ? " on" : ""}" data-sub="${idx}">${gMap[g]}</button>`;
      });
      out += "</div>";
      realG.forEach((g, idx) => {
        out += `<div class="wb-subpane" data-sub="${idx}"${idx === def ? "" : " hidden"}>${renderCases(byG.get(g))}</div>`;
      });
      return out;
    }
    return renderCases(realG.length ? byG.get(realG[0]) : byG.get("All") || []);
  }

  function renderEtymHtml(etymObj) {
    const t = etymObj && etymObj.t ? String(etymObj.t).trim() : "";
    if (!t) return "";
    if (t.length <= 220) {
      return `<div class="wb-insp-row"><span class="wb-insp-k">ETYM.</span> ${esc(t)}</div>`;
    }
    const short = t.slice(0, 210).replace(/\s+\S*$/, "") + "…";
    return `<div class="wb-insp-row"><span class="wb-insp-k">ETYM.</span> <span class="wb-short">${esc(short)} <button type="button" class="wb-more-btn" data-expand="etym">+ more</button></span><span class="wb-full" hidden>${esc(t)} <button type="button" class="wb-more-btn" data-collapse="etym">− less</button></span></div>`;
  }

  function renderDescHtml(descArr) {
    if (!Array.isArray(descArr) || !descArr.length) return "";
    const fmt = (pair) => `${esc(pair[0])} <em>${esc(pair[1])}</em>`;
    if (descArr.length <= 4) {
      return `<div class="wb-insp-row"><span class="wb-insp-k">DESCENDANTS</span> ${descArr.map(fmt).join(" · ")}</div>`;
    }
    const head = descArr.slice(0, 4).map(fmt).join(" · ");
    const rest = descArr.length - 4;
    const all = descArr.map(fmt).join(" · ");
    return `<div class="wb-insp-row"><span class="wb-insp-k">DESCENDANTS</span> <span class="wb-short">${head} · <button type="button" class="wb-more-btn" data-expand="desc">+${rest} more</button></span><span class="wb-full" hidden>${all} <button type="button" class="wb-more-btn" data-collapse="desc">− less</button></span></div>`;
  }

  async function load(lang, ref, word) {
    const key = `${lang}|${ref}|${word}`;
    if (lookupCache.has(key)) return lookupCache.get(key);
    const rv = parseRef(ref);
    if (!rv) return null;

    let res = null;
    try {
      if (lang === "latin") {
        const [chData, latlex, latmorph] = await Promise.all([
          fetchJson(`../data/vul/JHN/${rv.ch}.json`),
          fetchJson("../data/latlex.json"),
          fetchJson("../data/latmorph.json"),
        ]);
        const vrow = chData && chData.find((r) => Number(r[0]) === rv.v);
        const target = normLat(word);
        const tok = vrow && (vrow[3] || []).find((t) => normLat(t[0]) === target);
        if (!tok || typeof tok[1] !== "number") return null;
        const li = tok[1];
        const mi = tok[2];
        const lex = latlex[li] || [];
        const lsid = lex[2];
        const bIdx = Math.floor(li / 500);
        const [lsBucket, lformsBucket, letymBucket, ldescBucket] = await Promise.all([
          typeof lsid === "number" ? fetchJson(`../data/ls/${Math.floor(lsid / 500)}.json`) : Promise.resolve(null),
          fetchJson(`../data/lforms/${bIdx}.json`),
          fetchJson(`../data/letym/${bIdx}.json`),
          fetchJson(`../data/ldesc/${bIdx}.json`),
        ]);
        const lsEntry = lsBucket && lsBucket[lsid];
        const headword = (lsEntry && lsEntry[0]) || lex[0] || word;
        const rawDef = (lsEntry && lsEntry[1]) || "";
        const senses = rawDef ? rawDef.split(";").map((s) => s.trim()).filter(Boolean) : [];
        const srcName = lsEntry && lsEntry[2] === 2 ? "Whitaker’s Words" : "Lewis & Short";
        const isVerb = lex[1] === "VERB" || lex[1] === "AUX";
        const chartHtml = buildLatinParadigm(lformsBucket && lformsBucket[li], latmorph, tok[0], lex[1]);
        const lem = lex[0] || word;
        const latTabs = [];
        if (senses.length) latTabs.push({ key: "defs", label: srcName, senses });
        if (chartHtml) latTabs.push({ key: "chart", label: isVerb ? "Conjugation" : "Declension", html: chartHtml });
        res = {
          lemma: lem,
          headword,
          morphHtml: latinMorphBadges(tok[0], typeof mi === "number" ? latmorph[mi] : ""),
          tabs: latTabs,
          etymHtml: renderEtymHtml(letymBucket && letymBucket[li]),
          descHtml: renderDescHtml(ldescBucket && ldescBucket[li]),
          links: [
            ["Perseus", `https://www.perseus.tufts.edu/hopper/morph?la=la&l=${encodeURIComponent(tok[0])}`],
            ["Logeion", `https://logeion.uchicago.edu/${encodeURIComponent(lem)}`],
            ["Wiktionary", `https://en.wiktionary.org/wiki/${encodeURIComponent(lem)}#Latin`],
          ],
        };
      } else {
        const [chData, lexicon, morph] = await Promise.all([
          fetchJson(`../data/John/${rv.ch}.json`),
          fetchJson("../data/lexicon.json"),
          fetchJson("../data/morph.json"),
        ]);
        const vrow = chData && chData.find((r) => Number(r[0]) === rv.v);
        const target = normGrc(word);
        const tok = vrow && (vrow[1] || []).find((t) => normGrc(t[0]) === target);
        if (!tok || typeof tok[1] !== "number") return null;
        const li = tok[1];
        const mi = tok[2];
        const lex = lexicon[li] || [];
        const mEntry = (typeof mi === "number" && morph[mi]) || ["", ""];
        const isVerb = (mEntry[0] || "").startsWith("V.");
        const b100 = Math.floor(li / 100);
        const b500 = Math.floor(li / 500);
        const [dictBucket, lsjBucket, formsBucket, etymBucket, descBucket] = await Promise.all([
          fetchJson(`../data/dict/${b100}.json`),
          fetchJson(`../data/lsj/${b100}.json`),
          fetchJson(`../data/forms/${b100}.json`),
          fetchJson(`../data/etym/${b500}.json`),
          fetchJson(`../data/desc/${b100}.json`),
        ]);
        const dictEntry = dictBucket && dictBucket[li];
        const asSenses = dictEntry && Array.isArray(dictEntry.s) && dictEntry.s.length
          ? dictEntry.s.filter(Boolean)
          : (dictEntry && dictEntry.g ? [dictEntry.g] : []);
        const lsjEntry = lsjBucket && lsjBucket[li];
        const lsjSenses = (lsjEntry && Array.isArray(lsjEntry.s) ? lsjEntry.s : []).filter(Boolean);
        const formsEntry = formsBucket && formsBucket[li];
        const formsList = formsEntry
          ? (Array.isArray(formsEntry) ? formsEntry : (formsEntry.f || []).concat(formsEntry.nf || []))
          : [];
        const chartHtml = buildGreekParadigm(formsList, morph, tok[0], isVerb);
        const lem = lex[0] || word;
        const strongsId = (lsjEntry && lsjEntry.id) || (dictEntry && dictEntry.id) || "";
        const links = [
          ["Perseus", `https://www.perseus.tufts.edu/hopper/morph?la=greek&l=${encodeURIComponent(tok[0])}`],
          ["Logeion", `https://logeion.uchicago.edu/${encodeURIComponent(lem)}`],
        ];
        if (strongsId && /^G\d+$/i.test(strongsId)) {
          links.push([strongsId.toUpperCase(), `https://biblehub.com/greek/${strongsId.slice(1)}.htm`]);
        }
        links.push(["Wiktionary", `https://en.wiktionary.org/wiki/${encodeURIComponent(lem)}#Ancient_Greek`]);
        const tabs = [];
        if (asSenses.length) tabs.push({ key: "as", label: "Abbott-Smith", senses: asSenses });
        if (lsjSenses.length) tabs.push({ key: "lsj", label: "LSJ", senses: lsjSenses });
        if (chartHtml) tabs.push({ key: "chart", label: isVerb ? "Conjugation" : "Declension", html: chartHtml });
        res = {
          lemma: lem,
          headword: "",
          morphHtml: greekMorphBadges(tok[0], mEntry[1]),
          tabs,
          etymHtml: renderEtymHtml(etymBucket && etymBucket[li]),
          descHtml: renderDescHtml(descBucket && descBucket[li]),
          links,
        };
      }
    } catch {
      res = null;
    }
    lookupCache.set(key, res);
    return res;
  }

  function renderInto(container, entry, activeTab, onTabChange) {
    const tabs = entry.tabs || [];
    const tab = tabs.some((t) => t.key === activeTab) ? activeTab : (tabs[0] ? tabs[0].key : null);
    let html = "";
    if (entry.morphHtml) html += entry.morphHtml;
    if (tabs.length) {
      html += '<div class="wb-insp-tabs">';
      for (const t of tabs) {
        html += `<button type="button" class="wb-insp-tab${tab === t.key ? " on" : ""}" data-tab="${esc(t.key)}">${esc(t.label)}</button>`;
      }
      html += "</div>";
      for (const t of tabs) {
        const inner = t.html
          ? t.html
          : `<ol class="wb-senses">${(t.senses || []).slice(0, 6).map((s) => `<li>${esc(s)}</li>`).join("")}</ol>`;
        html += `<div class="wb-insp-pane" data-pane="${esc(t.key)}"${tab === t.key ? "" : " hidden"}>${inner}</div>`;
      }
    }
    if (entry.etymHtml) html += entry.etymHtml;
    if (entry.descHtml) html += entry.descHtml;
    if (entry.links && entry.links.length) {
      html += `<div class="wb-insp-links">${entry.links.map(([l, u]) => `<a href="${u}" target="_blank" rel="noopener noreferrer">${esc(l)}</a>`).join("")}</div>`;
    }
    container.innerHTML = html;

    container.querySelectorAll(".wb-pill[data-g]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const box = container.querySelector(".wb-ghelp");
        const k = btn.dataset.g;
        const txt = GRAM[k] || "";
        if (!box || !txt) return;
        if (!box.hidden && box.dataset.g === k) {
          box.hidden = true;
          btn.classList.remove("on");
          return;
        }
        container.querySelectorAll(".wb-pill.on").forEach((b) => b.classList.remove("on"));
        btn.classList.add("on");
        box.dataset.g = k;
        box.textContent = txt;
        box.hidden = false;
      });
    });
    container.querySelectorAll(".wb-insp-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        const next = btn.dataset.tab;
        onTabChange(next);
        container.querySelectorAll(".wb-insp-tab").forEach((b) => b.classList.toggle("on", b.dataset.tab === next));
        container.querySelectorAll(".wb-insp-pane").forEach((p) => { p.hidden = p.dataset.pane !== next; });
      });
    });
    container.querySelectorAll(".wb-subtab").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = btn.dataset.sub;
        const wrap = btn.closest(".wb-insp-pane");
        if (!wrap) return;
        wrap.querySelectorAll(".wb-subtab").forEach((b) => b.classList.toggle("on", b.dataset.sub === idx));
        wrap.querySelectorAll(".wb-subpane").forEach((p) => { p.hidden = p.dataset.sub !== idx; });
      });
    });
    container.querySelectorAll("[data-expand]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const row = btn.closest(".wb-insp-row");
        if (!row) return;
        row.querySelector(".wb-short").hidden = true;
        row.querySelector(".wb-full").hidden = false;
      });
    });
    container.querySelectorAll("[data-collapse]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const row = btn.closest(".wb-insp-row");
        if (!row) return;
        row.querySelector(".wb-full").hidden = true;
        row.querySelector(".wb-short").hidden = false;
      });
    });
  }

  window.GallicantusParadigm = { load, renderInto };
})();
