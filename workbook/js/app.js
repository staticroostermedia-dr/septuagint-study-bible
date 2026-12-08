/* Gallicantus workbook UI — vanilla JS, data-driven from GALLICANTUS_DATA. */
(function () {
  "use strict";
  const E = window.GallicantusEngine;
  const $root = document.getElementById("app");

  function el(tag, attrs, ...children) {
    const node = document.createElement(tag);
    if (attrs) {
      for (const [key, value] of Object.entries(attrs)) {
        if (value == null || value === false) continue;
        if (key === "class") node.className = value;
        else if (key === "dataset") Object.assign(node.dataset, value);
        else if (key.startsWith("on") && typeof value === "function") node.addEventListener(key.slice(2).toLowerCase(), value);
        else if (key === "style" && typeof value === "object") Object.assign(node.style, value);
        else if (value === true) node.setAttribute(key, "");
        else node.setAttribute(key, String(value));
      }
    }
    for (const child of children.flat()) {
      if (child == null || child === false) continue;
      node.appendChild(typeof child === "string" ? document.createTextNode(child) : child);
    }
    return node;
  }

  function text(s) { return el("p", null, s); }
  function h2(s) { return el("h2", null, s); }

  function button({ label, variant, onClick, disabled, greek }) {
    const cls = [variant || "", greek ? "greek" : ""].filter(Boolean).join(" ");
    return el("button", { type: "button", class: cls || undefined, disabled: !!disabled, onClick }, label);
  }

  function wrap(...children) {
    return el("div", { class: "wrap" }, ...children);
  }

  function table(columns, rows) {
    const thead = el("thead", null, el("tr", null, ...columns.map((c) => el("th", null, c))));
    const tbody = el(
      "tbody",
      null,
      ...rows.map((row) => el("tr", null, ...row.map((cell) => el("td", null, cell)))),
    );
    return el("table", { class: "data" }, thead, tbody);
  }

  function status(tone, message) {
    return el("div", { class: `status ${tone}`, role: "status" }, ...(Array.isArray(message) ? message : [message]));
  }

  function callout(lead, body) {
    return el("div", { class: "callout info" }, el("div", { class: "lead" }, lead), el("div", null, body));
  }

  function properties(items) {
    return el(
      "div",
      { class: "props" },
      ...items.map((item) =>
        el("div", { class: "row" }, el("div", { class: "label" }, item.label), el("div", { class: "value" }, item.value)),
      ),
    );
  }

  function section({ heading, caption, collapsible, open, children }) {
    if (collapsible) {
      return el(
        "details",
        { class: "section collapsible", open: open ? true : undefined },
        el("summary", null, heading),
        caption ? el("p", { class: "caption" }, caption) : null,
        ...children,
      );
    }
    return el("section", { class: "section" }, heading ? h2(heading) : null, caption ? el("p", { class: "caption" }, caption) : null, ...children);
  }

  function segmented(options, value, onChange) {
    const opts = options.map((opt) => (typeof opt === "string" ? { value: opt, label: opt } : opt));
    const buttons = opts.map((opt) => {
      const btn = button({
        label: opt.label,
        onClick: () => {
          if (opt.value !== value) onChange(opt.value);
        },
      });
      btn.setAttribute("aria-pressed", opt.value === value ? "true" : "false");
      return btn;
    });
    return el("div", { class: "seg", role: "tablist" }, ...buttons);
  }

  function stepper(centerText, onBack, onNext, backDisabled, nextDisabled) {
    return el(
      "div",
      { class: "stepper" },
      button({
        label: "←",
        onClick: onBack,
        disabled: !!backDisabled,
      }),
      el("div", { class: "count" }, centerText),
      button({
        label: "→",
        onClick: onNext,
        disabled: !!nextDisabled,
      }),
    );
  }

  function renderRules(cards) {
    return cards.map((card) =>
      section({
        heading: card.title,
        children: [
          card.rule ? text(card.rule) : null,
          card.columns && card.rows ? table(card.columns, card.rows) : null,
          card.example ? text(`Example: ${card.example}`) : null,
          card.notThis ? text(`Not this: ${card.notThis}`) : null,
          card.useThis ? text(`Use this: ${card.useThis}`) : null,
          card.because ? text(card.because) : null,
        ],
      }),
    );
  }

  const COURSES = {
    greek: { label: "John Gk · 50", file: "data/unit1.json" },
    latin: { label: "John Lat · 50", file: "data/latin_unit1.json?v=7" },
    didache: { label: "Didache · 16", file: "data/didache_unit1.json" },
    "lp-grc": { label: "Lord’s Prayer Gk · 5", file: "data/lords_prayer_greek.json" },
    "lp-lat": { label: "Lord’s Prayer Lat · 5", file: "data/lords_prayer_latin.json" },
    "oe-lp": { label: "Old English · 12 (Dev)", file: "data/old_english_unit1.json?v=3" },
    "heb": { label: "Hebrew · 10 (Dev)", file: "data/hebrew_unit1.json?v=2" },
    "got": { label: "Gothic · 5 (Dev)", file: "data/gothic_unit1.json?v=2" },
    "syr": { label: "Syriac · 5 (Dev)", file: "data/syriac_unit1.json?v=2" },
    "chu": { label: "Slavonic · 5 (Dev)", file: "data/slavonic_unit1.json?v=2" },
  };
  let activeCourse = (() => {
    try {
      const q = new URLSearchParams(window.location.search).get("course");
      if (q && COURSES[q]) return q;
      const saved = localStorage.getItem("gallicantus-wb-course");
      if (saved && COURSES[saved]) return saved;
    } catch {}
    return "greek";
  })();

  function loadCourse(courseId) {
    activeCourse = COURSES[courseId] ? courseId : "greek";
    try { localStorage.setItem("gallicantus-wb-course", activeCourse); } catch {}
    const file = COURSES[activeCourse].file;
    fetch(file)
      .then((res) => {
        if (!res.ok) throw new Error("Could not load " + file);
        return res.json();
      })
      .then(start)
      .catch((err) => {
        if (typeof document !== "undefined" && document.body) {
        document.body.classList.toggle("wb-pop", opened !== null);
      }

      $root.replaceChildren(
          el("div", { class: "error" }, text("The workbook data did not load. Open this folder through a simple static server (see README.md), or make sure js/data.js is present."), el("pre", null, String(err))),
        );
      });
  }

  // Bootstrap runs at the bottom of the IIFE after GRAMMAR_RE and start() are initialized.

  const GRAMMAR_GLOSSARY = [
    ["ablative of comparison", "Ablative of Comparison", "With a comparative adjective (like prior or major), Latin puts the thing compared in the bare ablative instead of using quam (“than”).", "Example: prior me = “before me / greater than I” (John 1:15)."],
    ["ablative of time", "Ablative of Time When", "Using the bare ablative case (with no preposition) to state WHEN an event happened.", "Example: Altera die = “on the next day” (John 1:29); die tertia = “on the third day.”"],
    ["ablative of agent", "Ablative of Personal Agent", "With a passive verb or participle, a/ab + ablative names the person who performed the action.", "Example: missus a Deo = “sent by God” (John 1:6)."],
    ["dative of possession", "Dative of Possession", "Using a dative pronoun/noun with a form of sum (“to be”) to show ownership.", "Example: cui nomen erat Joannes = lit. “to whom the name was John” = “whose name was John.”"],
    ["passive periphrastic", "Passive Periphrastic", "A Latin gerundive (-ndus, -nda, -ndum) + sum expressing necessity, obligation, or destiny (“must be / to be done”).", "Example: qui scribendi sunt = “which would have to be written” (John 21:25)."],
    ["complementary infinitive", "Complementary Infinitive", "An infinitive that completes the meaning of a main verb like volo (“wish”), possum (“be able”), or debeo (“ought”).", "Example: voluit exire = “he wished to go forth” (John 1:43)."],
    ["predicate nominative", "Predicate Nominative", "A noun or adjective in the nominative case linked to the subject by a linking verb (like sum or passive vocor).", "Example: Deus erat Verbum (John 1:1); tu vocaberis Cephas (John 1:42)."],
    ["sequence of tenses", "Sequence of Tenses", "The rule matching a subordinate subjunctive’s tense to the main verb: present/future main verbs take present/perfect subjunctive; past main verbs take imperfect/pluperfect subjunctive.", "Example: venit ut perhiberet (past → impf. subj., John 1:7)."],
    ["future perfect", "Future Perfect Tense", "An action that WILL HAVE BEEN completed prior to another future action.", "Example: qui audierint, vivent = “those who shall have heard will live” (John 5:25)."],
    ["historical present", "Historical Present", "Using a present-tense verb to narrate a past event so the scene feels immediate and vivid.", "Example: dicit (“he says / said”) in John 1:36."],
    ["contrary-to-fact", "Contrary-to-Fact Condition", "An “if … then” sentence whose premise is false (imperfect subjunctive for present time; pluperfect subjunctive for past time).", "Example: Si ex hoc mundo esset regnum meum… (John 18:36)."],
    ["semi-deponent", "Semi-Deponent Verb", "A verb with active forms in the present system, but passive-looking forms (with active meaning) in the perfect system.", "Example: confido, confidere, confisus sum (“to trust”)."],
    ["jussive", "Jussive Subjunctive", "An independent 3rd-person present subjunctive expressing a command or exhortation (“let him / let them…”).", "Example: veniat ad me et bibat = “let him come to me and drink” (John 7:37)."],
    ["substantive", "Substantive Adjective / Participle", "An adjective or participle standing alone as a noun without an expressed noun beside it.", "Example: sui = “his own people”; discumbentibus = “to those reclining.”"],
    ["syncopated", "Syncopated Perfect", "A shortened perfect form that drops -v- or -vi- between vowels.", "Example: audiverunt → audierunt (John 1:37); novisti → nosti (John 21:17)."],
    ["ablative absolute", "Ablative Absolute", "A noun + participle in the ablative case that sets the background time, cause, or condition of a sentence.", "English parallel: “With the bridge cut, the enemy halted.”"],
    ["partitive genitive", "Partitive Genitive", "A genitive noun naming the whole group out of which a part is taken.", "Example: “the bravest OF all these.”"],
    ["articular infinitive", "Articular Infinitive", "A Greek infinitive with a neuter article (τό, τοῦ, τῷ) in front, turning a verb action into a noun.", "Example: μετὰ τὸ ἐμπλησθῆναι = “after being filled.”"],
    ["historical infinitive", "Historical Infinitive", "A bare Latin infinitive used as a vivid past-tense main verb to show rapid or repeated action.", "Example: Caesar frumentum flagitare = “Caesar kept demanding grain.”"],
    ["historic present", "Historic Present", "Using a present-tense verb to narrate a past event so the scene feels immediate and vivid.", "English parallel: “So he walks in and says…”"],
    ["indirect discourse", "Indirect Discourse", "Reporting what someone said or thought without quotation marks (often using accusative + infinitive).", "Example: “He said that he was not the Christ.”"],
    ["indirect statement", "Indirect Statement", "Reporting a statement without direct quotes — Latin and Greek often use accusative + infinitive or ὅτι.", "Example: “He says that they are coming.”"],
    ["indirect question", "Indirect Question", "A question embedded inside a statement — Latin puts its verb in the subjunctive.", "Example: “They asked who he was.”"],
    ["purpose clause", "Purpose Clause", "A clause explaining WHY an action is done (“in order that / so that”), usually taking the subjunctive.", "Greek: ἵνα / ὅπως + subjunctive; Latin: ut / ne + subjunctive."],
    ["result clause", "Result Clause", "A clause showing the OUTCOME of an action (“so … that”).", "Greek: ὥστε; Latin: ut + subjunctive."],
    ["relative pronoun", "Relative Pronoun", "A connecting pronoun (“who, which, that”) that links a descriptive clause back to a noun.", "Greek: ὅς, ἥ, ὅ; Latin: quī, quae, quod."],
    ["superlative", "Superlative", "The highest degree of an adjective or adverb (“most …” or “-est”).", "English: “bravest, largest, most quickly.”"],
    ["comparative", "Comparative", "The “more …” or “-er” degree of an adjective or adverb, comparing two things.", "English: “greater, braver, easier.”"],
    ["declension", "Declension", "One of the noun families (1st–3rd in Greek; 1st–5th in Latin) that share the same set of case endings.", "Example: 2nd declension Greek nouns like λόγος, θεός."],
    ["conjugation", "Conjugation", "One of the verb families (-ω / -μι in Greek; 1st–4th in Latin) that share the same pattern of personal endings.", "Example: 1st conjugation Latin verbs have -āre."],
    ["nominative", "Nominative Case", "The subject case — marks who or what is doing the action of the verb (or linked by “is”).", "Example: “In the beginning was the WORD” (ὁ λόγος)."],
    ["genitive", "Genitive Case", "The “of” case — shows possession, origin, or the whole group something belongs to.", "Example: “children OF God” (τέκνα θεοῦ)."],
    ["dative", "Dative Case", "The “to / for / in” case — marks the indirect object, location, or means.", "Example: “in the beginning” (ἐν ἀρχῇ)."],
    ["accusative", "Accusative Case", "The direct-object case — marks who or what receives the verb’s action, or motion toward.", "Example: “with God” (πρὸς τὸν θεόν)."],
    ["ablative", "Ablative Case", "Latin’s “by, with, from, in” case — expresses means, manner, separation, time, or place.", "Example: “in the beginning” (in principio)."],
    ["vocative", "Vocative Case", "The case of direct address — used when calling out to someone by name or title.", "Example: “Rabbi” / “Lord” (κύριε)."],
    ["locative", "Locative Case", "A special “at / in” case preserved in Latin for city names and domus (“home”).", "Example: domī = “at home”, Rōmae = “in Rome.”"],
    ["aorist", "Aorist Tense", "Greek’s simple past tense viewing an action as a single, whole event (without stressing duration).", "Example: ἐγένετο (“came into being”), ἦλθεν (“came”)."],
    ["imperfect", "Imperfect Tense", "A past tense showing ongoing, repeated, or background action (“was doing / used to do”).", "Example: ἦν (“was”), erat (“was”)."],
    ["pluperfect", "Pluperfect Tense", "The “past-before-the-past” tense, translated with “had …”", "Example: “what they HAD decided.”"],
    ["subjunctive", "Subjunctive Mood", "The mood of possibility, purpose, wish, doubt, or exhortation — rather than bare fact.", "Example: ἵνα πιστεύσωσιν (“so that they might believe”)."],
    ["imperative", "Imperative Mood", "The command mood — used for orders, requests, or invitations.", "Example: ἔρχου καὶ ἴδε (“Come and see!”)."],
    ["optative", "Optative Mood", "Greek’s mood of wish (“may it be!”) and polite/secondary possibility.", "Example: μὴ γένοιτο = “May it never be!”"],
    ["indicative", "Indicative Mood", "The mood of straightforward statements of fact and direct questions.", "Example: “The Word was with God.”"],
    ["infinitive", "Infinitive", "The basic “to …” form of a verb (e.g., “to be, to become”), often completing another verb.", "Example: γενέσθαι (“to become”)."],
    ["participle", "Participle", "A verbal adjective (“-ing” or “having -ed”) that describes a noun while still carrying verb action.", "Example: ἐρχόμενον (“coming into the world”)."],
    ["deponent", "Deponent Verb", "A verb that looks passive/middle in form, but translates ACTIVELY.", "Example: γίνομαι (“I become”), ἔρχομαι (“I come”)."],
    ["middle", "Middle Voice", "A Greek verb voice where the subject acts on or for themselves (often reflexive or deponent).", "Example: ἀποκρίνομαι (“I answer”)."],
    ["passive", "Passive Voice", "The verb voice where the subject RECEIVES the action rather than doing it.", "Example: ἐγεννήθησαν (“they were born”)."],
    ["gerundive", "Gerundive", "A Latin verbal adjective in -ndus expressing necessity or purpose (“to be done”).", "Example: ad omnia pericula subeunda."],
    ["gerund", "Gerund", "A Latin verbal noun in -ndum (“-ing”), often used with ad to show purpose.", "Example: ad deliberandum (“for deliberating”)."],
    ["supine", "Supine", "A Latin verbal noun ending in -um used after verbs of motion to express purpose.", "Example: rogatum auxilium (“to ask for help”)."],
    ["enclitic", "Enclitic", "A short word that leans onto the end of the word before it (often shifting its accent).", "Greek: ἐστίν, τις, τε; Latin: -que, -ne."],
    ["reflexive", "Reflexive Pronoun", "A pronoun pointing back to the subject of its own clause (“himself, herself, themselves”).", "Greek: ἑαυτόν; Latin: sē, sibi, suus."],
    ["antecedent", "Antecedent", "The earlier noun that a pronoun (like “who” or “which”) refers back to.", "Example: “the light WHICH shines” → “light” is the antecedent."],
    ["augment", "Augment", "The ἐ- prefix (or lengthened opening vowel) added to Greek verbs to mark past tenses (imperfect & aorist).", "Example: λύω (“I loose”) → ἔλυον (“I was loosing”)."],
    ["reduplication", "Reduplication", "Repeating a verb’s opening consonant to form the perfect stem.", "Greek: γέ-γονεν (“has come to be”), γέ-γραπται (“it stands written”)."],
    ["impersonal", "Impersonal Verb", "A verb used only in the 3rd-person singular with “it” as subject (no personal actor).", "Example: δεῖ (“it is necessary”), oportet (“it is right”)."],
    ["litotes", "Litotes", "Deliberate understatement using a double negative to make a point more strongly.", "Example: non nulli (“not none”) = “several.”"],
    ["asyndeton", "Asyndeton", "Omitting “and” between items or clauses for speed, punch, and dramatic impact.", "Example: “Come, see.”"],
    ["polysyndeton", "Polysyndeton", "Repeating “and” (καί / et) before every item for solemnity or emphasis.", "Example: “the way AND the truth AND the life.”"],
    ["prohibition", "Prohibition", "A negative command (“do not …”). Greek uses μή + present imperative or aorist subjunctive.", "Example: μὴ θαυμάσῃς = “do not marvel!”"],
  ];

  const GRAMMAR_MAP = new Map();
  const GRAMMAR_PATTERNS = [];
  for (const [key, title, def, ex] of GRAMMAR_GLOSSARY) {
    GRAMMAR_MAP.set(key, { key, title, def, ex });
    GRAMMAR_PATTERNS.push(key.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "s?");
  }
  const GRAMMAR_RE = new RegExp(`\\b(${GRAMMAR_PATTERNS.join("|")})\\b`, "gi");

  function start(data) {
    const storage = typeof localStorage !== "undefined" ? localStorage : null;
    let progress = E.readStore(data, storage) || E.emptyProgress(data);
    let storageOn = E.writeStore(data, progress, storage);
    let needAnswer = false;
    let drafts = {};
    let opened = null;
    let openedTerm = null;
    let chart = "present";
    let ruleView = "here";
    let wordView = "type";
    let wordFilter = "";
    let paradigmOpenFor = null;
    let paradigmExpanded = true;
    let paradigmCache = new Map();
    let refOpen = false;
    let refTab = null;
    let practiceDraft = [];
    let practicePairs = {};
    let matchPick = null;
    let showModel = false;

    function richText(str) {
      if (!str) return [];
      const out = [];
      let last = 0;
      GRAMMAR_RE.lastIndex = 0;
      let m;
      while ((m = GRAMMAR_RE.exec(str)) !== null) {
        if (m.index > last) out.push(str.slice(last, m.index));
        const raw = m[0];
        const low = raw.toLowerCase();
        const entry = GRAMMAR_MAP.get(low) || (low.endsWith("s") ? GRAMMAR_MAP.get(low.slice(0, -1)) : null);
        if (entry) {
          out.push(
            el(
              "button",
              {
                type: "button",
                class: "g-term" + (openedTerm === entry.key ? " on" : ""),
                title: `Tap to define "${entry.title}"`,
                onClick: (ev) => {
                  ev.stopPropagation();
                  openedTerm = openedTerm === entry.key ? null : entry.key;
                  render();
                },
              },
              raw,
            ),
          );
        } else {
          out.push(raw);
        }
        last = GRAMMAR_RE.lastIndex;
      }
      if (last < str.length) out.push(str.slice(last));
      return out;
    }

    function firstLessonForTerm(termKey) {
      const re = new RegExp(`\\b${termKey.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}s?\\b`, "i");
      const ids = Object.keys(data.lessons || {}).sort((a, b) => Number(a) - Number(b));
      for (const id of ids) {
        const les = data.lessons[id];
        const titles = [
          ...(les.rules || []).map((r) => r.title || ""),
          ...(les.chartExtra || []).map((c) => c.label || ""),
        ].join(" ");
        if (re.test(titles)) return id;
      }
      return null;
    }

    function termCard() {
      if (!openedTerm) return null;
      const entry = GRAMMAR_MAP.get(openedTerm);
      if (!entry) return null;
      const refId = firstLessonForTerm(entry.key);
      const canJump = refId && refId !== progress.lessonId && lessonUnlocked(refId);
      return el(
        "div",
        { class: "gram-card", role: "note" },
        el(
          "div",
          null,
          el(
            "div",
            { class: "gram-head" },
            el("span", { class: "gram-title" }, entry.title),
            el("span", { class: "gram-tag" }, "Grammar Term"),
          ),
          el("div", { class: "gram-def" }, entry.def),
          entry.ex ? el("div", { class: "gram-ex" }, entry.ex) : null,
          canJump
            ? el(
                "div",
                { class: "gram-jump" },
                button({
                  label: `Review in Lesson ${refId} →`,
                  variant: "quiet",
                  onClick: () => openLesson(refId),
                }),
              )
            : null,
        ),
        button({ label: "×", variant: "quiet", onClick: () => { openedTerm = null; render(); } }),
      );
    }

    const setProgress = (next) => {
      progress = typeof next === "function" ? next(progress) : next;
      storageOn = E.writeStore(data, progress, storage);
      render();
    };

    const FREE_MAX_LESSON = 50;
    const BETA_OPEN_ALL = true;
    const PASS_RATE = 0.7;

    function lessonPassed(id) {
      if (id === "eimi") return !!progress.eimi?.finalized;
      const p = progress.practice[id];
      const total = E.practiceFor(data, id).length;
      return total > 0 && !!p && p.bestScore / total >= PASS_RATE;
    }

    function lessonUnlocked(id) {
      const n = Number(id);
      if (!data.lessons[id] || !Number.isFinite(n) || n < 1 || n > FREE_MAX_LESSON) return false;
      if (BETA_OPEN_ALL || n === 1) return true;
      return lessonPassed(String(n - 1));
    }

    function chartOptions() {
      const inEimi = progress.view === "eimi";
      if (inEimi) {
        return data.standingCharts.filter((c) => c.value === "present" || c.value === "imperfect");
      }
      const built = builtLesson();
      const extras = built?.chartExtra || [];
      return extras.map((x) => ({ value: x.value, label: x.label }));
    }

    if (progress.view === "lesson" && !lessonUnlocked(progress.lessonId)) {
      progress = { ...progress, view: "map", tab: "Lesson", lessonId: "1" };
    }

    function readyIds() {
      return E.readyLessonIds(data);
    }

    function builtLesson() {
      return data.lessons[progress.lessonId];
    }

    function lessonState() {
      return progress.view === "eimi" ? progress.eimi : progress.lessons[progress.lessonId];
    }

    function lessonSteps() {
      const les = builtLesson();
      if (progress.view === "eimi") return data.eimiSteps;
      if (les && les.kind === "review" && les.steps) return les.steps;
      return 1;
    }

    function quizKeys() {
      if (progress.view === "eimi") return data.eimiQuiz;
      const les = builtLesson();
      if (les && les.quizKeys) return les.quizKeys;
      return [];
    }

    function practiceKey() {
      return progress.view === "eimi" ? "eimi" : progress.lessonId;
    }

    function items() {
      return E.practiceFor(data, practiceKey());
    }

    function pack() {
      return progress.practice[practiceKey()];
    }

    function setTab(value) {
      needAnswer = false;
      openedTerm = null;
      setProgress((current) => ({ ...current, tab: value }));
    }

    function setLessonState(updater) {
      setProgress((current) => {
        if (current.view === "eimi") return { ...current, eimi: updater(current.eimi) };
        return { ...current, lessons: { ...current.lessons, [current.lessonId]: updater(current.lessons[current.lessonId]) } };
      });
    }

    function setPractice(updater) {
      const key = progress.view === "eimi" ? "eimi" : progress.lessonId;
      setProgress((current) => ({
        ...current,
        practice: { ...current.practice, [key]: updater(current.practice[key]) },
      }));
    }

    function quizKey() {
      const step = lessonState().step;
      if (progress.view === "eimi") return step === 4 ? "s0" : null;
      return null;
    }

    function canAdvance() {
      const step = lessonState().step;
      const key = quizKey();
      return step === lessonSteps() || key === null || lessonState().answers[key] !== undefined;
    }

    function canAdvancePractice() {
      const p = pack();
      const list = items();
      const screens = list.length + 1;
      const practiceItem = p.step <= list.length ? list[p.order[p.step - 1]] : null;
      return p.step >= screens || (practiceItem !== null && p.answers[practiceItem.id] !== undefined);
    }

    function goToStep(next) {
      const step = lessonState().step;
      const total = lessonSteps();
      if (next > total) {
        if (!canAdvance()) {
          needAnswer = true;
          render();
          return;
        }
        needAnswer = false;
        opened = null;
        const opts = chartOptions();
        if (opts.length) {
          chart = opts[0].value;
          setProgress((current) => ({ ...current, tab: "Forms" }));
        } else {
          setProgress((current) => ({ ...current, tab: "Words" }));
        }
        return;
      }
      const target = E.clamp(next, total);
      if (target === step) return;
      if (target > step && !canAdvance()) {
        needAnswer = true;
        render();
        return;
      }
      needAnswer = false;
      opened = null;
      setLessonState((current) => {
        const done = [...current.done];
        if (target > step) done[step - 1] = true;
        return { ...current, step: target, done };
      });
    }

    function goToPracticeStep(next) {
      const p = pack();
      const list = items();
      const screens = list.length + 1;
      if (next < 1) {
        needAnswer = false;
        setProgress((current) => ({ ...current, tab: "Words" }));
        return;
      }
      if (next > screens) {
        const key = practiceKey();
        const nextId = String(Number(key) + 1);
        if (key !== "eimi" && (BETA_OPEN_ALL || lessonPassed(key)) && lessonUnlocked(nextId)) {
          openLesson(nextId);
        }
        return;
      }
      const target = E.clamp(next, screens);
      if (target === p.step) return;
      if (target > p.step && !canAdvancePractice()) {
        needAnswer = true;
        render();
        return;
      }
      needAnswer = false;
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      setPractice((current) => {
        const nextState = { ...current, step: target };
        if (target === screens) return E.finalizePractice(nextState, list);
        return nextState;
      });
    }

    function lockAnswer(key, pick, correct) {
      needAnswer = false;
      setLessonState((current) => {
        if (current.answers[key]) return current;
        const done = [...current.done];
        done[current.step - 1] = true;
        return { ...current, done, answers: { ...current.answers, [key]: { pick, correct } } };
      });
    }

    function lockPractice(id, pick, correct) {
      needAnswer = false;
      setPractice((current) => {
        if (current.answers[id]) return current;
        return { ...current, answers: { ...current.answers, [id]: { pick, correct } } };
      });
    }

    function reveal() {
      const keys = quizKeys();
      const steps = lessonSteps();
      setLessonState((current) => {
        const done = [...current.done];
        done[steps - 1] = true;
        return E.finalize({ ...current, done, revealed: true }, keys, steps);
      });
    }

    function redoLesson() {
      needAnswer = false;
      drafts = {};
      opened = null;
      const steps = lessonSteps();
      setLessonState((current) => ({
        ...E.emptyLesson(steps),
        bestScore: current.bestScore,
        lastScore: current.lastScore,
        firstCompletedAt: current.firstCompletedAt,
        lastCompletedAt: current.lastCompletedAt,
        attempts: current.attempts,
      }));
    }

    function redoPractice() {
      needAnswer = false;
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      const list = items();
      setPractice((current) => ({
        ...E.emptyPractice(list.length),
        order: E.shuffledOrder(list.length),
        bestScore: current.bestScore,
        lastScore: current.lastScore,
        firstCompletedAt: current.firstCompletedAt,
        lastCompletedAt: current.lastCompletedAt,
        attempts: current.attempts,
      }));
    }

    function openMap() {
      needAnswer = false;
      opened = null;
      setProgress((current) => ({ ...current, tab: "Lesson", view: "map" }));
    }

    function openLesson(id) {
      if (!lessonUnlocked(id)) return;
      needAnswer = false;
      opened = null;
      openedTerm = null;
      drafts = {};
      practiceDraft = [];
      practicePairs = {};
      matchPick = null;
      showModel = false;
      const extra = data.lessons[id].chartExtra || [];
      chart = extra[0]?.value ?? "present";
      setProgress((current) => ({ ...current, tab: "Lesson", view: "lesson", lessonId: id }));
    }

    function openEimi() {
      needAnswer = false;
      opened = null;
      setProgress((current) => ({ ...current, tab: "Lesson", view: "eimi" }));
    }

    function tapTokens(tokens, offset, verseNum) {
      const nodes = [];
      if (verseNum) nodes.push(el("span", { class: "vn" }, verseNum));
      tokens.forEach((token, index) => {
        const id = offset + index;
        nodes.push(
          el(
            "button",
            {
              type: "button",
              class: "w-tok" + (opened === id ? " on" : ""),
              onClick: () => {
                opened = opened === id ? null : id;
                render();
              },
            },
            E.tokenLabel(token),
          ),
        );
      });
      return el("p", { class: "passage-flow" }, ...nodes);
    }

    const GREEK_TR = {
      α: "a", β: "b", γ: "g", δ: "d", ε: "e", ζ: "z", η: "ē", θ: "th",
      ι: "i", κ: "k", λ: "l", μ: "m", ν: "n", ξ: "x", ο: "o", π: "p",
      ρ: "r", σ: "s", ς: "s", τ: "t", υ: "u", φ: "ph", χ: "ch", ψ: "ps", ω: "ō",
    };

    function translitGreek(word) {
      if (!word) return "";
      const out = [];
      for (const ch of String(word).normalize("NFD")) {
        if (/\p{Mn}/u.test(ch)) {
          if (ch === "\u0314" && out.length) {
            const last = out[out.length - 1];
            if (last === "r" || last === "R") out[out.length - 1] = last + "h";
            else out[out.length - 1] = last === last.toLowerCase() ? "h" + last : "H" + last.toLowerCase();
          }
          continue;
        }
        const lo = ch.toLowerCase();
        if (GREEK_TR[lo]) {
          const t = GREEK_TR[lo];
          out.push(ch !== lo ? t[0].toUpperCase() + t.slice(1) : t);
        }
      }
      return out.join("");
    }

    function glossCard(passages) {
      if (opened === null) return null;
      let cursor = 0;
      let token;
      let ref = "";
      for (const p of passages) {
        const group = Array.isArray(p) ? p : p.tokens || [];
        if (opened < cursor + group.length) {
          token = group[opened - cursor];
          ref = Array.isArray(p) ? "" : p.ref || "";
          break;
        }
        cursor += group.length;
      }
      if (!token) return null;
      const info = E.enrich(token, data.glossParse);
      const pron = window.GallicantusPronounce
        ? window.GallicantusPronounce.forWord(info.word, data.lang)
        : (data.lang === "latin" ? "" : translitGreek(info.word));
      const tr = pron ? `(${pron})` : "";
      const loose = (s) =>
        String(s || "")
          .normalize("NFD")
          .replace(/[\u0300-\u036f\u1fbd\u1fbf\u1ffe\u02bc’']/g, "")
          .toLowerCase()
          .replace(/ς/g, "σ")
          .replace(/[^α-ω]/g, "");
      const showFrom = info.lemma && loose(info.lemma) !== loose(info.word);
      const metaParts = [info.parse, showFrom ? `from ${info.lemma}` : ""].filter(Boolean);

      const pKey = `${data.lang || "greek"}|${ref}|${info.word}`;
      const pEntry = paradigmCache.get(pKey);
      const activeInspTab = paradigmOpenFor && paradigmOpenFor.key === pKey ? paradigmOpenFor.tab : null;

      if (ref && window.GallicantusParadigm && !paradigmCache.has(pKey)) {
        paradigmCache.set(pKey, "loading");
        window.GallicantusParadigm.load(data.lang === "latin" ? "latin" : "greek", ref, info.word).then((res) => {
          paradigmCache.set(pKey, res || "none");
          if (opened !== null) render();
        });
      }

      const hasFull = pEntry && pEntry !== "loading" && pEntry !== "none";
      const inspBox = hasFull ? el("div", { class: "wb-p-box" }) : null;
      if (hasFull && inspBox) {
        window.GallicantusParadigm.renderInto(inspBox, pEntry, activeInspTab, (nextTab) => {
          paradigmOpenFor = { key: pKey, tab: nextTab };
        });
      }

      const headTitle = hasFull && pEntry.lemma ? pEntry.lemma : info.word;
      const headSub = hasFull && pEntry.headword && pEntry.headword !== headTitle ? pEntry.headword : tr;

      const morphOnly = hasFull && !paradigmExpanded && pEntry.morphHtml
        ? (() => { const d = el("div", null); d.innerHTML = pEntry.morphHtml; return d; })()
        : null;

      return el(
        "div",
        { class: "gloss wb-reader-panel" },
        el(
          "div",
          { style: "min-width:0;flex:1" },
          el(
            "div",
            { class: "word-row" },
            el("span", { class: "word" }, headTitle),
            headSub ? el("span", { class: "tr" }, headSub) : null,
          ),
          el("div", { class: "meaning" }, info.meaning),
          !hasFull && metaParts.length ? el("div", { class: "meta" }, metaParts.join(" · ")) : null,
          morphOnly,
          hasFull
            ? el(
                "button",
                {
                  type: "button",
                  class: "wb-toggle-more",
                  onClick: () => {
                    paradigmExpanded = !paradigmExpanded;
                    render();
                  },
                },
                paradigmExpanded ? "Less ▴" : "More ▾",
              )
            : null,
          paradigmExpanded ? inspBox : null,
        ),
        el(
          "button",
          {
            type: "button",
            class: "wb-close-btn",
            "aria-label": "Close word panel",
            onClick: () => {
              opened = null;
              paradigmOpenFor = null;
              render();
            },
          },
          "×",
        ),
      );
    }

    function writeScreen(item) {
      const lesson = lessonState();
      const locked = lesson.answers[item.key];
      const builtWords = locked ? locked.pick.split(" ") : drafts[item.key] ?? [];
      const tileList = E.shuffleTiles(item.tiles, item.target, `${item.key}:tiles:${lesson.attempts}`);
      const remaining = tileList.filter((tile) => {
        const used = builtWords.filter((word) => word === tile).length;
        const total = item.tiles.filter((word) => word === tile).length;
        return used < total;
      });
      return section({
        heading: "Build the sentence",
        children: [
          el("div", { class: "prompt-card" }, item.english),
          el(
            "div",
            { class: "answer-tray" + (builtWords.length ? "" : " empty") },
            ...builtWords.map((word, index) =>
              button({
                label: word,
                variant: "primary",
                greek: true,
                onClick: () => {
                  if (locked) return;
                  drafts = { ...drafts, [item.key]: (drafts[item.key] ?? []).filter((_, i) => i !== index) };
                  render();
                },
              }),
            ),
          ),
          remaining.length && !locked
            ? wrap(
                ...remaining.map((tile, index) =>
                  button({
                    label: tile,
                    greek: true,
                    onClick: () => {
                      drafts = { ...drafts, [item.key]: [...(drafts[item.key] ?? []), tile] };
                      render();
                    },
                  }),
                ),
              )
            : null,
          !locked
            ? wrap(
                button({
                  label: "Check",
                  variant: "primary",
                  disabled: builtWords.length !== item.target.length,
                  onClick: () => {
                    if (builtWords.length !== item.target.length) return;
                    lockAnswer(item.key, builtWords.join(" "), E.sameWords(builtWords, item.target));
                  },
                }),
                button({
                  label: "Clear",
                  onClick: () => {
                    drafts = { ...drafts, [item.key]: [] };
                    render();
                  },
                }),
              )
            : null,
          locked?.correct ? status("success", `Yes. ${item.target.join(" ")}`) : null,
          locked && !locked.correct ? status("warning", `The sentence is ${item.target.join(" ")}.`) : null,
        ],
      });
    }

    function choiceScreen(item) {
      const lesson = lessonState();
      const picked = lesson.answers[item.key];
      return section({
        heading: "Choose the English",
        children: [
          text(item.greek),
          text(item.prompt),
          wrap(
            ...E.permute(item.options, `${item.key}:${lesson.attempts}`).map((opt) =>
              button({
                label: opt,
                variant: picked?.pick === opt ? "primary" : "quiet",
                onClick: () => lockAnswer(item.key, opt, opt === item.answer),
              }),
            ),
          ),
          picked?.correct ? status("success", item.yes) : null,
          picked && !picked.correct ? status("warning", item.no) : null,
        ],
      });
    }

    function recordBlock(state, keys, outOf, title) {
      const rows = [
        { label: "Lesson", value: state.finalized ? `Complete: ${title}` : "In progress" },
        { label: "This try", value: `${state.finalized ? state.lastScore : E.scoreOf(state, keys)} of ${outOf}` },
      ];
      if (state.bestScore > 0 || state.finalized) rows.push({ label: "Best score", value: `${state.bestScore} of ${outOf}` });
      if (state.attempts > 0) rows.push({ label: "Times completed", value: String(state.attempts) });
      if (state.firstCompletedAt) rows.push({ label: "First completed", value: E.formatStamp(state.firstCompletedAt) });
      if (state.lastCompletedAt) rows.push({ label: "Last completed", value: E.formatStamp(state.lastCompletedAt) });
      return [
        state.finalized ? status("success", `Lesson complete: ${title}.`) : null,
        properties(rows),
        text("You can redo this lesson at any time. Your first completed date and your best score stay in the record."),
        button({ label: "Redo lesson", variant: "primary", onClick: redoLesson }),
      ];
    }

    function johnBody() {
      const built = builtLesson();
      let offset = 0;
      const blocks = [];
      for (const passage of built.passages) {
        const vm = String(passage.ref || "").match(/:(\d+[a-z]?)$/);
        const vnum = vm ? vm[1] : "";
        blocks.push(tapTokens(passage.tokens, offset, vnum));
        offset += passage.tokens.length;
      }
      return section({
        children: [
          ...blocks,
          glossCard(built.passages),
          built.rules && built.rules.length
            ? el(
                "div",
                { class: "obs-box" },
                h2("Observations"),
                el("ol", { class: "obs-list" }, ...built.rules.map((r) => el("li", null, ...richText(r.rule)))),
                termCard(),
              )
            : null,
        ],
      });
    }

    function eimiBody() {
      const eimi = data.eimi;
      const lesson = lessonState();
      const step = lesson.step;
      if (step === 1) {
        return section({
          heading: eimi.passages[0].ref,
          children: [
            text(eimi.intro),
            tapTokens(eimi.passages[0].tokens, 0),
            glossCard([eimi.passages[0]]),
            text(eimi.holdText),
          ],
        });
      }
      if (step === 2) {
        return section({
          heading: eimi.pattern.heading,
          children: [text(eimi.pattern.text), table(["Greek", "English"], eimi.pattern.rows)],
        });
      }
      if (step === 3) {
        return section({
          heading: "Why these forms?",
          children: [text(eimi.whyIntro), ...renderRules(eimi.rules)],
        });
      }
      if (step === 4) {
        const picked = lesson.answers.s0;
        const ask = eimi.ask;
        return section({
          heading: "Other forms of to be",
          children: [
            ...ask.greekLines.map((line) => text(line)),
            text(ask.prompt),
            wrap(
              ...E.permute(ask.options, `s0:${lesson.attempts}`).map((opt) =>
                button({
                  label: opt,
                  variant: picked?.pick === opt ? "primary" : "quiet",
                  onClick: () => lockAnswer("s0", opt, opt === ask.answer),
                }),
              ),
            ),
            picked?.correct ? status("success", ask.yes) : null,
            picked && !picked.correct ? status("warning", ask.no) : null,
          ],
        });
      }
      return section({
        heading: "The verses again",
        children: [
          ...eimi.look.greek.map((line) => text(line)),
          !lesson.revealed ? button({ label: "Show the English", variant: "primary", onClick: reveal }) : null,
          lesson.revealed
            ? [
                ...eimi.look.english.map((line) => text(line)),
                ...recordBlock(lesson, data.eimiQuiz, data.eimiQuiz.length, "ἐστίν, present to be"),
                button({ label: "Back to the unit map", variant: "primary", onClick: openMap }),
              ]
            : null,
        ].flat(),
      });
    }

    function mapStatus(entry, index) {
      const roman = entry.lesson;
      const nums = "0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII XLIV XLV XLVI XLVII XLVIII XLIX L".split(" ");
      const n = String(nums.indexOf(roman));
      if (data.lessons[n]) return progress.lessons[n]?.finalized ? "Complete" : "Ready";
      if (roman === "I" || roman === "II" || roman === "III" || roman === "IV") {
        /* fallback */
      }
      return entry.status;
    }

    function mapBody() {
      const freeIds = readyIds().filter((id) => Number(id) <= FREE_MAX_LESSON);
      const readyDone = freeIds.filter((id) => lessonPassed(id)).length;
      const nums = "0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII XXIV XXV XXVI XXVII XXVIII XXIX XXX XXXI XXXII XXXIII XXXIV XXXV XXXVI XXXVII XXXVIII XXXIX XL XLI XLII XLIII XLIV XLV XLVI XLVII XLVIII XLIX L".split(" ");
      const items = data.unitMap.map((row) => {
        const n = String(nums.indexOf(row.lesson));
        const done = lessonPassed(n);
        const unlocked = lessonUnlocked(n);
        return el(
          "button",
          {
            type: "button",
            class: "toc-row" + (done ? " done" : "") + (!unlocked ? " locked" : ""),
            disabled: !unlocked,
            onClick: () => unlocked && openLesson(n),
          },
          el("span", { class: "toc-num" }, row.lesson + (done ? " ✓" : "")),
          el(
            "span",
            { class: "toc-main" },
            el("span", { class: "toc-verses" }, row.verses),
            el("span", { class: "toc-about" }, row.about),
          ),
          el("span", { class: "toc-go", "aria-hidden": "true" }, unlocked ? "›" : "🔒"),
        );
      });
      const isLatin = data.lang === "latin";
      return section({
        heading: "Contents",
        children: [
          segmented(
            [
              { value: "greek", label: COURSES.greek.label },
              { value: "latin", label: COURSES.latin.label },
              { value: "didache", label: COURSES.didache.label },
              { value: "lp-grc", label: COURSES["lp-grc"].label },
              { value: "lp-lat", label: COURSES["lp-lat"].label },
              { value: "oe-lp", label: COURSES["oe-lp"].label },
              { value: "heb", label: COURSES.heb.label },
              { value: "got", label: COURSES.got.label },
              { value: "syr", label: COURSES.syr.label },
              { value: "chu", label: COURSES.chu.label },
            ],
            activeCourse,
            (nextCourse) => loadCourse(nextCourse),
          ),
          activeCourse === "got"
            ? callout(
                "Dev · Gothic Scripture (Wulfila, 4th c. AD)",
                "5 inductive lessons on the Codex Argenteus Lord’s Prayer (Atta unsar) and the Nativity — the oldest surviving Germanic Bible.",
              )
            : activeCourse === "syr"
            ? callout(
                "Dev · Syriac Peshitta (Aramaic · RTL)",
                "5 inductive lessons on the Aramaic/Syriac Lord’s Prayer (Abun d-bashmayo) and John 1:1–5.",
              )
            : activeCourse === "chu"
            ? callout(
                "Dev · Old Church Slavonic (Cyrillic)",
                "5 inductive lessons on the 9th-century Cyrillic Lord’s Prayer (Отьче нашь) and John 1:1–5.",
              )
            : activeCourse === "heb"
            ? callout(
                "Dev · Biblical Hebrew (Harper, 1881)",
                "10 inductive lessons covering Genesis 1 (Bereshit), the Shema (Deut 6), and Psalms 1, 23, and 121 — tap any Hebrew word for meaning and plain-English pronunciation.",
              )
            : activeCourse === "oe-lp"
            ? callout(
                "Dev · Old English Scripture (12 Lessons)",
                "12 inductive lessons covering Fæder ūre, West Saxon John 1 & 3:16, Ælfric’s Genesis 1, Psalm 23, and the Beatitudes.",
              )
            : activeCourse === "lp-grc"
            ? callout(
                "Learn by Heart · The Lord’s Prayer in Greek (Lessons I–V)",
                "5 short lessons walking petition-by-petition through Matthew 6:9–13 in original Koine Greek — tap any word or dotted grammar term as you learn to read and pray it.",
              )
            : activeCourse === "lp-lat"
              ? callout(
                  "Learn by Heart · Pater Noster in Latin (Lessons I–V)",
                  "5 short lessons on the Ecclesiastical Latin Lord’s Prayer grounded in H. P. V. Nunn (1922) — learn vocatives, subjunctive wishes, imperatives, and cases in 52 words.",
                )
              : activeCourse === "didache"
                ? callout(
                    "Complete · Reading the Didache (Lessons I–XVI)",
                    "Lessons I–XVI cover the entire Didache (Chapters 1–16) — the earliest Christian church manual: the Two Ways, Baptism, Fasting, the Lord’s Prayer, Eucharist, Church Order, and the Apocalyptic Finale.",
                  )
                : isLatin
                  ? callout(
                      "Beta · Reading John in Latin (Lessons I–XX)",
                      "Lessons I–XX walk through the entire first chapter of the Gospel of John (John 1:1–51) in the Clementine Vulgate, grounded in Allen & Greenough (1903) and H. P. V. Nunn (1922).",
                    )
                  : callout(
                      "Free · All 50 Lessons Open (Harper & Weidner, 1889)",
                      "Every lesson of the Gospel of John Greek Workbook is completely free with zero paywalls or ads — tap any Greek word or dotted grammar term as you study.",
                    ),
          readyDone > 0 ? status("success", `${readyDone} of ${freeIds.length} lessons complete.`) : null,
          el("div", { class: "toc-list" }, ...items),
        ],
      });
    }

    const LATIN_REF_CHARTS = [
      {
        value: "deponent",
        label: "Deponent Verbs",
        tables: [
          {
            title: "Deponent Indicative — All 4 Conjugations (Passive Form, Active Meaning)",
            columns: ["Form", "1st: operor (work)", "2nd: confiteor (confess)", "3rd: sequor (follow)", "4th: orior / 3rd-io: morior"],
            rows: [
              ["Pres. 1 sg.", "operor", "confiteor", "sequor", "orior / morior"],
              ["Pres. 2 sg.", "operāris (-re)", "confitēris (-re)", "sequeris (-re)", "orīris / moreris"],
              ["Pres. 3 sg.", "operātur", "confitētur", "sequitur", "oritur / moritur"],
              ["Pres. 1 pl.", "operāmur", "confitēmur", "sequimur", "orīmur / morimur"],
              ["Pres. 2 pl.", "operāminī", "confitēminī", "sequiminī", "orīminī / moriminī"],
              ["Pres. 3 pl.", "operantur", "confitentur", "sequuntur", "oriuntur / moriuntur"],
              ["Impf. 3 sg.", "operābātur", "confitēbātur", "sequēbātur", "oriēbātur / moriēbātur"],
              ["Fut. 1 sg.", "operābor", "confitēbor", "sequar", "oriar / moriar"],
              ["Fut. 3 sg.", "operābitur", "confitēbitur", "sequētur", "oriētur / moriētur"],
              ["Perf. 3 sg.", "operātus est", "confessus est", "secūtus est", "ortus est / mortuus est"],
              ["Plup. 3 sg.", "operātus erat", "confessus erat", "secūtus erat", "ortus erat / mortuus erat"],
              ["Fut. Perf. 3 sg.", "operātus erit/fuerit", "confessus erit/fuerit", "secūtus erit/fuerit", "ortus / mortuus fuerit"],
            ],
          },
          {
            title: "Deponent Subjunctive, Imperative, Infinitive & Participles",
            columns: ["Form", "1st: operor", "2nd: confiteor", "3rd: sequor", "4th / 3rd-io"],
            rows: [
              ["Pres. Subj. 3 sg.", "operētur", "confiteātur", "sequātur", "oriātur / moriātur"],
              ["Impf. Subj. 3 sg.", "operārētur", "confitērētur", "sequerētur", "orīrētur / morerētur"],
              ["Impv. 2 sg.", "operāre", "confitēre", "sequere", "orīre / morere"],
              ["Impv. 2 pl.", "operāminī", "confitēminī", "sequiminī", "orīminī / moriminī"],
              ["Pres. Inf.", "operārī", "confitērī", "sequī", "orīrī / morī"],
              ["Pres. Ptcp. (act.)", "operāns, -ntis", "confitēns, -ntis", "sequēns, -ntis", "oriēns / moriēns"],
              ["Perf. Ptcp. (act.)", "operātus, -a, -um", "confessus, -a, -um", "secūtus, -a, -um", "ortus / mortuus"],
              ["Fut. Ptcp. (act.)", "operātūrus", "confessūrus", "secūtūrus", "oritūrus / moritūrus"],
            ],
          },
        ],
      },
      {
        value: "active",
        label: "Active Verbs",
        tables: [
          {
            title: "Active Indicative & Subjunctive — All 4 Conjugations",
            columns: ["Form", "1st: laudō", "2nd: habeō", "3rd: dīcō", "4th: audiō"],
            rows: [
              ["Pres. 1 sg.", "laudō", "habeō", "dīcō", "audiō"],
              ["Pres. 2 sg.", "laudās", "habēs", "dīcis", "audīs"],
              ["Pres. 3 sg.", "laudat", "habet", "dīcit", "audit"],
              ["Pres. 1 pl.", "laudāmus", "habēmus", "dīcimus", "audīmus"],
              ["Pres. 2 pl.", "laudātis", "habētis", "dīcitis", "audītis"],
              ["Pres. 3 pl.", "laudant", "habent", "dīcunt", "audiunt"],
              ["Impf. 3 sg.", "laudābat", "habēbat", "dīcēbat", "audiēbat"],
              ["Fut. 1 sg. / 3 sg.", "laudābō / -bit", "habēbō / -bit", "dīcam / dīcet", "audiam / audiet"],
              ["Perf. 1 sg. / 3 sg.", "laudāvī / -it", "habuī / -it", "dīxī / dīxit", "audīvī / audīvit"],
              ["Plup. 3 sg.", "laudāverat", "habuerat", "dīxerat", "audīverat"],
              ["Fut. Perf. 3 sg.", "laudāverit", "habuerit", "dīxerit", "audīverit"],
              ["Pres. Subj. 3 sg.", "laudet", "habeat", "dīcat", "audiat"],
              ["Impf. Subj. 3 sg.", "laudāret", "habēret", "dīceret", "audīret"],
              ["Plup. Subj. 3 sg.", "laudāvisset", "habuisset", "dīxisset", "audīvisset"],
              ["Impv. 2 sg. / pl.", "laudā / laudāte", "habē / habēte", "dīc(e) / dīcite", "audī / audīte"],
              ["Pres. Inf.", "laudāre", "habēre", "dīcere", "audīre"],
            ],
          },
        ],
      },
      {
        value: "passive",
        label: "Passive Verbs",
        tables: [
          {
            title: "Passive Indicative & Subjunctive — All 4 Conjugations",
            columns: ["Form", "1st: laudor", "2nd: habeor", "3rd: dīcor", "4th: audior"],
            rows: [
              ["Pres. 1 sg.", "laudor", "habeor", "dīcor", "audior"],
              ["Pres. 2 sg.", "laudāris", "habēris", "dīceris", "audīris"],
              ["Pres. 3 sg.", "laudātur", "habētur", "dīcitur", "audītur"],
              ["Pres. 1 pl.", "laudāmur", "habēmur", "dīcimur", "audīmur"],
              ["Pres. 2 pl.", "laudāminī", "habēminī", "dīciminī", "audīminī"],
              ["Pres. 3 pl.", "laudantur", "habentur", "dīcuntur", "audiuntur"],
              ["Impf. 3 sg.", "laudābātur", "habēbātur", "dīcēbātur", "audiēbātur"],
              ["Fut. 2 sg. / 3 sg.", "laudāberis / -bitur", "habēberis / -bitur", "dīcēris / -ētur", "audiēris / -ētur"],
              ["Perf. 3 sg.", "laudātus est", "habitus est", "dictus est", "audītus est"],
              ["Plup. 3 sg.", "laudātus erat", "habitus erat", "dictus erat", "audītus erat"],
              ["Fut. Perf. 3 sg.", "laudātus erit", "habitus erit", "dictus erit", "audītus erit"],
              ["Pres. Subj. 3 sg.", "laudētur", "habeātur", "dīcātur", "audiātur"],
              ["Impf. Subj. 3 sg.", "laudārētur", "habērētur", "dīcerētur", "audīrētur"],
              ["Pres. Pass. Inf.", "laudārī", "habērī", "dīcī", "audīrī"],
            ],
          },
        ],
      },
      {
        value: "irregular",
        label: "Irregular Verbs",
        tables: [
          {
            title: "Core Irregular Verbs in the Vulgate",
            columns: ["Form", "sum (be)", "possum (be able)", "volō (wish)", "eō (go)", "ferō (bear)", "fīō (become)"],
            rows: [
              ["Pres. 1 sg.", "sum", "possum", "volō", "eō", "ferō", "fīō"],
              ["Pres. 2 sg.", "es", "potes", "vīs", "īs", "fers", "fīs"],
              ["Pres. 3 sg.", "est", "potest", "vult", "it", "fert", "fit"],
              ["Pres. 1 pl.", "sumus", "possumus", "volumus", "īmus", "ferimus", "fīmus"],
              ["Pres. 2 pl.", "estis", "potestis", "vultis", "ītis", "fertis", "fītis"],
              ["Pres. 3 pl.", "sunt", "possunt", "volunt", "eunt", "ferunt", "fīunt"],
              ["Impf. 3 sg.", "erat", "poterat", "volēbat", "ībat", "ferēbat", "fīēbat"],
              ["Fut. 3 sg.", "erit", "poterit", "volet", "ībit", "feret", "fīet"],
              ["Perf. 3 sg.", "fuit", "potuit", "voluit", "iit / īvit", "tulit", "factus est"],
              ["Pres. Subj. 3 sg.", "sit", "possit", "velit", "eat", "ferat", "fīat"],
              ["Impf. Subj. 3 sg.", "esset", "posset", "vellet", "īret", "ferret", "fieret"],
              ["Infinitive", "esse", "posse", "velle", "īre", "ferre", "fierī"],
            ],
          },
        ],
      },
      {
        value: "declensions",
        label: "5 Declensions",
        tables: [
          {
            title: "All Five Latin Noun Declensions (Endings)",
            columns: ["Case", "1st (f.)", "2nd (m. / n.)", "3rd (m./f. / n.)", "4th (m./f. / n.)", "5th (f./m.)"],
            rows: [
              ["Nom. sg.", "-a", "-us / -um", "— / —", "-us / -ū", "-ēs"],
              ["Gen. sg.", "-ae", "-ī", "-is", "-ūs", "-eī / -ēī"],
              ["Dat. sg.", "-ae", "-ō", "-ī", "-uī / -ū", "-eī / -ēī"],
              ["Acc. sg.", "-am", "-um", "-em / —", "-um / -ū", "-em"],
              ["Abl. sg.", "-ā", "-ō", "-e (-ī)", "-ū", "-ē"],
              ["Nom. pl.", "-ae", "-ī / -a", "-ēs / -a (-ia)", "-ūs / -ua", "-ēs"],
              ["Gen. pl.", "-ārum", "-ōrum", "-um (-ium)", "-uum", "-ērum"],
              ["Dat./Abl. pl.", "-īs", "-īs", "-ibus", "-ibus", "-ēbus"],
              ["Acc. pl.", "-ās", "-ōs / -a", "-ēs / -a (-ia)", "-ūs / -ua", "-ēs"],
            ],
          },
        ],
      },
    ];

    const GREEK_REF_CHARTS = [
      {
        value: "mp",
        label: "Middle / Passive & Deponent",
        tables: [
          {
            title: "Middle / Passive & Deponent Forms (λύομαι / γίνομαι)",
            columns: ["Tense / Mood", "1 sg.", "2 sg.", "3 sg.", "1 pl.", "2 pl.", "3 pl."],
            rows: [
              ["Pres. Ind.", "λύομαι", "λύῃ", "λύεται", "λυόμεθα", "λύεσθε", "λύονται"],
              ["Impf. Ind.", "ἐλυόμην", "ἐλύου", "ἐλύετο", "ἐλυόμεθα", "ἐλύεσθε", "ἐλύοντο"],
              ["Fut. Mid.", "λύσομαι", "λύσῃ", "λύσεται", "λυσόμεθα", "λύσεσθε", "λύσονται"],
              ["Aor. Mid.", "ἐλυσάμην", "ἐλύσω", "ἐλύσατο", "ἐλυσάμεθα", "ἐλύσασθε", "ἐλύσαντο"],
              ["Aor. Pass.", "ἐλύθην", "ἐλύθης", "ἐλύθη", "ἐλύθημεν", "ἐλύθητε", "ἐλύθησαν"],
              ["Perf. M/P", "λέλυμαι", "λέλυσαι", "λέλυται", "λελύμεθα", "λέλυσθε", "λέλυνται"],
              ["Pres. Subj.", "λύωμαι", "λύῃ", "λύηται", "λυώμεθα", "λύησθε", "λύωνται"],
              ["Pres. Impv.", "—", "λύου", "λυέσθω", "—", "λύεσθε", "λυέσθωσαν"],
            ],
          },
        ],
      },
      {
        value: "active",
        label: "Active Verbs",
        tables: [
          {
            title: "Active Indicative & Subjunctive (λύω)",
            columns: ["Tense / Mood", "1 sg.", "2 sg.", "3 sg.", "1 pl.", "2 pl.", "3 pl."],
            rows: [
              ["Pres. Ind.", "λύω", "λύεις", "λύει", "λύομεν", "λύετε", "λύουσι(ν)"],
              ["Impf. Ind.", "ἔλυον", "ἔλυες", "ἔλυε(ν)", "ἐλύομεν", "ἐλύετε", "ἔλυον"],
              ["Fut. Ind.", "λύσω", "λύσεις", "λύσει", "λύσομεν", "λύσετε", "λύσουσι(ν)"],
              ["1st Aor. Ind.", "ἔλυσα", "ἔλυσας", "ἔλυσε(ν)", "ἐλύσαμεν", "ἐλύσατε", "ἔλυσαν"],
              ["Perf. Ind.", "λέλυκα", "λέλυκας", "λέλυκε(ν)", "λελύκαμεν", "λελύκατε", "λελύκασι(ν)"],
              ["Pres. Subj.", "λύω", "λύῃς", "λύῃ", "λύωμεν", "λύητε", "λύωσι(ν)"],
              ["Aor. Subj.", "λύσω", "λύσῃς", "λύσῃ", "λύσωμεν", "λύσητε", "λύσωσι(ν)"],
              ["Pres. Impv.", "—", "λῦε", "λυέτω", "—", "λύετε", "λυέτωσαν"],
            ],
          },
        ],
      },
      {
        value: "eimi",
        label: "εἰμί (to be)",
        tables: [
          {
            title: "Irregular Verb εἰμί",
            columns: ["Form", "1 sg.", "2 sg.", "3 sg.", "1 pl.", "2 pl.", "3 pl."],
            rows: [
              ["Present", "εἰμί", "εἶ", "ἐστί(ν)", "ἐσμέν", "ἐστέ", "εἰσί(ν)"],
              ["Imperfect", "ἤμην / ἦν", "ἦς", "ἦν", "ἦμεν / ἤμεθα", "ἦτε", "ἦσαν"],
              ["Future", "ἔσομαι", "ἔσῃ", "ἔσται", "ἐσόμεθα", "ἔσεσθε", "ἔσονται"],
              ["Subjunctive", "ὦ", "ᾖς", "ᾖ", "ὦμεν", "ἦτε", "ὦσι(ν)"],
            ],
          },
        ],
      },
      {
        value: "declensions",
        label: "Article & Declensions",
        tables: [
          {
            title: "Definite Article & Core Noun Endings",
            columns: ["Case", "Masc. (2nd)", "Fem. (1st)", "Neut. (2nd)", "3rd (m./f. / n.)"],
            rows: [
              ["Nom. sg.", "ὁ (-ος)", "ἡ (-η / -α)", "τό (-ον)", "— / —"],
              ["Gen. sg.", "τοῦ (-ου)", "τῆς (-ης / -ας)", "τοῦ (-ου)", "-ος"],
              ["Dat. sg.", "τῷ (-ῳ)", "τῇ (-ῃ / -ᾳ)", "τῷ (-ῳ)", "-ι"],
              ["Acc. sg.", "τόν (-ον)", "τήν (-ην / -αν)", "τό (-ον)", "-α (-ν) / —"],
              ["Nom. pl.", "οἱ (-οι)", "αἱ (-αι)", "τά (-α)", "-ες / -α"],
              ["Gen. pl.", "τῶν (-ων)", "τῶν (-ων)", "τῶν (-ων)", "-ων"],
              ["Dat. pl.", "τοῖς (-οις)", "ταῖς (-αις)", "τοῖς (-οις)", "-σι(ν)"],
              ["Acc. pl.", "τούς (-ους)", "τάς (-ας)", "τά (-α)", "-ας / -α"],
            ],
          },
        ],
      },
    ];

    function referenceParadigmsBlock() {
      const refs = data.lang === "latin" ? LATIN_REF_CHARTS : GREEK_REF_CHARTS;
      const activeRef = refs.some((r) => r.value === refTab) ? refTab : refs[0].value;
      const chosen = refs.find((r) => r.value === activeRef) || refs[0];
      const details = el(
        "details",
        { class: "section collapsible", open: refOpen ? true : undefined },
        el("summary", null, "Reference Conjugations & Declensions"),
        segmented(
          refs.map((r) => ({ value: r.value, label: r.label })),
          activeRef,
          (v) => {
            refTab = v;
            refOpen = true;
            render();
          },
        ),
        ...chosen.tables.flatMap((t) => [h2(t.title), table(t.columns, t.rows)]),
      );
      details.addEventListener("toggle", () => {
        refOpen = details.open;
      });
      return details;
    }

    function chartsBody() {
      const inEimi = progress.view === "eimi";
      const built = builtLesson();
      const extras = inEimi ? [] : built?.chartExtra || [];
      const opts = chartOptions();
      const blocks = [];
      if (opts.length) {
        const chartValue = opts.some((o) => o.value === chart) ? chart : opts[0].value;
        const extra = extras.find((item) => item.value === chartValue);
        const standing = !extra ? data.standingChartTables[chartValue] : null;
        const heading = opts.length === 1 ? opts[0].label : "Forms";
        blocks.push(
          section({
            heading,
            children: [
              opts.length > 1
                ? segmented(opts, chartValue, (v) => {
                    chart = v;
                    render();
                  })
                : null,
              extra ? table(extra.columns, extra.rows) : null,
              extra?.note ? el("p", null, ...richText(extra.note)) : null,
              standing ? table(standing.columns, standing.rows) : null,
              standing?.note ? el("p", null, ...richText(standing.note)) : null,
              termCard(),
            ],
          }),
        );
      }
      blocks.push(referenceParadigmsBlock());
      return blocks;
    }

    function wordSortKey(str) {
      return String(str || "")
        .replace(/^(?:ὁ|ἡ|τό|τὸ|οἱ|αἱ|τά|τὰ)\s+/i, "")
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/^[^a-zA-Z\u0370-\u03FF]+/, "")
        .toLowerCase();
    }

    const WORD_CATS = [
      "Verbs",
      "Nouns",
      "Adjectives & Participles",
      "Pronouns",
      "Prepositions, Conjunctions & Adverbs",
    ];

    function classifyWord(word, gloss) {
      const w = String(word || "").trim();
      const g = String(gloss || "").trim().toLowerCase();
      const wn = wordSortKey(w);
      const first = wn.split(/[\s,/]+/)[0];

      if (
        /\(\+\s*(?:abl|acc|gen|dat|subj)/i.test(w) ||
        /\((?:adv|conj|prep|interj|part)\.\)/i.test(w) ||
        /^(?:et|in|non|sed|quia|ut|ergo|autem|quod|sicut|neque|nec|enim|cum|de|ex|e|per|sine|apud|post|ante|ad|super|trans|sub|propter|umquam|quando|iterum|vere|unde|nunc|jam|iam|ibi|hinc|ecce|amen|quasi|quotquot|modo|donec|utique|invicem|foras|etiam|numquid|nonne|primum|antequam|quemadmodum|εν|και|προς|δια|χωρις|ου|ουκ|ουχ|μη|ινα|οτι|δε|αλλα|γαρ|ουν|ει|εαν|ως|περι|εκ|εξ|εις|απο|μετα|υπο|επι|παρα|κατα|πριν|νυν|αρτι|παλιν|ουδε|ουτε|ιδου|αμην|οπου|ποτε|ουτως|ετι|ηδη|καθως|ωσπερ|μεν|τε|αρα|μηδε|μητε|οπισω|εμπροσθεν|υποκατω|περαν)$/.test(first)
      ) {
        return "Prepositions, Conjunctions & Adverbs";
      }

      if (
        /^(?:ego|tu|nos|vos|is|ea|id|hic|haec|hoc|ille|illa|illud|ipse|ipsa|ipsum|qui|quae|quis|quid|suus|meus|tuus|noster|vester|nemo|nihil|aliquid|quisquam|alter|se|vestrum|cujus|cui|εγω|συ|αυτος|ουτος|εκεινος|ος|τις|ουδεις|εαυτου|ημεις|υμεις|εμος|σος|οστις)$/.test(first)
      ) {
        return "Pronouns";
      }

      if (
        /,\s*-a,\s*-um\b/i.test(w) ||
        /,\s*-is,\s*-e\b/i.test(w) ||
        /,\s*-e\b/.test(w) ||
        /,\s*-[ηα],\s*-ον\b/i.test(w) ||
        /,\s*-ες\b/i.test(w) ||
        /^(?:omnis|prior|verax|dignus|plenus|medius|sanus|beatus|solus|caecus|cæcus|bonus|magnus|major|verus|proprius|unigenitus|venturus|decimus|crastinus|duo|unus|tres|πας|μονος|μεγας|καλος|αγαθος|αληθης|αληθινος|ιδιος|πρωτος|εσχατος|πολυς|εις|δυο|τρεις|αξιος|πληρης|μεσος|αγιος|αιωνιος)$/.test(first)
      ) {
        return "Adjectives & Participles";
      }

      if (
        /\((?:m\.|f\.|n\.|pl\.|m\.\/f\.|indecl\. n\.)/i.test(w) ||
        /^(?:ὁ|ἡ|τό|τὸ|οἱ|αἱ|τά|τὰ)\s+/.test(w) ||
        /,\s*-(?:i|ae|is|us|ei|onis|atis|inis|otis)\b/i.test(wn)
      ) {
        return "Nouns";
      }

      if (
        /,\s*-(?:are|ere|ire|ari|eri|iri)\b/i.test(wn) ||
        /^(?:sum|volo|nolo|possum|eo|fero|fio|aio|odi|oportet|fuit|venite|veni|prosum|transeo|abeo|exeo|prodeo|affero|ειμι|ην|εστιν|εγενετο)$/.test(first) ||
        /(?:ω|μαι|μι)$/.test(first) ||
        /^to\s+/.test(g) ||
        /^i\s+[a-z]/.test(g) ||
        /^it is\s+/.test(g)
      ) {
        return "Verbs";
      }

      if (/^(?:the|a|an)\s+/.test(g)) return "Nouns";
      return "Prepositions, Conjunctions & Adverbs";
    }

    function wordsBody() {
      const inEimi = progress.view === "eimi";
      const built = builtLesson();
      const heading = inEimi ? "Words in this lesson" : `Words in ${built.verses}`;
      const rows = inEimi ? data.eimi.words : built.words;
      const langCol = data.langLabel || "Greek";

      if (rows.length < 15) {
        return section({
          heading,
          children: [
            table([langCol, "Meaning"], rows),
            !inEimi && built.phrases
              ? [h2("Phrases"), table([langCol, "English"], built.phrases)]
              : null,
          ].flat(),
        });
      }

      const listBox = el("div", { class: "words-list" });

      function fillWordsList() {
        const q = wordSortKey(wordFilter.trim());
        const filtered = q
          ? rows.filter(([w, m]) => wordSortKey(w).includes(q) || wordSortKey(m).includes(q))
          : rows;

        if (!filtered.length) {
          listBox.replaceChildren(el("p", { class: "words-empty" }, `No words matching “${wordFilter.trim()}”.`));
          return;
        }

        if (wordView === "order") {
          listBox.replaceChildren(table([langCol, "Meaning"], filtered));
          return;
        }

        if (wordView === "az") {
          const sorted = [...filtered].sort((a, b) => wordSortKey(a[0]).localeCompare(wordSortKey(b[0])));
          listBox.replaceChildren(table([langCol, "Meaning"], sorted));
          return;
        }

        const buckets = new Map(WORD_CATS.map((c) => [c, []]));
        for (const row of filtered) {
          const cat = classifyWord(row[0], row[1]);
          buckets.get(cat).push(row);
        }
        const nodes = [];
        for (const cat of WORD_CATS) {
          const items = buckets.get(cat);
          if (!items.length) continue;
          items.sort((a, b) => wordSortKey(a[0]).localeCompare(wordSortKey(b[0])));
          nodes.push(
            el("h3", { class: "words-cat-head" }, cat, el("span", { class: "words-cat-count" }, ` (${items.length})`)),
            table([langCol, "Meaning"], items),
          );
        }
        listBox.replaceChildren(...nodes);
      }

      const filterInput = el("input", {
        type: "search",
        class: "words-filter",
        placeholder: `Filter ${rows.length} words…`,
        value: wordFilter,
        "aria-label": "Filter vocabulary words",
      });
      filterInput.addEventListener("input", () => {
        wordFilter = filterInput.value;
        fillWordsList();
      });

      const bar = el(
        "div",
        { class: "words-bar" },
        segmented(
          [
            { value: "type", label: "By Type" },
            { value: "az", label: "A–Z" },
            { value: "order", label: "In Order" },
          ],
          wordView,
          (v) => {
            wordView = v;
            render();
          },
        ),
        filterInput,
      );

      fillWordsList();

      return section({
        heading: `${heading} (${rows.length})`,
        children: [
          bar,
          listBox,
          !inEimi && built.phrases
            ? [h2("Phrases"), table([langCol, "English"], built.phrases)]
            : null,
        ].flat(),
      });
    }

    function practiceTiles(item, picked) {
      const target = item.target ?? [];
      const tileList = E.shuffleTiles(item.tiles ?? [], target, `${item.id}:tiles:${pack().attempts}`);
      const builtWords = picked ? picked.pick.split(" ") : practiceDraft;
      const remaining = tileList.filter((tile) => {
        const used = builtWords.filter((word) => word === tile).length;
        const total = tileList.filter((word) => word === tile).length;
        return used < total;
      });
      const greekish = !target[0] || /[ἀ-ὠἈ-Ὡά-ώΆ-Ώῖῦῆᾶῆΐΰᾳῃῳ]/.test(target.join(" ")) || /[Ͱ-Ͽἀ-῿]/.test(target.join(""));
      const tray = el("div", { class: "answer-tray" + (builtWords.length ? "" : " empty") });
      builtWords.forEach((word, index) => {
        let suppressClick = false;
        const btn = button({
          label: word,
          variant: "primary",
          greek: greekish,
          onClick: () => {
            if (picked || suppressClick) return;
            practiceDraft = practiceDraft.filter((_, i) => i !== index);
            render();
          },
        });
        btn.classList.add("tray-tile");
        if (!picked && builtWords.length > 1) {
          btn.style.touchAction = "none";
          btn.addEventListener("pointerdown", (e) => {
            if (e.pointerType === "mouse" && e.button !== 0) return;
            const startX = e.clientX;
            const startY = e.clientY;
            const rect = btn.getBoundingClientRect();
            const offsetX = startX - rect.left;
            const offsetY = startY - rect.top;
            let dragging = false;
            let ghost = null;
            let dropSlot = null;

            const clearMarkers = () => {
              tray.querySelectorAll(".tray-tile").forEach((t) => {
                t.classList.remove("drop-before", "drop-after");
              });
            };

            const onMove = (ev) => {
              if (!dragging) {
                if (Math.hypot(ev.clientX - startX, ev.clientY - startY) < 6) return;
                dragging = true;
                suppressClick = true;
                btn.classList.add("dragging");
                ghost = btn.cloneNode(true);
                ghost.classList.remove("dragging");
                ghost.classList.add("tray-ghost");
                ghost.style.width = `${rect.width}px`;
                ghost.style.height = `${rect.height}px`;
                ghost.style.left = `${ev.clientX - offsetX}px`;
                ghost.style.top = `${ev.clientY - offsetY}px`;
                document.body.appendChild(ghost);
              }
              ghost.style.left = `${ev.clientX - offsetX}px`;
              ghost.style.top = `${ev.clientY - offsetY}px`;

              clearMarkers();
              const tiles = Array.from(tray.querySelectorAll(".tray-tile"));
              let bestIdx = -1;
              let bestDist = Infinity;
              tiles.forEach((t, ti) => {
                const r = t.getBoundingClientRect();
                const cx = r.left + r.width / 2;
                const cy = r.top + r.height / 2;
                const dy = Math.abs(ev.clientY - cy);
                const dx = Math.abs(ev.clientX - cx);
                const dist = dy * 3 + dx;
                if (dist < bestDist) {
                  bestDist = dist;
                  bestIdx = ti;
                }
              });
              if (bestIdx >= 0) {
                const r = tiles[bestIdx].getBoundingClientRect();
                const before = ev.clientX < r.left + r.width / 2;
                dropSlot = before ? bestIdx : bestIdx + 1;
                tiles[bestIdx].classList.add(before ? "drop-before" : "drop-after");
              }
            };

            const cleanup = (ev) => {
              btn.removeEventListener("pointermove", onMove);
              btn.removeEventListener("pointerup", cleanup);
              btn.removeEventListener("pointercancel", cleanup);
              if (btn.hasPointerCapture(e.pointerId)) btn.releasePointerCapture(e.pointerId);
              clearMarkers();
              btn.classList.remove("dragging");
              if (ghost) {
                ghost.remove();
                ghost = null;
              }
              if (dragging) {
                if (ev.type === "pointerup" && dropSlot !== null) {
                  const insertAt = dropSlot > index ? dropSlot - 1 : dropSlot;
                  if (insertAt !== index) {
                    const next = [...practiceDraft];
                    const [moved] = next.splice(index, 1);
                    next.splice(insertAt, 0, moved);
                    practiceDraft = next;
                    render();
                    return;
                  }
                }
                setTimeout(() => { suppressClick = false; }, 0);
              }
            };

            btn.setPointerCapture(e.pointerId);
            btn.addEventListener("pointermove", onMove);
            btn.addEventListener("pointerup", cleanup);
            btn.addEventListener("pointercancel", cleanup);
          });
        }
        tray.appendChild(btn);
      });
      return [
        item.english ? el("div", { class: "prompt-card" }, item.english) : null,
        tray,
        remaining.length && !picked
          ? wrap(
              ...remaining.map((tile) =>
                button({
                  label: tile,
                  greek: greekish,
                  onClick: () => {
                    practiceDraft = [...practiceDraft, tile];
                    render();
                  },
                }),
              ),
            )
          : null,
        !picked
          ? wrap(
              button({
                label: "Check",
                variant: "primary",
                disabled: builtWords.length !== target.length,
                onClick: () => {
                  if (builtWords.length !== target.length) return;
                  lockPractice(item.id, builtWords.join(" "), E.matchesTarget(builtWords, item));
                },
              }),
              button({
                label: "Clear",
                onClick: () => {
                  practiceDraft = [];
                  render();
                },
              }),
            )
          : null,
      ];
    }

    function practiceMatch(item, picked) {
      const pairs = item.pairs ?? [];
      const asId = (key, side) => {
        if (pairs.some((pair) => pair.id === key)) return key;
        return pairs.find((pair) => (side === "left" ? pair.greek === key : pair.english === key))?.id;
      };
      const labelOf = (id, side) => {
        const pair = pairs.find((p) => p.id === id);
        if (!pair) return id;
        return side === "left" ? pair.greek : pair.english;
      };
      let draft = practicePairs;
      if (picked) {
        try {
          const parsed = JSON.parse(picked.pick);
          const next = {};
          if (parsed && typeof parsed === "object") {
            for (const [key, value] of Object.entries(parsed)) {
              if (typeof value !== "string") continue;
              const left = asId(key, "left");
              const right = asId(value, "right");
              if (left && right) next[left] = right;
            }
          }
          draft = next;
        } catch {
          draft = {};
        }
      }
      const lefts = pairs;
      const rights = E.derange(pairs, `${item.id}:${pack().attempts}`, (a, b) => a.id === b.id);
      const usedL = new Set(Object.keys(draft));
      const usedR = new Set(Object.values(draft));
      const onLeft = (value) => {
        if (picked) return;
        if (usedL.has(value)) {
          const next = { ...draft };
          delete next[value];
          practicePairs = next;
          matchPick = null;
          render();
          return;
        }
        if (matchPick?.side === "right") {
          practicePairs = { ...draft, [value]: matchPick.value };
          matchPick = null;
          render();
          return;
        }
        matchPick = { side: "left", value };
        render();
      };
      const onRight = (value) => {
        if (picked) return;
        if (usedR.has(value)) {
          const next = { ...draft };
          for (const key of Object.keys(next)) if (next[key] === value) delete next[key];
          practicePairs = next;
          matchPick = null;
          render();
          return;
        }
        if (matchPick?.side === "left") {
          practicePairs = { ...draft, [matchPick.value]: value };
          matchPick = null;
          render();
          return;
        }
        matchPick = { side: "right", value };
        render();
      };
      const allPaired = pairs.every((pair) => !!draft[pair.id]);
      const allCorrect = pairs.every((pair) => draft[pair.id] === pair.id);
      return [
        Object.keys(draft).length
          ? wrap(
              ...Object.entries(draft).map(([leftId, rightId]) =>
                button({
                  label: `${labelOf(leftId, "left")} — ${labelOf(rightId, "right")}`,
                  variant: "primary",
                  onClick: () => onLeft(leftId),
                }),
              ),
            )
          : null,
        el(
          "div",
          { class: "row-2" },
          el(
            "div",
            null,
            ...lefts
              .filter((pair) => !usedL.has(pair.id))
              .map((pair) =>
                button({
                  label: pair.greek,
                  variant: matchPick?.side === "left" && matchPick.value === pair.id ? "primary" : "quiet",
                  greek: true,
                  onClick: () => onLeft(pair.id),
                }),
              ),
          ),
          el(
            "div",
            null,
            ...rights
              .filter((pair) => !usedR.has(pair.id))
              .map((pair) =>
                button({
                  label: pair.english,
                  variant: matchPick?.side === "right" && matchPick.value === pair.id ? "primary" : "quiet",
                  onClick: () => onRight(pair.id),
                }),
              ),
          ),
        ),
        !picked
          ? button({
              label: "Check",
              variant: "primary",
              disabled: !allPaired,
              onClick: () => {
                if (!allPaired) return;
                lockPractice(item.id, JSON.stringify(draft), allCorrect);
              },
            })
          : null,
      ];
    }

    function practiceBody() {
      const key = practiceKey();
      const list = items();
      const p = pack();
      const heading =
        key === "eimi" ? `Practice · Related · ${data.eimi.practiceTitle}` : `Practice · Lesson ${key} · ${data.lessons[key].practiceTitle}`;
      const recordRows = [{ label: "This try", value: `${p.finalized ? p.lastScore : E.practiceScore(p, list)} of ${list.length}` }];
      if (p.bestScore > 0 || p.finalized) recordRows.push({ label: "Best score", value: `${p.bestScore} of ${list.length}` });
      if (p.attempts > 0) recordRows.push({ label: "Times completed", value: String(p.attempts) });
      if (p.firstCompletedAt) recordRows.push({ label: "First completed", value: E.formatStamp(p.firstCompletedAt) });
      if (p.lastCompletedAt) recordRows.push({ label: "Last completed", value: E.formatStamp(p.lastCompletedAt) });
      const practiceItem = p.step <= list.length ? list[p.order[p.step - 1]] : null;
      if (!practiceItem) {
        const score = p.finalized ? p.lastScore : E.practiceScore(p, list);
        const pct = list.length ? Math.round((score / list.length) * 100) : 0;
        const passedThisTry = list.length > 0 && score / list.length >= PASS_RATE;
        const passedEver = lessonPassed(key);
        const nextId = String(Number(key) + 1);
        const hasNextFree = key !== "eimi" && Number(nextId) <= FREE_MAX_LESSON && !!data.lessons[nextId];
        const canGoNext = (BETA_OPEN_ALL || passedEver) && hasNextFree;
        return section({
          heading,
          children: [
            passedThisTry
              ? status("success", `Passed! ${score} of ${list.length} (${pct}%).`)
              : status(
                  "warning",
                  BETA_OPEN_ALL
                    ? `${score} of ${list.length} (${pct}%). Aim for 70%+ to master this lesson.`
                    : `${score} of ${list.length} (${pct}%). Score at least 70% to unlock the next lesson.`,
                ),
            properties(recordRows),
            passedEver && key === String(data.johnLessons.length)
              ? data.lang === "latin"
                ? callout("All 50 lessons complete!", "You’ve finished Lessons I–L (John 1:1–21:25) in the Latin Vulgate.")
                : callout("All 50 lessons complete!", "You’ve finished the entire Gospel of John Greek Workbook.")
              : null,
            wrap(
              canGoNext
                ? button({ label: `Next lesson (Lesson ${nextId}) →`, variant: "primary", onClick: () => openLesson(nextId) })
                : null,
              button({ label: "Practice again", variant: canGoNext ? "quiet" : "primary", onClick: redoPractice }),
            ),
          ],
        });
      }
      const picked = p.answers[practiceItem.id];
      const kind = practiceItem.kind ?? "choose";
      const hideGreek =
        practiceItem.greek &&
        practiceItem.greek.replace(/[*.]/g, "").trim() === (practiceItem.answer ?? "").replace(/\./g, "").trim();
      return section({
        heading,
        children: [
          text(practiceItem.ref),
          practiceItem.greek && !hideGreek ? text(practiceItem.greek) : null,
          el("p", null, ...richText(practiceItem.prompt)),
          kind === "choose"
            ? wrap(
                ...E.permute(practiceItem.options ?? [], `${practiceItem.id}:${p.attempts}`).map((opt) =>
                  button({
                    label: opt,
                    variant: picked?.pick === opt ? "primary" : "quiet",
                    onClick: () => lockPractice(practiceItem.id, opt, opt === practiceItem.answer),
                  }),
                ),
              )
            : null,
          kind === "tiles" || kind === "capstone" ? practiceTiles(practiceItem, picked) : null,
          kind === "match" ? practiceMatch(practiceItem, picked) : null,
          picked?.correct ? status("success", richText(practiceItem.yes)) : null,
          picked && !picked.correct ? status("warning", richText(practiceItem.no)) : null,
          termCard(),
          kind === "capstone" && picked
            ? showModel
              ? text(`Model: ${practiceItem.model}`)
              : button({ label: "Show a model translation", onClick: () => { showModel = true; render(); } })
            : null,
        ].flat(),
      });
    }

    function header() {
      if (progress.view === "eimi") {
        return section({
          heading: data.eimi.heading,
          children: [
            text(data.eimi.blurb),
            progress.eimi.finalized ? status("success", "ἐστίν lesson complete.") : null,
          ],
        });
      }
      const built = builtLesson();
      const lesson = lessonState();
      return section({
        heading: `Lesson ${progress.lessonId}: ${built.title}`,
        children: [
          text(built.verses),
          lesson.finalized ? status("success", "Lesson complete.") : null,
        ],
      });
    }

    function sourcesBlock() {
      return section({
        heading: "Sources",
        collapsible: true,
        open: false,
        caption: storageOn
          ? "Your place and score are saved on this device."
          : "This browser would not save your place. Progress lasts only while the page is open.",
        children: [
          text(data.sources.text),
          el(
            "div",
            { class: "links" },
            ...data.sources.links.map((link) =>
              el("div", null, el("a", { href: link.href, target: "_blank", rel: "noopener noreferrer" }, link.title), el("span", { class: "site" }, link.site)),
            ),
          ),
        ],
      });
    }

    function render() {
      const { tab, view } = progress;
      const inLesson = view !== "map";
      const lesson = lessonState();
      const p = pack();
      const list = items();

      const hasCharts = inLesson && chartOptions().length > 0;
      const normTab = tab === "Charts" ? "Forms" : tab;
      const activeTab = normTab === "Forms" && !hasCharts ? "Lesson" : normTab;

      const body = [];
      if (inLesson) {
        const tabs = hasCharts ? ["Lesson", "Forms", "Words", "Practice"] : ["Lesson", "Words", "Practice"];
        body.push(segmented(tabs, activeTab, setTab));
      }
      if (activeTab === "Lesson" && view === "map") body.push(mapBody());
      if (activeTab === "Lesson" && view === "lesson") body.push(header(), johnBody());
      if (activeTab === "Lesson" && view === "eimi") body.push(header(), eimiBody());
      if (activeTab === "Forms" && hasCharts) body.push(...chartsBody());
      if (activeTab === "Words") body.push(wordsBody());
      if (activeTab === "Practice") body.push(practiceBody());
      if (inLesson) body.push(el("div", { class: "stepper-space", "aria-hidden": "true" }));

      const float = [];
      if (inLesson && activeTab === "Lesson") {
        const total = lessonSteps();
        const curStep = Math.min(lesson.step, total);
        const label = view === "eimi" ? E.eimiSectionLabel(curStep) : E.sectionLabel(curStep);
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, `Lesson · ${label}`),
              stepper(
                `Step ${curStep} of ${total}`,
                () => goToStep(curStep - 1),
                () => goToStep(curStep + 1),
                curStep <= 1,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Forms" && hasCharts) {
        const opts = chartOptions();
        const curIdx = Math.max(0, opts.findIndex((o) => o.value === chart));
        const curOpt = opts[curIdx] || opts[0];
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, `Forms · ${curOpt ? curOpt.label : ""}`),
              stepper(
                opts.length > 1 ? `Form ${curIdx + 1} of ${opts.length}` : "Forms",
                () => {
                  if (curIdx > 0) {
                    chart = opts[curIdx - 1].value;
                    render();
                  } else {
                    setLessonState((c) => ({ ...c, step: lessonSteps() }));
                    setTab("Lesson");
                  }
                },
                () => {
                  if (curIdx < opts.length - 1) {
                    chart = opts[curIdx + 1].value;
                    render();
                  } else {
                    setTab("Words");
                  }
                },
                false,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Words") {
        const opts = chartOptions();
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, "Words"),
              stepper(
                "Vocabulary",
                () => {
                  if (opts.length) {
                    chart = opts[opts.length - 1].value;
                    setTab("Forms");
                  } else {
                    setLessonState((c) => ({ ...c, step: lessonSteps() }));
                    setTab("Lesson");
                  }
                },
                () => {
                  setPractice((c) => ({ ...c, step: 1 }));
                  setTab("Practice");
                },
                false,
                false,
              ),
            ),
          ),
        );
      } else if (inLesson && activeTab === "Practice") {
        const screens = list.length + 1;
        const key = practiceKey();
        const nextId = String(Number(key) + 1);
        const canNextLesson = p.step >= screens && key !== "eimi" && lessonPassed(key) && lessonUnlocked(nextId);
        float.push(
          el(
            "div",
            { class: "floating" },
            el(
              "div",
              { class: "floating-inner" },
              el("div", { class: "step-label" }, p.step <= list.length ? `Practice · Question ${p.step} of ${list.length}` : "Practice · Score"),
              stepper(
                p.step <= list.length ? `Practice ${p.step} of ${list.length}` : "Score",
                () => goToPracticeStep(p.step - 1),
                () => goToPracticeStep(p.step + 1),
                false,
                p.step >= screens && !canNextLesson,
              ),
            ),
          ),
        );
      }

      const isLatin = data.lang === "latin";
      const isDidache = activeCourse === "didache";
      const isLpGrc = activeCourse === "lp-grc";
      const isLpLat = activeCourse === "lp-lat";
      const isOe = activeCourse === "oe-lp";
      const pageTitle =
        view === "lesson"
          ? `${isOe ? "Old English" : isLpGrc ? "Lord’s Prayer (Gk)" : isLpLat ? "Pater Noster" : isDidache ? "Didache" : isLatin ? "John (Latin)" : "John"} · Lesson ${progress.lessonId}`
          : view === "eimi"
            ? "John · εἰμί"
            : isOe
              ? "Reading Old English"
              : isLpGrc
              ? "The Lord’s Prayer (Greek)"
              : isLpLat
                ? "Pater Noster (Latin)"
                : isDidache
                  ? "Reading the Didache"
                  : isLatin
                    ? "Reading John · Latin"
                    : "Reading John";

      if (typeof document !== "undefined" && document.body) {
        document.body.classList.toggle("wb-pop", opened !== null);
      }

      $root.replaceChildren(
        el(
          "header",
          { class: "page-header" },
          el(
            "div",
            { class: "page-header-row" },
            view !== "map" ? button({ label: "‹ Contents", variant: "quiet toc-back", onClick: openMap }) : null,
            el("h1", null, pageTitle),
          ),
        ),
        ...body,
        ...float,
      );
    }

    render();
    window.__gallicantus = { data, getProgress: () => progress, openLesson, openEimi, openMap, setTab };
  }

  try {
    if (window.GALLICANTUS_DATA && activeCourse === "greek") {
      start(window.GALLICANTUS_DATA);
    } else {
      loadCourse(activeCourse);
    }
  } catch (err) {
    $root.replaceChildren(
      el("div", { class: "error" }, text("The workbook encountered a startup error."), el("pre", null, String(err))),
    );
  }
})();
