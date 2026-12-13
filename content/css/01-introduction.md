---
title: 'CSS Introduction'
summary: 'What CSS does, how a rule is built, and the three places you can write it.'
quiz:
  - q: 'In `h1 { color: green; }`, what is `h1`?'
    options: ["The property", "The selector", "The value"]
    answer: 1
    why: 'The selector chooses which elements the rule changes.'
  - q: 'What ends each line inside a rule?'
    options: ["A semicolon", "A comma", "A full stop"]
    answer: 0
    why: 'Without the semicolon, the browser joins it to the next line and ignores both.'
  - q: 'Why is a separate CSS file usually best?'
    options: ["It is the only way that works", "It makes the HTML longer", "One file can style every page of the site"]
    answer: 2
    why: 'Change the file once and every page that uses it changes.'
---

**CSS** (Cascading Style Sheets) controls how a web page **looks**: colours, sizes, spacing and layout. You should know basic HTML first. If you don't, start with our [HTML course](../html/index.html).

```html run
<style>
  body { font-family: sans-serif; }
  h1 { color: #0f7f82; }
  p { font-size: 18px; }
</style>
<h1>Hello, CSS!</h1>
<p>I have colour now.</p>
```

Press **Try it yourself** and change `#0f7f82` to `tomato`.

## The parts of a rule

```css
h1 {
  color: green;
  font-size: 40px;
}
```

- `h1` is the **selector**: which elements to change
- `color` is a **property**: what to change
- `green` is the **value**: what to change it to
- each line ends with a **semicolon** `;`

Read it aloud: "For every h1, make the colour green and the font size 40 pixels."

**Watch out:** CSS uses American spelling, so it is `color`, not `colour`. If you make a spelling mistake, CSS shows no error. It just ignores that line.

## Three places to write CSS

**1. In its own file** (best for real websites). One file can style every page:

```html
<link rel="stylesheet" href="style.css">
```

**2. In a `<style>` tag.** Good for small tests, and what we use in these lessons.

**3. On one element.** Quick, but hard to look after:

```html run
<p style="color: crimson;">Only this paragraph is red.</p>
```

## Comments

```css
/* Notes for yourself go here */
p { line-height: 1.6; }
```

## See the CSS on any website

Right-click something on a page and choose **Inspect**. Your browser shows every rule that touches it, and you can change the values to experiment. Nothing is saved, so you cannot break anything.

## Practice

Make a page with a heading and two paragraphs. Give the heading one colour and the paragraphs another, then change the size of the heading.
