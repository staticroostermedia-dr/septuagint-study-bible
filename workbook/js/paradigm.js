/* Per-word Conjugation & Declension paradigm loader for the Gallicantus Workbook.
   Reads the exact same ../data/lforms/ (Latin) and ../data/forms/ (Greek) buckets
   that power the Study Bible reader's word inspector. */
(function () {
  const jsonCache = new Map();
  const lookupCache = new Map();

  function fetchJson(url) {
    if (!jsonCache.has(url)) {
      jsonCache.set(
        url,
        fetch(url).then((r) => {
          if (!r.ok) throw new Error(url + " " + r.status);
          return r.json();
        }),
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

  function buildLatinHtml(list, latmorph, curForm, lemmaPos) {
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
      return { f: x[0], n: x[2] || 0, kv };
    });

    const isVerb = lemmaPos === "VERB" || lemmaPos === "AUX";
    if (isVerb) {
      const tenseLabel = (kv) => {
        const t = kv.Tense || "";
        const a = kv.Aspect || "";
        const m = kv.Mood || "Ind";
        const v = kv.Voice || "Act";
        const vf = kv.VerbForm || "Fin";
        if (vf === "Inf") return `Infinitive (${t === "Past" ? "Perf." : "Pres."} ${v === "Pass" ? "Pass." : "Act."})`;
        if (vf === "Part") return `Participle (${t === "Past" ? "Perf." : t === "Fut" ? "Fut." : "Pres."} ${v === "Pass" ? "Pass." : "Act."})`;
        if (vf === "Ger" || vf === "Gdv") return vf === "Gdv" ? "Gerundive" : "Gerund";
        let tn = t === "Past" && a === "Imp" ? "Imperfect" : t === "Past" ? "Perfect" : t === "Fut" && a === "Perf" ? "Fut. Perf." : t === "Fut" ? "Future" : t === "Pqp" ? "Pluperfect" : "Present";
        const mn = m === "Sub" ? "Subj." : m === "Imp" ? "Impv." : "Ind.";
        const vn = v === "Pass" ? " Pass." : "";
        return `${tn} ${mn}${vn}`;
      };

      const order = [
        "Present Ind.", "Present Ind. Pass.",
        "Imperfect Ind.", "Imperfect Ind. Pass.",
        "Future Ind.", "Future Ind. Pass.",
        "Perfect Ind.", "Perfect Ind. Pass.",
        "Pluperfect Ind.", "Pluperfect Ind. Pass.",
        "Fut. Perf. Ind.", "Fut. Perf. Ind. Pass.",
        "Present Subj.", "Present Subj. Pass.",
        "Imperfect Subj.", "Imperfect Subj. Pass.",
        "Perfect Subj.", "Pluperfect Subj.",
        "Present Impv.", "Present Impv. Pass.",
      ];
      const finite = new Map();
      const nonFinite = new Map();
      for (const r of parsed) {
        const lbl = tenseLabel(r.kv);
        const p = r.kv.Person;
        const num = r.kv.Number;
        if (p && num) {
          const slot = (num === "Plur" ? 3 : 0) + (Number(p) - 1);
          if (!finite.has(lbl)) finite.set(lbl, [[], [], [], [], [], []]);
          finite.get(lbl)[slot].push(r.f);
        } else {
          if (!nonFinite.has(lbl)) nonFinite.set(lbl, []);
          nonFinite.get(lbl).push(r.f);
        }
      }

      const keys = [...finite.keys()].sort((a, b) => {
        const ia = order.indexOf(a);
        const ib = order.indexOf(b);
        return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
      });

      let html = "";
      if (keys.length) {
        html += '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Tense / Mood</th><th>1 sg.</th><th>2 sg.</th><th>3 sg.</th><th>1 pl.</th><th>2 pl.</th><th>3 pl.</th></tr></thead><tbody>';
        for (const k of keys) {
          const slots = finite.get(k);
          html += `<tr><th scope="row">${esc(k)}</th>${slots.map((arr) => `<td>${fmtCells(arr, curN, normLat)}</td>`).join("")}</tr>`;
        }
        html += "</tbody></table></div>";
      }
      if (nonFinite.size) {
        html += '<div class="wb-p-nf">';
        for (const [k, arr] of nonFinite.entries()) {
          html += `<div><strong>${esc(k)}:</strong> ${fmtCells(arr.slice(0, 6), curN, normLat)}</div>`;
        }
        html += "</div>";
      }
      return html;
    }

    // Noun / Pronoun / Adjective declension
    const cases = [
      ["Nom", "Nom."],
      ["Gen", "Gen."],
      ["Dat", "Dat."],
      ["Acc", "Acc."],
      ["Abl", "Abl."],
      ["Voc", "Voc."],
    ];
    const grid = new Map(cases.map(([k]) => [k, { Sing: [], Plur: [] }]));
    let hasAny = false;
    for (const r of parsed) {
      const c = r.kv.Case;
      const num = r.kv.Number === "Plur" ? "Plur" : "Sing";
      if (c && grid.has(c)) {
        grid.get(c)[num].push(r.f);
        hasAny = true;
      }
    }
    if (!hasAny) return "";
    let html = '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Case</th><th>Singular</th><th>Plural</th></tr></thead><tbody>';
    for (const [k, label] of cases) {
      const row = grid.get(k);
      if (!row.Sing.length && !row.Plur.length) continue;
      html += `<tr><th scope="row">${label}</th><td>${fmtCells(row.Sing, curN, normLat)}</td><td>${fmtCells(row.Plur, curN, normLat)}</td></tr>`;
    }
    html += "</tbody></table></div>";
    return html;
  }

  function buildGreekHtml(list, morph, curForm, isVerb) {
    if (!list || !list.length) return "";
    const curN = normGrc(curForm);
    const parsed = list.map((x) => {
      const m = morph[x[1]] || ["", ""];
      return { f: x[0], code: m[0] || "", desc: m[1] || "" };
    });

    if (isVerb) {
      const tMap = { P: "Present", I: "Imperfect", F: "Future", A: "Aorist", X: "Perfect", Y: "Pluperfect" };
      const vMap = { A: "Act.", M: "Mid.", P: "Pass.", D: "Dep." };
      const mMap = { I: "Ind.", S: "Subj.", O: "Opt.", D: "Impv.", N: "Inf.", P: "Ptcp." };
      const finite = new Map();
      const nonFinite = new Map();

      for (const r of parsed) {
        const m = r.code.match(/^V\.([PIFAXY])([AMPD])([ISODNP])(?:([123])([SP]))?/);
        if (!m) continue;
        const tn = tMap[m[1]] || m[1];
        const vn = vMap[m[2]] || m[2];
        const mn = mMap[m[3]] || m[3];
        const lbl = `${tn} ${vn} ${mn}`;
        if (m[4] && m[5]) {
          const slot = (m[5] === "P" ? 3 : 0) + (Number(m[4]) - 1);
          if (!finite.has(lbl)) finite.set(lbl, [[], [], [], [], [], []]);
          finite.get(lbl)[slot].push(r.f);
        } else {
          if (!nonFinite.has(lbl)) nonFinite.set(lbl, []);
          nonFinite.get(lbl).push(r.f);
        }
      }

      let html = "";
      if (finite.size) {
        html += '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Tense / Mood</th><th>1 sg.</th><th>2 sg.</th><th>3 sg.</th><th>1 pl.</th><th>2 pl.</th><th>3 pl.</th></tr></thead><tbody>';
        for (const [k, slots] of finite.entries()) {
          html += `<tr><th scope="row">${esc(k)}</th>${slots.map((arr) => `<td>${fmtCells(arr, curN, normGrc)}</td>`).join("")}</tr>`;
        }
        html += "</tbody></table></div>";
      }
      if (nonFinite.size) {
        html += '<div class="wb-p-nf">';
        for (const [k, arr] of nonFinite.entries()) {
          html += `<div><strong>${esc(k)}:</strong> ${fmtCells(arr.slice(0, 6), curN, normGrc)}</div>`;
        }
        html += "</div>";
      }
      return html;
    }

    // Greek Noun / Pronoun / Adjective declension
    const cases = [
      ["N", "Nom."],
      ["G", "Gen."],
      ["D", "Dat."],
      ["A", "Acc."],
      ["V", "Voc."],
    ];
    const grid = new Map(cases.map(([k]) => [k, { S: [], P: [] }]));
    let hasAny = false;
    for (const r of parsed) {
      const m = r.code.match(/^[A-Z]+\.([NGDAV])([SP])/);
      if (m && grid.has(m[1])) {
        grid.get(m[1])[m[2]].push(r.f);
        hasAny = true;
      }
    }
    if (!hasAny) return "";
    let html = '<div class="wb-p-scroll"><table class="data wb-p-tbl"><thead><tr><th>Case</th><th>Singular</th><th>Plural</th></tr></thead><tbody>';
    for (const [k, label] of cases) {
      const row = grid.get(k);
      if (!row.S.length && !row.P.length) continue;
      html += `<tr><th scope="row">${label}</th><td>${fmtCells(row.S, curN, normGrc)}</td><td>${fmtCells(row.P, curN, normGrc)}</td></tr>`;
    }
    html += "</tbody></table></div>";
    return html;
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
        const vrow = chData.find((r) => Number(r[0]) === rv.v);
        if (!vrow) return null;
        const target = normLat(word);
        const tok = (vrow[3] || []).find((t) => normLat(t[0]) === target);
        if (!tok || typeof tok[1] !== "number") return null;
        const li = tok[1];
        const lex = latlex[li] || [];
        const bucket = await fetchJson(`../data/lforms/${Math.floor(li / 500)}.json`);
        const list = bucket && bucket[li];
        if (!list || !list.length) return null;
        const isVerb = lex[1] === "VERB" || lex[1] === "AUX";
        const html = buildLatinHtml(list, latmorph, tok[0], lex[1]);
        if (html) {
          res = { label: isVerb ? "Conjugation" : "Declension", lemma: lex[0] || word, html };
        }
      } else {
        const [chData, lexicon, morph] = await Promise.all([
          fetchJson(`../data/John/${rv.ch}.json`),
          fetchJson("../data/lexicon.json"),
          fetchJson("../data/morph.json"),
        ]);
        const vrow = chData.find((r) => Number(r[0]) === rv.v);
        if (!vrow) return null;
        const target = normGrc(word);
        const tok = (vrow[1] || []).find((t) => normGrc(t[0]) === target);
        if (!tok || typeof tok[1] !== "number") return null;
        const li = tok[1];
        const lex = lexicon[li] || [];
        const code = (morph[tok[2]] || [""])[0] || "";
        const isVerb = code.startsWith("V.");
        const bucket = await fetchJson(`../data/forms/${Math.floor(li / 500)}.json`);
        const entry = bucket && bucket[li];
        const list = entry && (Array.isArray(entry) ? entry : entry.f);
        if (!list || !list.length) return null;
        const html = buildGreekHtml(list, morph, tok[0], isVerb);
        if (html) {
          res = { label: isVerb ? "Conjugation" : "Declension", lemma: lex[0] || word, html };
        }
      }
    } catch {
      res = null;
    }
    lookupCache.set(key, res);
    return res;
  }

  window.GallicantusParadigm = { load };
})();
