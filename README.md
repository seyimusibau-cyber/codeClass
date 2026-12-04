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
