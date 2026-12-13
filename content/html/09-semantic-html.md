---
title: Semantic HTML
summary: Use tags that say what each part of the page is, so people and search engines understand it.
quiz:
  - q: Which tag should hold the main content?
    options: ["`<div>`", "`<main>`", "`<section>`"]
    answer: 1
    why: A page has one main element, and screen readers can jump straight to it.
  - q: Something opens a menu when pressed. Which tag is right?
    options: ["`<button>`", "`<div>`", "`<a>`"]
    answer: 0
    why: Buttons do things and links go places. A button also works with the keyboard for free.
  - q: When is `<div>` a good choice?
    options: ["For every part of the page", "Never", "When you only need a box for styling and no other tag fits"]
    answer: 2
    why: div has no meaning, so use it when there is no better tag.
---

**Semantic** means "with meaning". These two pages can look the same, but the second one explains itself:

```html
<div class="top">...</div>
<div class="menu">...</div>
<div class="stuff">...</div>
```

```html
<header>...</header>
<nav>...</nav>
<main>...</main>
```

## The main parts of a page

```html run
<header>
  <h1>Sunrise School</h1>
  <nav><a href="#news">News</a> <a href="#visit">Visit us</a></nav>
</header>
<main>
  <article id="news">
    <h2>Our new computer lab</h2>
    <p>Posted on <time datetime="2026-01-12">12 January 2026</time></p>
    <p>Forty new computers arrived this week.</p>
  </article>
  <section id="visit">
    <h2>Visit us</h2>
    <p>We are open from Monday to Friday.</p>
  </section>
</main>
<footer><p>&copy; 2026 Sunrise School</p></footer>
```

| Tag | Use it for |
|---|---|
| `<header>` | The top of a page or an article |
| `<nav>` | The main links |
| `<main>` | The main content. Only one on each page |
| `<article>` | Something that makes sense on its own, like a news story |
| `<section>` | A part of the page with its own heading |
| `<aside>` | Extra information beside the main content |
| `<footer>` | The bottom: copyright, contact details |

## Why bother?

- **People using screen readers** can jump straight to the main content or the menu
- **Search engines** understand the page better
- **You** can read your own code next month

## Buttons do, links go

```html run
<button type="button" onclick="this.textContent = 'Saved!'">Save</button>
<a href="#top">Go to the top</a>
```

If it **does** something on this page, use a button. If it **goes** somewhere, use a link. Both work with the keyboard for free: press Tab to reach them and Enter to use them. A `<div>` does not.

## Hide and show with no JavaScript

```html run
<details>
  <summary>What time does school start?</summary>
  <p>At 8 am, from Monday to Friday.</p>
</details>
```

## div and span

Sometimes you just need a box for styling. `<div>` is a block on its own line and `<span>` is a piece inside a line. Neither has a meaning, so use them last.

## Practice

Take the page from your earlier practice and put its parts into `<header>`, `<main>` and `<footer>`.
