---
title: Selectors
summary: Choose exactly which elements to style, with classes, ids and combinations.
quiz:
  - q: How do you select every element with `class="price"`?
    options: ["`price { }`", "`.price { }`", "`#price { }`"]
    answer: 1
    why: A dot means class and a hash means id.
  - q: What does `nav a` select?
    options: ["Every link inside a nav", "Every nav and every link", "The first link on the page"]
    answer: 0
    why: A space means "somewhere inside".
  - q: "`p { color: blue }` and `.note { color: red }` both match a paragraph. Which wins?"
    options: ["p, because it comes first", "Neither", ".note, because a class is more specific"]
    answer: 2
    why: A class is more specific than a tag name, so it wins wherever it is written.
---

## By tag, class and id

```html run
<style>
  p { color: #3d4a66; }
  .important { color: crimson; font-weight: bold; }
  #total { font-size: 24px; }
</style>
<p>A normal paragraph.</p>
<p class="important">This one has a class.</p>
<p id="total">Total: ₦4,500</p>
```

| Selector | Chooses |
|---|---|
| `p` | every `<p>` |
| `.important` | everything with `class="important"` |
| `#total` | the one element with `id="total"` |

Use classes for almost everything. You can use a class many times, but an id only once on a page.

## More than one class

```html run
<style>
  .card { border: 1px solid #ccc; padding: 12px; margin-bottom: 8px; }
  .sale { background: #fff6e0; border-color: #e8a317; }
</style>
<div class="card">Pen pack</div>
<div class="card sale">Backpack (on sale)</div>
```

The second box gets both styles. Separate class names with a space.

## Combine selectors

```html run
<style>
  h2, h3 { color: #0f7f82; }
  nav a { margin-right: 12px; }
  li:first-child { font-weight: bold; }
  li:nth-child(even) { background: #eef1f6; }
</style>
<nav><a href="#a">Home</a><a href="#b">Courses</a></nav>
<h2>Top students</h2>
<ul><li>Ada</li><li>Bayo</li><li>Chika</li><li>Dayo</li></ul>
```

- `h2, h3` means h2 **and** h3
- `nav a` means links **inside** a nav
- `:nth-child(even)` picks every second item, which is handy for tables

## React to the person

```html run
<style>
  a:hover { color: crimson; }
  button:hover { background: #ffc94d; }
  button:focus-visible { outline: 3px solid #0f7f82; }
</style>
<p><a href="#x">Move your mouse over me</a></p>
<button>Or reach me with the Tab key</button>
```

**Remember:** Phones have no mouse, so never hide anything important behind `:hover`.

## When two rules disagree

1. The more **specific** selector wins: an id beats a class, and a class beats a tag.
2. If they are equal, the **last** one written wins.

```html run
<style>
  .note { color: green; }
  p { color: blue; }
</style>
<p class="note">I am green, even though the blue rule comes last.</p>
```

**Tip:** If you keep adding `!important` to win, your selectors are probably too complicated. Use simple classes instead.

## Practice

Make a list of five foods. Use a class to highlight your favourite, and give every second item a light background.
