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
import sqlite3
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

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
    ('html', 'HTML', 'The structure of every web page: headings, links, images, tables and forms.'),
    ('css', 'CSS', 'Make web pages look good on every screen, with colours, spacing and layout.'),
    ('js', 'JavaScript', 'The language of the web, from your first line of code to working with real data.'),
    ('ts', 'TypeScript', 'JavaScript with types: catch mistakes before your users do.'),
    ('react', 'React', 'Build interactive websites from small, reusable pieces called components.'),
    ('node', 'Node.js', 'Use JavaScript outside the browser to build servers, APIs and tools.'),
    ('php', 'PHP', 'The server-side language behind WordPress, Laravel and much of the web.'),
    ('py', 'Python', 'The friendliest first language: readable code for automation, data and AI.'),
    ('cs', 'C# and .NET', "Microsoft's modern, typed language for apps, games, APIs and enterprise systems."),
    ('java', 'Java', 'A classic typed language for Android, banking and large business systems.'),
    ('c', 'C', 'A small, powerful language that shows you how computers really work.'),
    ('sql', 'SQL', 'Ask questions of a database and get exactly the answer you need.'),
    ('data', 'Data Analysis', 'Turn rows of raw data into clear answers and charts, with Python and pandas.'),
    ('git', 'Git and GitHub', 'Save every version of your work, undo mistakes and build with a team.'),
    ('linux', 'Linux Command Line', 'Control a computer by typing: files, searching, permissions and scripts.'),
]
GROUPS = [('Build for the web', ('html', 'css', 'js', 'ts', 'react', 'node')),
          ('Programming languages', ('py', 'php', 'cs', 'java', 'c')),
          ('Work with data', ('sql', 'data')),
          ('Tools every developer uses', ('git', 'linux'))]
# what the course card says instead of "live code editor", for courses that cannot run in a browser
NO_EDITOR = {'cs': 'real compiler output', 'java': 'real compiler output', 'c': 'real compiler output',
             'node': 'real program output', 'git': 'real terminal sessions', 'linux': 'real terminal sessions'}
BADGE = {'cs': 'C#', 'node': 'NODE', 'react': 'REACT'}
LABELS = {'js': 'JavaScript', 'ts': 'TypeScript', 'html': 'HTML', 'bash': 'Terminal',
          'py': 'Python', 'cs': 'C#', 'php': 'PHP', 'text': 'Text', 'css': 'CSS', 'sql': 'SQL', 'jsx': 'React',
          'node': 'Node.js', 'c': 'C', 'java': 'Java', 'json': 'JSON'}
BROWSER_RUN = ('js', 'ts', 'html', 'py', 'php', 'sql', 'jsx')   # languages with a live "Try it" editor

FENCE = re.compile(r'^```([\w-]+)?(?:[ \t]+(run|error|data|session))?[ \t]*\n(.*?)^```[ \t]*$', re.S | re.M)
FMT = HtmlFormatter(nowrap=True)


def esc(s):
    return html.escape(s, quote=True)


def hl(code, lang):
    try:
        lexer = get_lexer_by_name({'ts': 'typescript', 'js': 'javascript', 'bash': 'bash', 'py': 'python',
                                   'cs': 'csharp', 'php': 'php', 'html': 'html', 'text': 'text', 'css': 'css',
                                   'sql': 'sql', 'jsx': 'jsx', 'node': 'javascript', 'c': 'c', 'java': 'java', 'json': 'json'}.get(lang, lang))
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


def sql_table(cols, rows):
    """The same plain-text table that static/app.js prints in the browser."""
    def cell(v):
        return 'NULL' if v is None else str(int(v)) if isinstance(v, float) and v == int(v) else str(v)
    body = [[cell(v) for v in row] for row in rows]
    num = [bool(rows) and all(isinstance(row[i], (int, float)) or row[i] is None for row in rows) for i in range(len(cols))]
    width = [max([len(c)] + [len(b[i]) for b in body]) for i, c in enumerate(cols)]
    line = lambda vals: '  '.join(v.rjust(w) if n else v.ljust(w) for v, w, n in zip(vals, width, num)).rstrip()
    out = [line(cols), '  '.join('-' * w for w in width)] + [line(b) for b in body]
    return '\n'.join(out + ([] if rows else ['(no rows)']))


