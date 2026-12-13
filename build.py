"""CodeClass site builder.

    python3 build.py            build the site into ./dist
    python3 build.py --check    build, and fail if any example's output changed or an
                                "error" example stopped erroring

Lessons live in content/<track>/NN-slug.md with a YAML header:

    ---
    title: JavaScript Variables
    summary: One line for the lesson list and search engines.
    quiz:
      - q: Which keyword declares a variable that cannot be reassigned?
        options: [var, let, const]
        answer: 2
        why: const creates a binding that cannot be reassigned.
    ---

Code fences:
    ```js run      executed with Node; real output shown under it; "Try it" editor
    ```ts run      type-checked (strict) with tsc, then run; output shown
    ```ts error    must FAIL type-checking; the real tsc errors are shown
    ```html run    rendered live in a sandboxed frame; "Try it" editor
    ```py run      executed with python3; output shown; "Try it" editor (Pyodide in the browser)
    ```py error    must raise; the last line of the traceback is shown
    ```py data     like py run, but with pandas/matplotlib (.venv) and the files in static/data/;
                   every plt.show() becomes a picture under the code
    ```cs run      executed with `dotnet run file.cs` (.NET 10+); output shown (no in-browser editor)
    ```cs error    must FAIL to compile; the real C# compiler errors are shown
    ```php run     executed with php; output shown; "Try it" editor (php-wasm in the browser)
    ```js / ```ts / ```html / ```bash / ```py / ```cs / ```php   shown only

The data course needs: python3 -m venv .venv && .venv/bin/pip install -r requirements-data.txt
(the same versions the browser uses, so both print the same thing).

Running examples needs node, python3, php and dotnet (10+) on PATH, and typescript in
./node_modules (npm install). Results are cached in .cache/ by a hash of the code, so only
new or edited examples are executed again.
"""
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import markdown
import yaml
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, 'content')
STATIC = os.path.join(ROOT, 'static')
DIST = os.path.join(ROOT, 'dist')
SITE = 'CodeClass'
AUTHOR = 'Seyi Musibau'
BASE_URL = os.environ.get('CODECLASS_URL', 'https://codeclass-five.vercel.app')
TSC = os.path.join(ROOT, 'node_modules', '.bin', 'tsc')

CACHE = os.path.join(ROOT, '.cache')

TRACKS = [
    ('js', 'JavaScript', 'The language of the web, from your first line of code to working with real data.'),
    ('ts', 'TypeScript', 'JavaScript with types: catch mistakes before your users do.'),
    ('py', 'Python', 'The friendliest first language: readable code for automation, data and AI.'),
    ('cs', 'C# and .NET', "Microsoft's modern, typed language for apps, games, APIs and enterprise systems."),
    ('php', 'PHP', 'The server-side language behind WordPress, Laravel and much of the web.'),
    ('data', 'Data Analysis', 'Turn rows of raw data into clear answers and charts, with Python and pandas.'),
]
COURSE_NAMES = ', '.join(t[1] for t in TRACKS[:-1]) + f' and {TRACKS[-1][1]}'
BADGE = {'cs': 'C#', 'data': 'DATA'}
LABELS = {'js': 'JavaScript', 'ts': 'TypeScript', 'html': 'HTML', 'bash': 'Terminal',
          'py': 'Python', 'cs': 'C#', 'php': 'PHP', 'text': 'Text'}
BROWSER_RUN = ('js', 'ts', 'html', 'py', 'php')   # languages with a live "Try it" editor

FENCE = re.compile(r'^```([\w-]+)?(?:[ \t]+(run|error|data))?[ \t]*\n(.*?)^```[ \t]*$', re.S | re.M)
FMT = HtmlFormatter(nowrap=True)


def esc(s):
    return html.escape(s, quote=True)


def hl(code, lang):
    try:
        lexer = get_lexer_by_name({'ts': 'typescript', 'js': 'javascript', 'bash': 'bash', 'py': 'python',
                                   'cs': 'csharp', 'php': 'php', 'html': 'html', 'text': 'text'}.get(lang, lang))
    except Exception:
        lexer = get_lexer_by_name('text')
    return highlight(code, lexer, FMT)


