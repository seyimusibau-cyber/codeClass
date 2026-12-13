/* CodeClass: live "Try it yourself" editor, quizzes and lesson progress. */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const KEY = 'codeclass-done';
  const done = new Set(JSON.parse(localStorage.getItem(KEY) || '[]'));
  const save = () => localStorage.setItem(KEY, JSON.stringify([...done]));

  // ---------- mobile lesson menu
  const menu = $('.menu');
  if (menu) {
    if (!$('.side')) menu.style.display = 'none';
    menu.addEventListener('click', () => {
      const open = document.body.classList.toggle('nav-open');
      menu.setAttribute('aria-expanded', open);
    });
  }

  // ---------- courses menu: close it on Escape or a click elsewhere
  const courses = $('.courses');
  if (courses) {
    document.addEventListener('click', (e) => { if (!courses.contains(e.target)) courses.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && courses.open) { courses.open = false; $('summary', courses).focus(); } });
  }

  // ---------- active lesson + progress marks
  const here = location.pathname.split('/').pop();
  $$('.side a').forEach((a) => { if (a.getAttribute('href') === here) a.classList.add('active'); });
  const paint = () => {
    $$('[data-slug]').forEach((a) => { if (a.tagName === 'A') a.classList.toggle('done', done.has(a.dataset.slug)); });
    $$('.progress-line').forEach((p) => {
      const n = [...done].filter((s) => s.startsWith(p.dataset.track + '/')).length;
      p.textContent = n ? `You have finished ${n} of ${p.dataset.total} lessons` : '';
    });
  };
  const lesson = $('.lesson');
  const box = $('.mark-done');
  if (lesson && box) {
    box.checked = done.has(lesson.dataset.slug);
    box.addEventListener('change', () => {
      box.checked ? done.add(lesson.dataset.slug) : done.delete(lesson.dataset.slug);
      save(); paint();
    });
  }
  paint();

  // ---------- quizzes
  $$('.check-quiz').forEach((btn) => btn.addEventListener('click', () => {
    const quiz = btn.closest('.quiz');
    let right = 0; const qs = $$('.q', quiz);
    qs.forEach((q) => {
      const pick = $('input:checked', q);
      const ans = q.dataset.answer;
      const res = $('.q-result', q);
      $$('.opt', q).forEach((o) => o.classList.remove('right', 'wrong'));
      if (!pick) { res.textContent = 'Pick an answer first.'; res.className = 'q-result no'; return; }
      const ok = pick.value === ans;
      if (ok) right++;
      pick.closest('.opt').classList.add(ok ? 'right' : 'wrong');
      if (!ok) $$('.opt', q)[+ans].classList.add('right');
      res.textContent = (ok ? 'Correct. ' : 'Not quite. ') + (q.dataset.why || '');
      res.className = 'q-result ' + (ok ? 'ok' : 'no');
    });
    $('.quiz-score', quiz).textContent = `You scored ${right} out of ${qs.length}.` +
      (right === qs.length ? ' Excellent work!' : ' Read the hints, then try again.');
    if (right === qs.length && lesson && box && !box.checked) { box.checked = true; box.dispatchEvent(new Event('change')); }
  }));

  // ---------- live editor
  // The runner page lives inside a sandboxed iframe (no same-origin access), and posts console output back.
  const RUNNER = `<script>
    const send = (type, args) => parent.postMessage({ __cc: 1, type, text: args.map(fmt).join(' ') }, '*');
    function fmt(v, depth = 0, top = true) {
      if (typeof v === 'string') return top ? v : JSON.stringify(v).replace(/^"|"$/g, "'");
      if (typeof v === 'function') return '[Function: ' + (v.name || 'anonymous') + ']';
      if (v === undefined) return 'undefined';
      if (v === null || typeof v !== 'object') return String(v);
      if (v instanceof Error) return v.name + ': ' + v.message;
      if (depth > 2) return Array.isArray(v) ? '[Array]' : '[Object]';
      if (Array.isArray(v)) return v.length ? '[ ' + v.map((x) => fmt(x, depth + 1, false)).join(', ') + ' ]' : '[]';
      const keys = Object.keys(v);
      return keys.length ? '{ ' + keys.map((k) => (/^[A-Za-z_$][\\w$]*$/.test(k) ? k : "'" + k + "'") + ': ' + fmt(v[k], depth + 1, false)).join(', ') + ' }' : '{}';
    }
    ['log', 'info', 'warn', 'error'].forEach((m) => { console[m] = (...a) => send(m, a); });
    window.onerror = (msg) => { send('error', [String(msg).replace(/^Uncaught /, '')]); return true; };
    window.onunhandledrejection = (e) => send('error', ['Unhandled promise rejection: ' + (e.reason && e.reason.message || e.reason)]);
  <\/script>`;

  const PREVIEW_CSS = '<style>body{font-family:system-ui,sans-serif;line-height:1.5;margin:14px;color:#14213d}</style>';
  const SIZER = '<script>(()=>{const s=()=>parent.postMessage({__cch:Math.ceil(document.documentElement.getBoundingClientRect().height)},"*");addEventListener("load",s);new ResizeObserver(s).observe(document.documentElement);})()<\/script>';
  const REACT = 'https://esm.sh/';

  let ts = null;
  const loadTS = () => ts || (ts = new Promise((ok, fail) => {
    const s = document.createElement('script');
    s.src = 'https://cdn.jsdelivr.net/npm/typescript@5.9.3/lib/typescript.min.js';
    s.onload = () => ok(window.ts); s.onerror = () => fail(new Error('Could not load the TypeScript compiler. Check your connection.'));
    document.head.appendChild(s);
  }));

  // previews and live pages tell us how tall they are, so nothing is cut off
  window.addEventListener('message', (e) => {
    const h = e.data && e.data.__cch; if (!(h > 0)) return;
    const f = $$('.preview iframe, .live-out iframe').find((x) => x.contentWindow === e.source);
    if (f) f.style.height = Math.min(Math.max(h, 60), 900) + 2 + 'px';
  });

  window.addEventListener('message', (e) => {
    const d = e.data; if (!d || !d.__cc) return;
    const out = runs.get(e.source); if (!out) return;
    const line = document.createElement('div');
    if (d.type === 'error') line.className = 'err';
    line.textContent = d.text;
    if (out.dataset.empty) { out.textContent = ''; delete out.dataset.empty; }
    out.appendChild(line);
  });
  const runs = new Map();

  // ---------- Python (Pyodide in a worker, so a runaway loop can be stopped)
  const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
  const PY_WORKER = `import { loadPyodide } from '${PYODIDE}pyodide.mjs';
    let cur = 0;
    const PLOT = \`
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as _plt, io as _io, base64 as _b64, warnings as _w
def _show(*a, **k):
    for n in _plt.get_fignums():
        b = _io.BytesIO()
        with _w.catch_warnings():
            _w.simplefilter('ignore')   # matplotlib's notes to itself, not about the student's code
            _plt.figure(n).savefig(b, dpi=144, bbox_inches='tight', format='png')
        _cc_send(_b64.b64encode(b.getvalue()).decode())
    _plt.close('all')
_plt.close('all'); _plt.show = _show
\`;
    const ready = loadPyodide({ indexURL: '${PYODIDE}' });
    onmessage = async (e) => {
      const { id, code, files } = e.data;
      const py = await ready;
      try {
        if (/^\\s*(import|from)\\s+(pandas|numpy|matplotlib)/m.test(code)) {
          postMessage({ id, t: 'load', s: 'Loading the data tools (first run only, this can take a minute)…' });
          await py.loadPackagesFromImports(code, { messageCallback() {}, errorCallback() {} });
          // every plt.show() sends a picture to the page
          if (/matplotlib|\\.plot/.test(code)) {
            await py.loadPackage('matplotlib', { messageCallback() {}, errorCallback() {} });
            py.globals.set('_cc_send', (s) => postMessage({ id: cur, t: 'img', s }));
            await py.runPythonAsync(PLOT);
          }
        }
        for (const [name, url] of files) {
          const r = await fetch(url); if (!r.ok) throw new Error('Could not load ' + name);
          py.FS.writeFile(name, new Uint8Array(await r.arrayBuffer()));
        }
      } catch (x) { postMessage({ id, t: 'ready' }); postMessage({ id, t: 'err', s: 'Could not load the data tools. Check your connection and press Run again.' }); postMessage({ id, t: 'end' }); return; }
      cur = id;
      postMessage({ id, t: 'ready' });
      py.setStdout({ batched: (s) => postMessage({ id, t: 'out', s }) });
      py.setStderr({ batched: (s) => postMessage({ id, t: 'err', s }) });
      try {
        // a fresh namespace per run, so variables from an earlier run never leak into this one
        await py.runPythonAsync(code, { globals: py.toPy({ __name__: '__main__' }) });
      } catch (x) {
        const lines = String(x.message).trim().split('\\n');
        const at = lines.filter((l) => l.includes('File "<exec>"')).pop();
        const m = at && at.match(/line (\\d+)/);
        postMessage({ id, t: 'err', s: (m ? 'Line ' + m[1] + ': ' : '') + lines.pop() });
      }
      postMessage({ id, t: 'end' });
    };`;
  let pyWorker = null, pyBusy = false, pyWarm = false, pyRun = 0;
  function runPy(code, pre) {
    const id = ++pyRun;
    if (pyWorker && pyBusy) { pyWorker.terminate(); pyWorker = null; }  // a new run replaces one still going
    if (!pyWorker) {
      pyWorker = new Worker(URL.createObjectURL(new Blob([PY_WORKER], { type: 'text/javascript' })), { type: 'module' });
    }
    const w = pyWorker;
    pre.textContent = pyWarm ? '(running…)' : 'Loading Python in your browser (first run only, about 10 MB)…';
    let stop = setTimeout(() => fail('Python took too long to load. Check your connection and press Run again.'), 150000);
    function fail(msg) {
      if (w === pyWorker) { w.terminate(); pyWorker = null; pyBusy = false; }
      if (id === pyRun) add(pre, msg, 'err');
    }
    pyBusy = true;
    w.onmessage = (e) => {
      const d = e.data;
      if (d.id !== pyRun) return;                       // output from an old run
      if (d.t === 'load') { pre.textContent = d.s; return; }
      if (d.t === 'img') {
        if (pre.dataset.empty) { pre.textContent = ''; delete pre.dataset.empty; }
        const img = document.createElement('img');
        img.className = 'chart'; img.alt = 'Your chart'; img.src = 'data:image/png;base64,' + d.s;
        pre.appendChild(img); return;
      }
      if (d.t === 'ready') {
        pyWarm = true; pre.textContent = ''; pre.dataset.empty = '1';
        clearTimeout(stop);                              // infinite-loop guard starts once Python is loaded
        stop = setTimeout(() => fail('Stopped: the code ran for more than 20 seconds (is there a loop that never ends?)'), 20000);
        return;
      }
      if (d.t === 'end') {
        clearTimeout(stop); pyBusy = false;
        if (pre.dataset.empty) pre.textContent = '(no output: use print() to show something)';
        return;
      }
      add(pre, d.s, d.t === 'err' ? 'err' : '');
    };
    w.onerror = (e) => { clearTimeout(stop); fail('Could not start Python: ' + (e.message || 'check your connection')); };
    // practice files used by the Data Analysis course, sent to Python only when the code names them
    const files = ['shop_sales.csv', 'products.csv', 'messy_orders.csv', 'study.csv'].filter((f) => code.includes(f))
      .map((f) => [f, new URL('/data/' + f, location.href).href]);
    w.postMessage({ id, code, files });
  }

  // ---------- SQL (SQLite compiled to WebAssembly): a fresh copy of the practice database for every run
  const SQLJS = 'https://cdn.jsdelivr.net/npm/sql.js@1.17.0/dist/';
  let sqlMod = null;
  const loadSql = () => sqlMod || (sqlMod = (async () => {
    await new Promise((ok, fail) => { const s = document.createElement('script'); s.src = SQLJS + 'sql-wasm.js'; s.onload = ok; s.onerror = () => fail(new Error('check your connection')); document.head.appendChild(s); });
    const [SQL, seed] = await Promise.all([window.initSqlJs({ locateFile: (f) => SQLJS + f }), fetch('/data/school.sql').then((r) => r.text())]);
    return { SQL, seed };
  })().catch((e) => { sqlMod = null; throw e; }));
  function sqlTable(cols, rows) {
    const body = rows.map((r) => r.map((v) => (v === null ? 'NULL' : String(v))));
    const num = cols.map((_, i) => rows.length > 0 && rows.every((r) => r[i] === null || typeof r[i] === 'number'));
    const w = cols.map((c, i) => Math.max(c.length, ...body.map((b) => b[i].length)));
    const line = (v) => v.map((x, i) => (num[i] ? x.padStart(w[i]) : x.padEnd(w[i]))).join('  ').trimEnd();
    return [line(cols), w.map((n) => '-'.repeat(n)).join('  '), ...body.map(line), ...(rows.length ? [] : ['(no rows)'])].join('\n');
  }
  async function runSql(code, pre) {
    pre.textContent = 'Loading the database (first run only)…';
    let mod;
    try { mod = await loadSql(); } catch (e) { pre.textContent = ''; add(pre, 'Could not load the database: ' + e.message, 'err'); return; }
    const db = new mod.SQL.Database();
    pre.textContent = ''; pre.dataset.empty = '1';
    const gap = () => { if (!pre.dataset.empty) add(pre, '\u00a0', ''); };
    try {
      db.run(mod.seed);
      for (const st of db.iterateStatements(code)) {
        const text = st.getSQL().replace(/--.*$/gm, '').trim();
        if (!text) continue;
        const cols = st.getColumnNames(), rows = [];
        while (st.step()) { rows.push(st.get()); if (rows.length >= 500) break; }
        gap();
        if (cols.length) add(pre, sqlTable(cols, rows), '');
        else if (/^(insert|update|delete)\b/i.test(text)) { const n = db.getRowsModified(); add(pre, n + ' row' + (n === 1 ? '' : 's') + ' changed', ''); }
        else add(pre, 'Done', '');
      }
      if (pre.dataset.empty) pre.textContent = '(nothing to run: write a SQL statement ending with ;)';
    } catch (e) { gap(); add(pre, 'Error: ' + e.message, 'err'); } finally { db.close(); }
  }

  // ---------- PHP (php-wasm): a fresh interpreter for every run, so functions and variables never carry over
  let phpMod = null, phpRun = 0;
  const loadPhpMod = () => phpMod || (phpMod = import('https://cdn.jsdelivr.net/npm/php-wasm@0.2.0/PhpWeb.mjs'));
  async function runPhp(code, pre) {
    const id = ++phpRun;
    pre.textContent = phpMod ? '(running…)' : 'Loading PHP in your browser (first run only)…';
    try {
      const { PhpWeb } = await loadPhpMod();
      const php = new PhpWeb();
      const mine = () => id === phpRun;
      php.addEventListener('output', (e) => mine() && add(pre, String(e.detail).replace(/\n$/, ''), ''));
      php.addEventListener('error', (e) => mine() && add(pre, String(e.detail).replace(/\n$/, ''), 'err'));
      await new Promise((ok) => php.addEventListener('ready', ok, { once: true }));
      if (!mine()) return;
      pre.textContent = ''; pre.dataset.empty = '1';
      await php.run(code);
      if (mine() && pre.dataset.empty) pre.textContent = '(no output: use echo to show something)';
    } catch (err) { if (id === phpRun) { pre.textContent = ''; add(pre, 'Could not load PHP: ' + err.message, 'err'); } }
  }

  function add(pre, text, cls) {
    if (pre.dataset.empty) { pre.textContent = ''; delete pre.dataset.empty; }
    const line = document.createElement('div');
    if (cls) line.className = cls;
    line.textContent = text;
    pre.appendChild(line);
  }

  async function run(fig, code, outBox) {
    outBox.innerHTML = '';
    const lang = fig.dataset.lang;
    if (lang === 'py' || lang === 'php' || lang === 'sql') {
      const pre = document.createElement('pre');
      outBox.appendChild(pre);
      return { py: runPy, php: runPhp, sql: runSql }[lang](code, pre);
    }
    const frame = document.createElement('iframe');
    frame.setAttribute('sandbox', 'allow-scripts allow-modals');
    frame.title = 'Code output';
    if (lang === 'html' || lang === 'jsx') {
      const log = document.createElement('pre'); log.className = 'live-log'; log.dataset.empty = '1';   // console.log and errors
      let doc;
      const base = /<style|<link/.test(code) && lang === 'html' ? '' : PREVIEW_CSS;
      if (lang === 'html') {
        // the helpers go after <!doctype html>, so the page is never pushed into old "quirks" mode
        const dt = (code.match(/^\s*<!doctype[^>]*>/i) || ['<!doctype html>'])[0];
        doc = dt + base + RUNNER + SIZER + code.replace(/^\s*<!doctype[^>]*>/i, '');
      } else {
        outBox.innerHTML = '<pre>Loading React…</pre>';
        try {
          const T = await loadTS();
          const out = T.transpileModule(code + '\nimport { createRoot as __c } from "react-dom/client"; __c(document.getElementById("root")).render(<App />);',
            { fileName: 'app.tsx', reportDiagnostics: true, compilerOptions: { target: T.ScriptTarget.ES2022, module: T.ModuleKind.ESNext, jsx: T.JsxEmit.ReactJSX } });
          const bad = out.diagnostics[0];
          if (bad) throw new Error('Line ' + (code.slice(0, bad.start).split('\n').length) + ': ' + T.flattenDiagnosticMessageText(bad.messageText, ' '));
          doc = '<!doctype html>' + base + RUNNER + SIZER + '<script type="importmap">' + JSON.stringify({ imports: {
            react: REACT + 'react@19.3.1', 'react/jsx-runtime': REACT + 'react@19.3.1/jsx-runtime', 'react-dom': REACT + 'react-dom@19.3.1?external=react', 'react-dom/client': REACT + 'react-dom@19.3.1/client?external=react' } })
            + '<\/script><div id="root"></div><script type="module">' + out.outputText.replace(/<\/script/gi, '<\\/script') + '<\/script>';
        } catch (err) { outBox.innerHTML = ''; const p = document.createElement('pre'); p.className = 'err'; p.textContent = err.message; outBox.appendChild(p); return; }
        outBox.innerHTML = '';
      }
      frame.srcdoc = doc;
      outBox.append(frame, log);
      runs.set(frame.contentWindow, log);
      return;
    }
    let js = code;
    if (lang === 'ts') {
      outBox.innerHTML = '<pre>Loading the TypeScript compiler…</pre>';
      try {
        const T = await loadTS();
        js = T.transpileModule(code, { compilerOptions: { target: T.ScriptTarget.ES2020, module: T.ModuleKind.None } }).outputText;
      } catch (err) { outBox.innerHTML = ''; const p = document.createElement('pre'); p.className = 'err'; p.textContent = err.message; outBox.appendChild(p); return; }
      outBox.innerHTML = '';
    }
    const pre = document.createElement('pre'); pre.dataset.empty = '1'; pre.textContent = '(running…)';
    frame.style.display = 'none';
    outBox.append(pre, frame);
    frame.srcdoc = RUNNER + '<script>var exports = {};\n' + js.replace(/<\/script/gi, '<\\/script') + '\n<\/script>';
    runs.set(frame.contentWindow, pre);
    frame.addEventListener('load', () => runs.set(frame.contentWindow, pre));
    setTimeout(() => { if (pre.dataset.empty) pre.textContent = '(no output: use console.log to print something)'; }, 1500);
    setTimeout(() => frame.remove(), 15000); // stops runaway code
  }

  $$('.try').forEach((btn) => btn.addEventListener('click', () => {
    const fig = document.getElementById(btn.dataset.target);
    const original = JSON.parse(fig.dataset.code);
    btn.remove();
    const pre = $('pre.code', fig);
    const out = $('.output', fig);
    const ed = document.createElement('textarea');
    ed.className = 'editor'; ed.value = original; ed.spellcheck = false;
    ed.setAttribute('aria-label', 'Code editor');
    ed.rows = Math.min(28, original.split('\n').length + 2);
    const bar = document.createElement('div'); bar.className = 'editor-bar';
    bar.innerHTML = '<button type="button" class="run">Run ▶</button><button type="button" class="reset">Reset</button>' +
      ({ ts: '<span class="note-small">Runs in your browser. Type errors are checked on the TypeScript Playground.</span>',
         py: '<span class="note-small">Real Python, running in your browser. Ctrl/Cmd + Enter to run</span>',
         sql: '<span class="note-small">Real SQLite, running in your browser. Every run starts with a fresh database.</span>',
         php: '<span class="note-small">Real PHP, running in your browser. Ctrl/Cmd + Enter to run</span>' }[fig.dataset.lang]
        || '<span class="note-small">Ctrl/Cmd + Enter to run</span>');
    const live = document.createElement('div'); live.className = 'live-out';
    pre.replaceWith(ed); if (out) out.remove();
    ed.after(bar); bar.after(live);
    const go = () => run(fig, ed.value, live);
    $('.run', bar).addEventListener('click', go);
    $('.reset', bar).addEventListener('click', () => { ed.value = original; go(); });
    ed.addEventListener('keydown', (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') { e.preventDefault(); go(); }
      if (e.key === 'Tab') { e.preventDefault(); const s = ed.selectionStart; ed.setRangeText('  ', s, ed.selectionEnd, 'end'); }
    });
    ed.focus(); go();
  }));
})();