def sql_parts(code):
    parts, cur = [], ''
    for ch in code:
        cur += ch
        if ch == ';' and sqlite3.complete_statement(cur):
            parts.append(cur)
            cur = ''
    if re.sub(r'--.*', '', cur).strip():
        raise RuntimeError(f'SQL statement without a semicolon:\n{cur}')
    return parts


def run_sql(code):
    con = sqlite3.connect(':memory:', isolation_level=None)
    con.executescript(open(os.path.join(STATIC, 'data', 'school.sql')).read())
    out = []
    for part in sql_parts(code):
        cur = con.execute(part)
        word = re.sub(r'--.*', '', part).split()[0].upper()
        if cur.description:
            out.append(sql_table([c[0] for c in cur.description], cur.fetchall()))
        elif word in ('INSERT', 'UPDATE', 'DELETE'):
            out.append(f'{cur.rowcount} row{"" if cur.rowcount == 1 else "s"} changed')
        else:
            out.append('Done')
    return '\n\n'.join(out)


def sql_error(code):
    try:
        run_sql(code)
    except sqlite3.Error as e:
        return f'Error: {e}'
    raise RuntimeError(f'"sql error" example ran cleanly:\n{code}')


def stdin_for(code):
    """A first line such as `// input: 5 7` is typed into the program for the reader."""
    m = re.search(r'^// input: (.*)$', code, re.M)
    return m.group(1).replace('|', '\n') + '\n' if m else ''


def link_modules(d):
    os.symlink(os.path.join(ROOT, 'node_modules'), os.path.join(d, 'node_modules'))


def run_node(code):
    with tempfile.TemporaryDirectory() as d:
        link_modules(d)
        open(os.path.join(d, 'app.mjs'), 'w').write(code)
        r = subprocess.run(['node', 'app.mjs'], capture_output=True, text=True, timeout=20, cwd=d, input=stdin_for(code))
        if r.returncode != 0:
            raise RuntimeError(f'Node example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return (r.stdout + r.stderr).rstrip().replace(os.path.realpath(d), '/home/ada/project')


JSX_RUN = """import ts from 'typescript'; import fs from 'node:fs';
const src = fs.readFileSync('ex.jsx', 'utf8') + "\\nimport { renderToStaticMarkup as __r } from 'react-dom/server';\\nprocess.stdout.write(__r(<App />));\\n";
const o = ts.transpileModule(src, { fileName: 'ex.tsx', reportDiagnostics: true, compilerOptions: { target: 99, module: 99, jsx: 4 } });
if (o.diagnostics.length) { console.error(o.diagnostics.map((d) => ts.flattenDiagnosticMessageText(d.messageText, ' ')).join('\\n')); process.exit(1); }
fs.writeFileSync('out.mjs', o.outputText); await import('./out.mjs');
"""


def run_jsx(code):
    """-> the HTML the component first renders to (checked with React itself)"""
    with tempfile.TemporaryDirectory() as d:
        link_modules(d)
        open(os.path.join(d, 'ex.jsx'), 'w').write(code)
        open(os.path.join(d, 'run.mjs'), 'w').write(JSX_RUN)
        r = subprocess.run(['node', 'run.mjs'], capture_output=True, text=True, timeout=30, cwd=d)
        if r.returncode != 0 or r.stderr.strip():
            raise RuntimeError(f'React example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return r.stdout


def run_c(code, expect_error=False):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'ex.c'), 'w').write(code)
        c = subprocess.run(['clang', '-std=c17', '-Wall', '-Wextra', '-Werror', '-Wno-error=unused', '-fno-color-diagnostics',
                            '-fsanitize=address,undefined', 'ex.c', '-o', 'ex', '-lm'], capture_output=True, text=True, timeout=60, cwd=d)
        if expect_error:
            lines = [f'Line {a}: error: {b}' for a, b in re.findall(r'^ex\.c:(\d+):\d+: error: (.*?)(?: \[-W.*\])?$', c.stderr, re.M)]
            if not lines:
                raise RuntimeError(f'"c error" example compiled cleanly:\n{code}\n{c.stderr}')
            return '\n'.join(lines)
        if c.returncode != 0 or 'warning' in c.stderr:
            raise RuntimeError(f'C example failed to compile:\n{code}\n---\n{c.stderr}')
        r = subprocess.run(['./ex'], capture_output=True, text=True, timeout=20, cwd=d, input=stdin_for(code))
        if r.returncode != 0 or r.stderr:
            raise RuntimeError(f'C example crashed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return r.stdout.rstrip()


def c_error(code):
    return run_c(code, True)


JAVA = os.path.join(ROOT, '.tools', 'jdk', 'Contents', 'Home', 'bin', 'java')


def run_java(code, expect_error=False):
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'Main.java'), 'w').write(code)
        r = subprocess.run([JAVA, '-Xlint:all', 'Main.java'] if False else [JAVA, 'Main.java'], capture_output=True, text=True,
                           timeout=60, cwd=d, input=stdin_for(code))
        if expect_error:
            if r.returncode == 0:
                raise RuntimeError(f'"java error" example ran cleanly:\n{code}')
            lines = [f'Line {a}: error: {b}' for a, b in re.findall(r'^Main\.java:(\d+): error: (.*)$', r.stderr, re.M)]
            if not lines:      # it compiled, then stopped with an exception
                m = re.search(r'^(Exception in thread.*)$', r.stderr, re.M)
                at = re.search(r'\(Main\.java:(\d+)\)', r.stderr)
                lines = [(r.stdout.rstrip() + '\n' if r.stdout.strip() else '') + m.group(1), f'    at line {at.group(1)}']
            return '\n'.join(lines)
        if r.returncode != 0 or r.stderr:
            raise RuntimeError(f'Java example failed:\n{code}\n---\n{r.stdout}{r.stderr}')
        return r.stdout.rstrip()


