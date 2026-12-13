# CodeClass

Free, beginner-friendly JavaScript and TypeScript tutorials in the style of a coding class: short lessons, runnable examples, a quiz per lesson and a project at the end of each course. Written by Seyi Musibau for student engagement.

- **JavaScript:** 15 lessons (introduction → variables → … → DOM → async → exam-quiz project)
- **TypeScript:** 9 lessons (basic types → interfaces → unions → generics → utility types → typed-quiz project)

## How it works

Lessons are Markdown files in `content/<track>/NN-slug.md` with a YAML header (`title`, `summary`, `quiz`). `build.py` turns them into a static site in `dist/`.

Code fences:

| Fence | What happens at build time |
|---|---|
| ` ```js run ` | executed with Node, real output shown under the code |
| ` ```ts run ` | type-checked with `tsc --strict`, then executed; output shown |
| ` ```ts error ` | compiled with `tsc --strict`; the real compiler errors are shown |
| ` ```html run ` | rendered live in the browser when the student presses Try it |
| plain ` ```js ` etc. | shown only |

Every output on the site comes from actually running the code, so examples cannot drift from what they claim. `outputs.json` snapshots them.

In the browser, every runnable example has a **Try it yourself** editor (sandboxed iframe; TypeScript is transpiled in-browser from the CDN). Quiz answers and "finished" lessons are saved in localStorage.

## Commands

```bash
npm install            # TypeScript 5.9.3 for the build
python3 build.py       # build dist/
python3 build.py --check   # fail if any output differs from outputs.json
python3 fix_yaml.py    # auto-quote lesson headers that break YAML (e.g. a line with ": " or "&&")
python3 -m http.server 8000 --directory dist   # preview
```

Needs Python 3 with `markdown`, `pyyaml`, `pygments`, plus Node.

## Deploy (Vercel)

Import the folder as a project. `vercel.json` sets the output directory to `dist`, so commit `dist/` after building (or set the build command to `npm install && python3 build.py`). Set `CODECLASS_URL` to the final domain before building so the sitemap uses it.

## Python, C# and PHP (added 4 Dec 2026)

- `content/py` (12 lessons), `content/cs` (12 lessons, C# and .NET incl. an ASP.NET Core minimal API lesson), `content/php` (11 lessons).
- Fences: `py run` / `py error`, `cs run` / `cs error`, `php run`. Every example is executed at build time with the real
  `python3`, `dotnet run file.cs` (.NET 10+) and `php`, so the build needs those three on PATH.
- Results are cached in `.cache/` (keyed by a hash of the code), so a rebuild only runs new or edited examples.
  A clean build of all C# examples takes about 90 seconds.
- In the browser: Python runs in Pyodide (in a Web Worker, 20-second loop guard), PHP in php-wasm (fresh
  interpreter per run). C# has no in-browser editor; its pages show the real compiler output instead.

## Comments (added 13 Dec 2026)

- Every lesson has a "Questions and comments" box. Students need no account. New comments wait until approved at `/admin.html`.
- `api/comments.js` (public) and `api/moderate.js` (password needed) run as Vercel functions; the data is in Neon Postgres. Tables are created on first use.
- Needs two settings in Vercel: `DATABASE_URL` (added by the Neon integration) and `ADMIN_PASSWORD` (12+ characters, set by hand). Redeploy after adding them.
- `npm run dev` previews the site with a throwaway in-memory database, so it never touches real comments.
- `build.py` writes `api/_lib/pages.json`, the list of lessons that accept comments. Commit it with `dist/`.

## Data Analysis (added 13 Dec 2026)

- `content/data` (12 lessons, pandas 3 and matplotlib). Fence: ` ```py data `. Examples can read the practice files in `static/data/`
  (an invented shop, made by `tools/make_data.py`), and every `plt.show()` becomes a picture in `dist/charts/`.
- Build setup, once: `python3 -m venv .venv && .venv/bin/pip install -r requirements-data.txt`. These versions match the ones the
  browser loads (Pyodide v314.0.8), so the page and "Try it yourself" print the same thing. Change both together.
- The header now has one "Courses" menu, so new courses in `TRACKS` appear there and on the home page by themselves.
