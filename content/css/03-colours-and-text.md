---
title: Colours and Text
summary: Pick colours people can read, and make your text comfortable for the eyes.
quiz:
  - q: What does `#ff0000` mean?
    options: ["Full red, no green, no blue", "Black", "A link to part of the page"]
    answer: 0
    why: The six digits are red, green and blue, with two digits each.
  - q: Why use `rem` for text sizes?
    options: ["It is always 10 pixels", "It follows the size the reader chose in their browser", "It only works on phones"]
    answer: 1
    why: 1rem is the reader's normal text size, so people who need bigger text get it.
  - q: Light grey text on white is a problem because...
    options: ["it uses more battery", "grey is not a web colour", "many people cannot read it"]
    answer: 2
    why: Text needs strong contrast with its background.
---

## Writing a colour

```html run
<style>
  .a { color: tomato; }
  .b { color: #0f7f82; }
  .c { color: rgb(122 63 209); }
  .d { background: rgb(232 163 23 / 30%); }
</style>
<p class="a">A name</p>
<p class="b">A hex code</p>
<p class="c">Red, green and blue, each from 0 to 255</p>
<p class="d">The same, but 30% solid</p>
```

Most designers use hex codes. You do not need to work them out: search for "colour picker" and copy the code.

## Keep it readable

```html run
<style>
  p { padding: 10px; }
  .bad { color: #c9c9c9; background: white; }
  .good { color: #14213d; background: white; }
</style>
<p class="bad">Can you read this easily?</p>
<p class="good">This is much better.</p>
```

Aim for a **contrast ratio** of at least 4.5 to 1 for normal text. Your browser's Inspect tool shows the number when you click a colour. Also, never use colour **alone** to say something, because some people cannot tell red from green. Add a word or an icon.

## Fonts

```html run
<style>
  .sans { font-family: system-ui, Arial, sans-serif; }
  .serif { font-family: Georgia, "Times New Roman", serif; }
  .mono { font-family: Consolas, Menlo, monospace; }
</style>
<p class="sans">Sans-serif: clean, good for screens.</p>
<p class="serif">Serif: small feet on the letters.</p>
<p class="mono">Monospace: every letter has the same width.</p>
```

The list is in order of choice. If the first font is missing, the browser tries the next, so always end with `sans-serif`, `serif` or `monospace`.

## Size, weight and space

```html run
<style>
  body { font-family: system-ui, sans-serif; }
  h1 { font-size: 2rem; font-weight: 800; line-height: 1.1; }
  p { font-size: 1.1rem; line-height: 1.6; max-width: 45ch; }
  .label { text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.8rem; }
</style>
<p class="label">News</p>
<h1>Our students won the maths prize</h1>
<p>Four students from our school won first place on Saturday. They practised every evening for two months, and the whole school is proud of them.</p>
```

| Setting | A good start |
|---|---|
| `font-size` | `1rem` or more for reading (usually 16px) |
| `line-height` | about `1.6` for paragraphs, less for headings |
| `max-width` | `60ch` to `75ch`, so lines are not too long |

`1rem` is the reader's own normal text size. `1ch` is about the width of one character.

## Practice

Style a short article with a heading, a small label above it and two paragraphs. Check the contrast of your text.