def java_error(code):
    return run_java(code, True)


# Terminal sessions run for real in an empty home folder. The small wrappers make the Mac's tools print like Linux's.
SESSION_HEAD = r"""wc() { command wc "$@" | sed 's/^ *//'; }
uniq() { if [[ "$1" == -c* ]]; then command uniq "$@" | awk '{ n=$1; sub(/^ *[0-9]+ /, ""); printf "%7d %s\n", n, $0 }'; else command uniq "$@"; fi; }
ls() { command ls "$@" | sed -E 's/^([-dl][-rwx]{9})[@+]/\1/; s/^([-dl][-rwx]{9}) +([0-9])/\1 \2/'; }
export -f wc uniq ls
"""
HEREDOC = re.compile(r"<<\s*'?(\w+)'?")


def run_session(code):
    """Runs the commands one by one in a single shell. Lines above a %% line are hidden setup. -> JSON [[command, output]]"""
    setup, _, shown = code.rpartition('\n%%\n') if '\n%%\n' in code else ('', '', code)
    cmds, cur = [], ''
    for ln in shown.split('\n'):
        cur = f'{cur}\n{ln}' if cur else ln
        if not cur.strip():
            cur = ''
            continue
        doc = HEREDOC.search(cur.split('\n')[0])
        if doc and cur.split('\n')[-1] != doc.group(1):
            continue                                          # still inside << END ... END
        chk = subprocess.run(['/bin/bash', '-n', '-c', cur], capture_output=True, text=True)
        if chk.returncode == 0 and not cur.endswith('\\'):
            cmds.append(cur)
            cur = ''
    if cur:
        raise RuntimeError(f'unfinished command: {cur}')
    mark = '@@CMD@@'
    with tempfile.TemporaryDirectory() as d:
        home = os.path.join(os.path.realpath(d), 'ada')
        os.mkdir(home)
        script = SESSION_HEAD + f'export HOME={home}; cd\n' + 'git config --global init.defaultBranch main; git config --global user.name "Ada Obi"; git config --global user.email ada@example.com; git config --global advice.detachedHead false; git config --global core.pager cat\n'
        t = 1767258000                                            # every command is one minute after the last
        stamp = lambda n: f'export GIT_AUTHOR_DATE="{t + 60 * n} +0100" GIT_COMMITTER_DATE="{t + 60 * n} +0100"\n'
        for n, ln in enumerate([setup] if setup and '<<' in setup else [x for x in setup.split('\n') if x]):
            script += stamp(n) + ln + '\n'
        script = script + 'exec 2>&1\n'
        for n, c in enumerate(cmds):
            script += f'__s=$?; printf "%s\\n" "{mark}"; ' + stamp(500 + n) + '(exit $__s)\n' + c + '\n'
        f = os.path.join(d, 's.sh')
        open(f, 'w').write(script)
        env = {'PATH': '/usr/bin:/bin:/usr/sbin:/sbin', 'LANG': 'en_US.UTF-8', 'LC_COLLATE': 'C', 'TZ': 'Africa/Lagos', 'TERM': 'dumb', 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_EDITOR': 'true'}
        r = subprocess.run(['/bin/bash', f], capture_output=True, text=True, timeout=60, env=env, cwd=home)
        if r.stderr and 'fatal' in r.stderr:
            raise RuntimeError(f'session setup failed:\n{code}\n{r.stderr}')
        outs = r.stdout.split(mark + '\n')[1:]
        if len(outs) != len(cmds):
            raise RuntimeError(f'session stopped early:\n{code}\n{r.stdout}\n{r.stderr}')
        import getpass
        me = getpass.getuser()
        fix = lambda o: re.sub(r'bash: line \d+: ', 'bash: ', re.sub(rf'\b{me} +staff\b', 'ada ada', o.replace(home, '/home/ada').replace(f'{f}: ', 'bash: '))).replace(me, 'ada').rstrip()
        return json.dumps([[c, fix(o)] for c, o in zip(cmds, outs)])


VOID = {'area', 'base', 'br', 'col', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


def check_html(code):
    """Every tag in an HTML example must be closed in the right order."""
    stack = []

    class P(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag not in VOID:
                stack.append(tag)

        def handle_endtag(self, tag):
            if not stack or stack.pop() != tag:
                raise RuntimeError(f'</{tag}> does not match in:\n{code}')
    P().feed(code)
    if stack:
        raise RuntimeError(f'not closed: {stack} in:\n{code}')


PREVIEW_CSS = '<style>body{font-family:system-ui,sans-serif;line-height:1.5;margin:14px;color:#14213d}</style>'
PREVIEW_JS = ('<script>(()=>{const s=()=>parent.postMessage({__cch:Math.ceil(document.documentElement.getBoundingClientRect().height)},"*");'
              'addEventListener("load",s);new ResizeObserver(s).observe(document.documentElement);})()</script>')


def preview(code, title):
    base = '' if '<style' in code or '<link' in code else PREVIEW_CSS
    doc = code if code.lstrip().lower().startswith('<!doctype') else '<!doctype html>' + base + code
    return (f'<div class="output preview"><div class="out-label">Result</div>'
            f'<iframe class="pv" sandbox="allow-scripts" loading="lazy" title="{title}" srcdoc="{esc(doc + PREVIEW_JS)}"></iframe></div>')


RUNNERS = {('sql', 'run'): run_sql, ('sql', 'error'): sql_error, ('node', 'run'): run_node, ('c', 'run'): run_c,
           ('c', 'error'): c_error, ('java', 'run'): run_java, ('java', 'error'): java_error,
           ('js', 'run'): run_js, ('ts', 'run'): run_ts, ('ts', 'error'): ts_errors,
           ('py', 'run'): run_py, ('py', 'error'): py_error, ('cs', 'run'): run_cs,
           ('cs', 'error'): cs_errors, ('php', 'run'): run_php}
ERROR_LABEL = {'ts': 'TypeScript says', 'cs': 'The C# compiler says', 'py': 'Python says', 'sql': 'SQLite says',
               'c': 'The C compiler says', 'java': 'Java says'}


RUN_WITH = {'cs': 'dotnet run', 'node': 'node app.mjs', 'java': 'java Main.java', 'c': 'gcc main.c -o main && ./main'}
_sql = os.path.join(STATIC, 'data', 'school.sql')
SQL_KEY = hashlib.sha256(open(_sql, 'rb').read()).hexdigest()[:12] if os.path.exists(_sql) else ''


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
    if mode == 'session':
        steps = json.loads(cached('session', code, run_session))
        ctx['outputs'].append('\n'.join(f'$ {c}\n{o}' for c, o in steps))
        body = ''
        for c, o in steps:
            lines = esc(c).split('\n')
            body += f'<span class="cmd"><i>$ </i>{lines[0]}' + ''.join(f'\n<i>&gt; </i>{x}' for x in lines[1:]) + '</span>\n' + (f'{esc(o)}\n' if o else '')
        return (f'<figure class="example" id="{bid}">{head}</div><pre class="code term"><code>{body.rstrip()}</code></pre></figure>')
    if lang == 'html' and mode == 'run':
        check_html(code)
        out_html = preview(code, f'Result of example {ctx["n"]}')
    if lang == 'jsx' and mode == 'run':
        res = cached('jsx-run', code, run_jsx)
        ctx['outputs'].append(res)
        out_html = preview(res, f'Result of example {ctx["n"]}')
    fn = RUNNERS.get((lang, mode))
    if mode and lang not in ('html', 'jsx') and mode != 'data' and not fn:
        raise RuntimeError(f'unknown fence "{lang} {mode}"')
    if fn:
        out = cached(f'{lang}-{mode}' + (f'-{SQL_KEY}' if lang == 'sql' else ''), code, fn)
        ctx['outputs'].append(out)
        if mode == 'error':
            out_html = f'<div class="output error"><div class="out-label">{ERROR_LABEL[lang]}</div><pre>{esc(out)}</pre></div>'
        else:
            out_html = f'<div class="output"><div class="out-label">Output</div><pre>{esc(out) or "(no output)"}</pre></div>'
    if mode == 'run' and lang in RUN_WITH:
        head += f'<span class="run-note">Run it with <code>{RUN_WITH[lang]}</code></span>'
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


def comments_html(page_id, title="Questions and comments", empty="No comments yet. Ask the first question!"):
    """The comment box. static/comments.js fills it in from /api/comments."""
    return f'''<section class="comments" data-page="{page_id}" data-author="{AUTHOR}" data-empty="{empty}" aria-labelledby="c-h">
<h2 id="c-h">{title}</h2>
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
        if not os.path.isdir(tdir):
            raise SystemExit(f'content/{tid} is missing')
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
    def card(tid, tname, tdesc, ls):
        return (f'<a class="track-card {tid}" href="{tid}/index.html"><span class="badge">{BADGE.get(tid, tid.upper())}</span>'
                f'<h3>{tname}</h3><p>{tdesc}</p><p class="meta">{len(ls)} lessons &middot; quizzes &middot; {NO_EDITOR.get(tid, "live code editor")}</p>'
                f'<p class="progress-line" data-track="{tid}" data-total="{len(ls)}"></p><span class="btn">Start learning &rsaquo;</span></a>')
    by_id = {t[0]: t for t in tracks_data}
    tcards = ''.join(f'<h2 class="group-h">{g}</h2><div class="track-grid">{"".join(card(*by_id[t]) for t in ids if t in by_id)}</div>'
                     for g, ids in GROUPS)
    home = f'''<section class="hero">
<h1>Learn to code, one small step at a time.</h1>
<p class="lede">Free, beginner-friendly lessons in web development, programming, data and developer tools, with real examples and quizzes. Most examples run right here in your browser. No installation needed.</p>
</section>
{tcards}
<section class="how">
<div><h3>Read</h3><p>Short lessons in plain English, each focused on one idea.</p></div>
<div><h3>Try</h3><p>Most examples have a <b>Try it yourself</b> button. Change the code and run it.</p></div>
<div><h3>Check</h3><p>A quick quiz at the end of each lesson shows what stuck.</p></div>
<div><h3>Build</h3><p>Each course ends with a real project you can keep improving.</p></div>
</section>
{comments_html("home", "What do you think of CodeClass?", "No comments yet. Be the first to say hello!")}'''
    open(os.path.join(DIST, 'index.html'), 'w').write(
        page(f'{SITE}: Free Coding Tutorials for Students', 'Free, beginner-friendly tutorials in HTML, CSS, JavaScript, React, Python, SQL, Git and more, with live code examples and quizzes, by Seyi Musibau.', home, 0, '', ''))
    today = f'{datetime.date.today():%Y-%m-%d}'
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{BASE_URL}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in sitemap)
        + '</urlset>\n')
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n')
    # the API only accepts comments for the home page and lessons that exist
    json.dump(['home'] + [u[:-5] for u in sitemap if u and not u.endswith('/index.html')],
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