# ---------------------------------------------------------------- running examples
def run_js(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.js')
        open(p, 'w').write(code)
        r = subprocess.run(['node', p], capture_output=True, text=True, timeout=20, cwd=d)
        out = (r.stdout + r.stderr).rstrip()
        if r.returncode != 0:
            raise RuntimeError(f'JS example failed:\n{code}\n---\n{out}')
        return out


def tsc(code, d):
    p = os.path.join(d, 'ex.ts')
    # appended on the last line so line numbers in errors still match the example
    open(p, 'w').write(code + '\nexport {};\n')
    r = subprocess.run([TSC, '--strict', '--target', 'es2022', '--module', 'commonjs',
                        '--lib', 'es2022,dom', '--pretty', 'false', p],
                       capture_output=True, text=True, timeout=60, cwd=d)
    return r, os.path.join(d, 'ex.js')


def run_ts(code):
    with tempfile.TemporaryDirectory() as d:
        r, js = tsc(code, d)
        if r.returncode != 0:
            raise RuntimeError(f'TS example failed to compile:\n{code}\n---\n{r.stdout}{r.stderr}')
        r2 = subprocess.run(['node', js], capture_output=True, text=True, timeout=20, cwd=d)
        if r2.returncode != 0:
            raise RuntimeError(f'TS example crashed:\n{code}\n---\n{r2.stdout}{r2.stderr}')
        return (r2.stdout + r2.stderr).rstrip()


def ts_errors(code):
    with tempfile.TemporaryDirectory() as d:
        r, _ = tsc(code, d)
        if r.returncode == 0:
            raise RuntimeError(f'"ts error" example compiled cleanly, but it should fail:\n{code}')
        lines = []
        for ln in (r.stdout + r.stderr).splitlines():
            m = re.match(r'.*?ex\.ts\((\d+),(\d+)\): (error TS\d+: .*)', ln)
            if m:
                lines.append(f'Line {m.group(1)}: {m.group(3)}')
        return '\n'.join(lines)


def cached(kind, code, fn):
    """Run fn(code) once per distinct (kind, code); later builds reuse the stored result."""
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha256(f'{kind}\0{code}'.encode()).hexdigest()[:24]
    f = os.path.join(CACHE, f'{kind}-{key}.txt')
    if os.path.exists(f):
        return open(f).read()
    out = fn(code)
    open(f, 'w').write(out)
    return out


def run_py(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.py')
        open(p, 'w').write(code)
        r = subprocess.run(['python3', '-I', p], capture_output=True, text=True, timeout=30, cwd=d)
        if r.returncode != 0:
            raise RuntimeError(f'Python example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return (r.stdout + r.stderr).rstrip()


def py_error(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.py')
        open(p, 'w').write(code)
        r = subprocess.run(['python3', '-I', p], capture_output=True, text=True, timeout=30, cwd=d)
        if r.returncode == 0:
            raise RuntimeError(f'"py error" example ran cleanly, but it should raise:\n{code}')
        tb = r.stderr.strip().splitlines()
        line = next((m.group(1) for ln in tb for m in [re.search(r'ex\.py", line (\d+)', ln)] if m), None)
        out = r.stdout.rstrip()
        return ((out + '\n') if out else '') + (f'Line {line}: ' if line else '') + tb[-1]


DATA_PY = os.path.join(ROOT, '.venv', 'bin', 'python')
# Runs the example, saving a picture (and its title, for screen readers) at every plt.show()
DATA_WRAP = '''import json, runpy, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
titles = []
def show(*a, **k):
    for n in plt.get_fignums():
        f = plt.figure(n)
        titles.append(" / ".join(x.get_title() for x in f.axes if x.get_title()))
        f.savefig(f"chart-{len(titles)}.png", dpi=144, bbox_inches="tight")
    plt.close("all")
plt.show = show
runpy.run_path("ex.py", run_name="__main__")
if plt.get_fignums(): sys.exit("chart made but plt.show() never called")
json.dump(titles, open("titles.json", "w"))
'''


def run_data(code):
    """-> JSON {out, charts: [{file, title}]}; the pictures are kept in .cache/."""
    data = os.path.join(STATIC, 'data')
    with tempfile.TemporaryDirectory() as d:
        for f in os.listdir(data):
            shutil.copy(os.path.join(data, f), d)
        open(os.path.join(d, 'ex.py'), 'w').write(code)
        r = subprocess.run([DATA_PY, '-c', DATA_WRAP], capture_output=True, text=True, timeout=120, cwd=d)
        if r.returncode != 0 or 'Warning' in r.stderr:
            raise RuntimeError(f'Data example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        charts = []
        for i, t in enumerate(json.load(open(os.path.join(d, 'titles.json'))), 1):
            if not t:
                raise RuntimeError(f'Give this chart a title:\n{code}')
            name = f'{hashlib.sha256(code.encode()).hexdigest()[:12]}-{i}.png'
            shutil.copy(os.path.join(d, f'chart-{i}.png'), os.path.join(CACHE, name))
            charts.append({'file': name, 'title': t})
        return json.dumps({'out': r.stdout.rstrip(), 'charts': charts})


def data_key(code):
    """The result also depends on the data files, so they are part of the cache key."""
    d = os.path.join(STATIC, 'data')
    return hashlib.sha256(b''.join(open(os.path.join(d, f), 'rb').read() for f in sorted(os.listdir(d)))).hexdigest()[:12]


DOTNET_ENV = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT='1', DOTNET_NOLOGO='1')


def run_cs(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.cs')
        open(p, 'w').write(code)
        r = subprocess.run(['dotnet', 'run', p], capture_output=True, text=True, timeout=240, cwd=d, env=DOTNET_ENV)
        if r.returncode != 0:
            raise RuntimeError(f'C# example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return r.stdout.rstrip()


def cs_errors(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.cs')
        open(p, 'w').write(code)
        r = subprocess.run(['dotnet', 'run', p], capture_output=True, text=True, timeout=240, cwd=d, env=DOTNET_ENV)
        if r.returncode == 0:
            raise RuntimeError(f'"cs error" example compiled cleanly, but it should fail:\n{code}')
        seen, lines = set(), []
        for ln in (r.stdout + r.stderr).splitlines():
            m = re.search(r'ex\.cs\((\d+),\d+\): error (CS\d+): (.*?)(?: \[.*\])?$', ln)
            if m and m.group(0) not in seen:
                seen.add(m.group(0))
                lines.append(f'Line {m.group(1)}: error {m.group(2)}: {m.group(3)}')
        if not lines:
            raise RuntimeError(f'"cs error" example failed without compiler errors:\n{r.stdout}{r.stderr}')
        return '\n'.join(lines)


def run_php(code):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'ex.php')
        open(p, 'w').write(code)
        r = subprocess.run(['php', '-n', p], capture_output=True, text=True, timeout=30, cwd=d)
        out = (r.stdout + r.stderr).rstrip()
        if r.returncode != 0 or 'Fatal error' in out or 'Warning:' in out:
            raise RuntimeError(f'PHP example failed:\n{code}\n---\n{out}')
        return out


RUNNERS = {('js', 'run'): run_js, ('ts', 'run'): run_ts, ('ts', 'error'): ts_errors,
           ('py', 'run'): run_py, ('py', 'error'): py_error, ('cs', 'run'): run_cs,
           ('cs', 'error'): cs_errors, ('php', 'run'): run_php}
ERROR_LABEL = {'ts': 'TypeScript says', 'cs': 'The C# compiler says', 'py': 'Python says'}


# ---------------------------------------------------------------- rendering a lesson
def render_block(lang, mode, code, ctx):
    code = code.rstrip('\n')
    ctx['n'] += 1
    bid = f'ex{ctx["n"]}'
    label = LABELS.get(lang, lang or 'Code')
    head = f'<div class="code-head"><span>{label}</span>'
    out_html = ''
    if (lang, mode) == ('py', 'data'):
        res = json.loads(cached(f'py-data-{data_key(code)}', code, run_data))
        ctx['outputs'].append(res['out'])
        pics = ''
        for c in res['charts']:
            os.makedirs(os.path.join(DIST, 'charts'), exist_ok=True)
            shutil.copy(os.path.join(CACHE, c['file']), os.path.join(DIST, 'charts', c['file']))
            pics += f'<img class="chart" loading="lazy" src="../charts/{c["file"]}" alt="Chart: {esc(c["title"])}">'
        text = f'<pre>{esc(res["out"])}</pre>' if res['out'] or not pics else ''
        out_html = f'<div class="output"><div class="out-label">Output</div>{text}{pics}</div>'
    runnable = mode in ('run', 'data') and lang in BROWSER_RUN
    fn = RUNNERS.get((lang, mode))
    if mode and lang != 'html' and mode != 'data' and not fn:
        raise RuntimeError(f'unknown fence "{lang} {mode}"')
    if fn:
        out = cached(f'{lang}-{mode}', code, fn)
        ctx['outputs'].append(out)
        if mode == 'error':
            out_html = f'<div class="output error"><div class="out-label">{ERROR_LABEL[lang]}</div><pre>{esc(out)}</pre></div>'
        else:
            out_html = f'<div class="output"><div class="out-label">Output</div><pre>{esc(out) or "(no output)"}</pre></div>'
    if mode == 'run' and lang == 'cs':
        head += '<span class="run-note">Run it with <code>dotnet run</code></span>'
    if runnable:
        head += f'<button class="try" data-target="{bid}" type="button">Try it yourself &rsaquo;</button>'
    head += '</div>'
    data = f' data-lang="{lang}" data-code="{esc(json.dumps(code))}"' if runnable else ''
    return (f'<figure class="example" id="{bid}"{data}>{head}'
            f'<pre class="code"><code>{hl(code, lang or "text")}</code></pre>{out_html}</figure>')


def render_body(md_text, ctx):
    blocks = []

    def stash(m):
        blocks.append(render_block(m.group(1) or '', m.group(2) or '', m.group(3), ctx))
        return f'\n\n@@BLOCK{len(blocks) - 1}@@\n\n'

    text = FENCE.sub(stash, md_text)
    body = markdown.markdown(text, extensions=['tables', 'sane_lists', 'attr_list'])
    for i, b in enumerate(blocks):
        body = body.replace(f'<p>@@BLOCK{i}@@</p>', b)
    # callouts: paragraphs that start with **Tip:** / **Note:** / **Watch out:**
    body = re.sub(r'<p><strong>(Tip|Note|Watch out|Remember):</strong>',
                  lambda m: f'<p class="callout {m.group(1).split()[0].lower()}"><strong>{m.group(1)}:</strong>', body)
    return body


def parse(path):
    raw = open(path).read()
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', raw, re.S)
    if not m:
        raise SystemExit(f'{path}: missing YAML header')
    try:
        meta = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        raise SystemExit(f'{path}: bad YAML header: {e}')
    meta['body_md'] = m.group(2)
    return meta


def quiz_html(quiz):
    if not quiz:
        return ''
    items = []
    for i, q in enumerate(quiz):
        opts = ''.join(
            f'<label class="opt"><input type="radio" name="q{i}" value="{j}"><span>{markdown.markdown(str(o))[3:-4]}</span></label>'
            for j, o in enumerate(q['options']))
        items.append(f'<div class="q" data-answer="{q["answer"]}" data-why="{esc(q.get("why", ""))}">'
                     f'<p class="q-text"><b>{i + 1}.</b> {markdown.markdown(q["q"])[3:-4]}</p>{opts}'
                     f'<p class="q-result" aria-live="polite"></p></div>')
    return (f'<section class="quiz" aria-labelledby="quiz-h"><h2 id="quiz-h">Test yourself</h2>'
            f'{"".join(items)}<button type="button" class="btn check-quiz">Check my answers</button>'
            f'<p class="quiz-score" aria-live="polite"></p></section>')


def comments_html(page_id):
    """The comment box. static/comments.js fills it in from /api/comments."""
    return f'''<section class="comments" data-page="{page_id}" data-author="{AUTHOR}" aria-labelledby="c-h">
<h2 id="c-h">Questions and comments</h2>
<div class="c-list"><p class="c-empty">Loading comments…</p></div>
<form class="c-form">
<label>Your name<input name="name" required minlength="2" maxlength="40" autocomplete="given-name"></label>
<label>Your question or comment<textarea name="body" rows="4" required minlength="3" maxlength="1500"></textarea></label>
<label class="c-trap" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="c-note">A first name is enough. Please do not share phone numbers, emails or passwords. Comments are checked before they appear.</p>
<button class="btn">Send comment</button>
<p class="c-msg" aria-live="polite"></p>
</form></section>'''


# ---------------------------------------------------------------- page shell
def page(title, desc, body, rel, nav_html='', canonical='', extra_head=''):
    up = '../' * rel
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{AUTHOR}">
<link rel="canonical" href="{BASE_URL}/{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="article">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}style.css">
{extra_head}
</head>
<body>
<header class="top">
  <a class="brand" href="{up}index.html"><span class="logo">{{ }}</span> {SITE}</a>
  <details class="courses"><summary>Courses</summary><nav aria-label="Courses">{''.join(f'<a href="{up}{t}/index.html">{n}</a>' for t, n, _ in TRACKS)}</nav></details>
  <button class="menu" type="button" aria-label="Open lesson menu" aria-expanded="false">&#9776;</button>
</header>
<div class="layout{' with-nav' if nav_html else ''}">
{nav_html}
<main id="main">{body}</main>
</div>
<footer class="foot">Written by <b>{AUTHOR}</b>, for students learning to code. Free to use for learning.
<span class="sep">&middot;</span> Last updated {datetime.date.today():%d %B %Y}</footer>
<script src="{up}app.js"></script>
<script src="{up}comments.js"></script>
</body>
</html>'''


def build(check=False):
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(STATIC, DIST)
    all_outputs = {}
    sitemap = ['']
    tracks_data = []
    for tid, tname, tdesc in TRACKS:
        tdir = os.path.join(CONTENT, tid)
        files = sorted(f for f in os.listdir(tdir) if f.endswith('.md'))
        lessons = []
        for f in files:
            meta = parse(os.path.join(tdir, f))
            meta['slug'] = re.sub(r'^\d+-', '', f[:-3])
            meta['file'] = f
            lessons.append(meta)
        tracks_data.append((tid, tname, tdesc, lessons))
        os.makedirs(os.path.join(DIST, tid), exist_ok=True)
        side = (f'<aside class="side" aria-label="{tname} lessons"><p class="side-h">{tname} Tutorial</p><ol>'
                + ''.join(f'<li><a href="{L["slug"]}.html" data-slug="{tid}/{L["slug"]}">{esc(L["title"])}</a></li>'
                          for L in lessons) + '</ol></aside>')
        for i, L in enumerate(lessons):
            ctx = {'n': 0, 'outputs': []}
            body = render_body(L['body_md'], ctx)
            all_outputs[f'{tid}/{L["file"]}'] = ctx['outputs']
            prev_a = (f'<a class="btn ghost" href="{lessons[i - 1]["slug"]}.html">&lsaquo; {esc(lessons[i - 1]["title"])}</a>'
                      if i else f'<a class="btn ghost" href="index.html">&lsaquo; {tname} home</a>')
            next_a = (f'<a class="btn" href="{lessons[i + 1]["slug"]}.html">{esc(lessons[i + 1]["title"])} &rsaquo;</a>'
                      if i + 1 < len(lessons) else '<a class="btn" href="../index.html">All courses &rsaquo;</a>')
            pager = f'<nav class="pager" aria-label="Lesson navigation">{prev_a}{next_a}</nav>'
            art = (f'<article class="lesson" data-slug="{tid}/{L["slug"]}">'
                   f'<p class="crumb"><a href="index.html">{tname}</a> &rsaquo; Lesson {i + 1} of {len(lessons)}</p>'
                   f'<h1>{esc(L["title"])}</h1><p class="lede">{esc(L["summary"])}</p>{pager}{body}'
                   f'{quiz_html(L.get("quiz"))}'
                   f'<label class="done-box"><input type="checkbox" class="mark-done"> I have finished this lesson</label>'
                   f'{pager}</article>{comments_html(tid + "/" + L["slug"])}')
            open(os.path.join(DIST, tid, f'{L["slug"]}.html'), 'w').write(
                page(f'{L["title"]} | {tname} Tutorial | {SITE}', L['summary'], art, 1, side,
                     f'{tid}/{L["slug"]}.html'))
            sitemap.append(f'{tid}/{L["slug"]}.html')
        # track index
        cards = ''.join(
            f'<li><a href="{L["slug"]}.html" data-slug="{tid}/{L["slug"]}"><span class="num">{i + 1:02d}</span>'
            f'<span><b>{esc(L["title"])}</b><small>{esc(L["summary"])}</small></span></a></li>'
            for i, L in enumerate(lessons))
        tbody = (f'<section class="track-hero"><p class="crumb"><a href="../index.html">Courses</a> &rsaquo; {tname}</p>'
                 f'<h1>{tname} Tutorial</h1><p class="lede">{tdesc}</p>'
                 f'<p class="progress-line" data-track="{tid}" data-total="{len(lessons)}"></p>'
                 f'<a class="btn" href="{lessons[0]["slug"]}.html">Start lesson 1 &rsaquo;</a></section>'
                 f'<ol class="lesson-list">{cards}</ol>')
        open(os.path.join(DIST, tid, 'index.html'), 'w').write(
            page(f'{tname} Tutorial for Beginners | {SITE}', tdesc, tbody, 1, side, f'{tid}/index.html'))
        sitemap.append(f'{tid}/index.html')
    # home
    tcards = ''.join(
        f'<a class="track-card {tid}" href="{tid}/index.html"><span class="badge">{BADGE.get(tid, tid.upper())}</span>'
        f'<h2>{tname}</h2><p>{tdesc}</p><p class="meta">{len(ls)} lessons &middot; quizzes &middot; {"real compiler output" if tid == "cs" else "live code editor"}</p>'
        f'<p class="progress-line" data-track="{tid}" data-total="{len(ls)}"></p><span class="btn">Start learning &rsaquo;</span></a>'
        for tid, tname, tdesc, ls in tracks_data)
    home = f'''<section class="hero">
<h1>Learn to code, one small step at a time.</h1>
<p class="lede">Free, beginner-friendly lessons in {COURSE_NAMES}, with real examples and quizzes. Most examples run right here in your browser. No installation needed.</p>
</section>
<div class="track-grid">{tcards}</div>
<section class="how">
<div><h3>Read</h3><p>Short lessons in plain English, each focused on one idea.</p></div>
<div><h3>Try</h3><p>Most examples have a <b>Try it yourself</b> button. Change the code and run it.</p></div>
<div><h3>Check</h3><p>A quick quiz at the end of each lesson shows what stuck.</p></div>
<div><h3>Build</h3><p>Each course ends with a real project you can keep improving.</p></div>
</section>'''
    open(os.path.join(DIST, 'index.html'), 'w').write(
        page(f'{SITE}: Free Coding Tutorials for Students', f'Free, beginner-friendly {COURSE_NAMES} tutorials with live code examples and quizzes, by Seyi Musibau.', home, 0, '', ''))
    today = f'{datetime.date.today():%Y-%m-%d}'
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{BASE_URL}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in sitemap)
        + '</urlset>\n')
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n')
    # the API only accepts comments for lessons that exist
    json.dump([u[:-5] for u in sitemap if u and not u.endswith('/index.html')],
              open(os.path.join(ROOT, 'api', '_lib', 'pages.json'), 'w'), indent=0)
    # snapshot of every example's output, so --check catches drift
    snap = os.path.join(ROOT, 'outputs.json')
    if check and os.path.exists(snap):
        old = json.load(open(snap))
        if old != all_outputs:
            changed = [k for k in set(old) | set(all_outputs) if old.get(k) != all_outputs.get(k)]
            raise SystemExit(f'Example output changed in: {", ".join(sorted(changed))}')
    json.dump(all_outputs, open(snap, 'w'), indent=1, sort_keys=True)
    n = sum(len(v) for v in all_outputs.values())
    print(f'built {sum(len(t[3]) for t in tracks_data)} lessons, {n} examples executed -> dist/')


if __name__ == '__main__':
    build(check='--check' in sys.argv)
