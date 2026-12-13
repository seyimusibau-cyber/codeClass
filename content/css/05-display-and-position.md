---
title: Display and Position
summary: Why some elements share a line and others don't, and how to pin things in place.
quiz:
  - q: Why does changing the `width` of a `<span>` do nothing?
    options: ["span is an old tag", "Inline elements ignore width", "You must use pixels"]
    answer: 1
    why: Give it display inline-block, and it can have a width.
  - q: "An element has `position: absolute`. What is it placed against?"
    options: ["Its nearest parent that has a position", "Always the top of the screen", "The element before it"]
    answer: 0
    why: "That is why we put position: relative on the parent."
  - q: Which keeps a menu at the top while you scroll?
    options: ["`position: static`", "`display: block`", "`position: sticky; top: 0`"]
    answer: 2
    why: Sticky elements scroll normally until they reach the top, then stay.
---

## Block and inline

- **Block** elements start on a new line and fill the width: `<p>`, `<h1>`, `<div>`, `<ul>`
- **Inline** elements sit inside a line of text: `<a>`, `<strong>`, `<span>`

```html run
<style>
  div, span { background: #e7f5f5; border: 1px solid #0f7f82; padding: 4px; }
</style>
<div>I am a block.</div>
<div>Me too.</div>
<span>I am inline.</span> <span>So am I.</span>
```

You can change it with `display`:

```html run
<style>
  .tag { display: inline-block; width: 110px; padding: 8px; background: #14213d; color: white; text-align: center; border-radius: 99px; }
  .gone { display: none; }
</style>
<span class="tag">Python</span> <span class="tag">SQL</span> <span class="tag gone">Secret</span>
```

`inline-block` sits in the line **and** accepts a width. `none` removes the element completely.

**Watch out:** `display: none` hides things from the eye, but anyone can still see them in the page source. It is not a way to keep secrets.

## Position

```html run
<style>
  .card { position: relative; width: 220px; padding: 24px; background: #eef1f6; font-family: sans-serif; }
  .badge { position: absolute; top: 8px; right: 8px; background: crimson; color: white; padding: 2px 8px; border-radius: 6px; font-size: 13px; }
</style>
<div class="card">Calculator<span class="badge">New</span></div>
```

`absolute` lifts the badge out of the normal flow and puts it 8px from the top and right of the **nearest parent with a position**. That is why the card has `position: relative`.

| Value | What it does |
|---|---|
| `static` | Normal. The default |
| `relative` | Normal, and a starting point for things inside it |
| `absolute` | Placed inside the nearest positioned parent |
| `fixed` | Stays in one place on the screen, even when you scroll |
| `sticky` | Scrolls, then sticks when it reaches the edge |

## A menu that sticks

```html run
<style>
  .scroll { height: 150px; overflow: auto; border: 1px solid #ccc; font-family: sans-serif; }
  .menu { position: sticky; top: 0; background: #14213d; color: white; padding: 10px; }
  .scroll p { padding: 0 10px; }
</style>
<div class="scroll">
  <div class="menu">Menu</div>
  <p>Scroll inside this box.</p><p>The menu stays at the top.</p>
  <p>Keep going.</p><p>Still there.</p><p>That is sticky.</p>
</div>
```

## What is on top?

When positioned elements overlap, the one with the higher `z-index` is in front. Keep the numbers small, such as 1, 2 and 3.

**Tip:** Do not build whole pages with `absolute`. It breaks on other screen sizes. Use flexbox and grid, which come next.

## Practice

Make a product card with a "Sale" label in the top **left** corner.
