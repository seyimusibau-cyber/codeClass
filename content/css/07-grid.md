---
title: 'CSS Grid'
summary: 'Build rows and columns together, from photo galleries to whole pages.'
quiz:
  - q: 'What does `1fr` mean?'
    options: ["One frame", "One share of the free space", "One pixel"]
    answer: 1
    why: 'fr is a fraction of the space that is left.'
  - q: 'When is grid a better choice than flexbox?'
    options: ["When you need rows and columns to line up", "When you have one row of buttons", "Never"]
    answer: 0
    why: 'Flexbox works in one direction at a time. Grid works in two.'
  - q: 'What does `grid-column: span 2` do?'
    options: ["Makes two grids", "Hides two columns", "Makes the item two columns wide"]
    answer: 2
    why: 'The item spans two columns.'
---

Flexbox arranges things in **one** direction. Grid arranges **rows and columns** together.

```html run
<style>
  .grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; }
  .grid div { background: #e7f5f5; padding: 16px; }
</style>
<div class="grid">
  <div>1</div><div>2</div><div>3</div><div>4</div><div>5</div><div>6</div>
</div>
```

`1fr 1fr 1fr` makes three columns with one equal **share** each. `repeat(3, 1fr)` is a shorter way to write it.

## Mixed sizes

```html run
<style>
  .grid { display: grid; grid-template-columns: 120px 2fr 1fr; gap: 10px; }
  .grid div { background: #fff6e0; padding: 16px; }
</style>
<div class="grid"><div>120px</div><div>2 shares</div><div>1 share</div></div>
```

## Make an item bigger

```html run
<style>
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
  .grid div { background: #eef1f6; padding: 16px; }
  .grid .big { grid-column: span 2; background: #0f7f82; color: white; }
</style>
<div class="grid"><div class="big">Top story</div><div>News</div><div>Sport</div><div>Music</div><div>Events</div></div>
```

## The most useful line in this course

A gallery that fits **any** screen, with no extra work:

```html run
<style>
  .gallery { display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 10px; }
  .gallery div { background: #14213d; color: white; padding: 24px 12px; text-align: center; border-radius: 10px; }
</style>
<div class="gallery"><div>HTML</div><div>CSS</div><div>JavaScript</div><div>Python</div><div>SQL</div><div>Git</div></div>
```

Read it as: "Fit in as many columns as you can. Each one is at least 130px, and they share what is left."

## A whole page with named areas

```html run
<style>
  .page { display: grid; gap: 8px; grid-template-columns: 120px 1fr;
          grid-template-areas: "top top" "menu main" "foot foot"; font-family: sans-serif; }
  .page > * { background: #eef1f6; padding: 14px; }
  .page header { grid-area: top; } .page nav { grid-area: menu; }
  .page main { grid-area: main; min-height: 90px; } .page footer { grid-area: foot; }
</style>
<div class="page"><header>Header</header><nav>Menu</nav><main>Main content</main><footer>Footer</footer></div>
```

You draw the page with words. Each name is a box, and repeating a name makes it wider.

## Flexbox or grid?

| You want | Use |
|---|---|
| A row of buttons, or a menu bar | Flexbox |
| Items that wrap loosely | Flexbox |
| Cards lined up in rows and columns | Grid |
| The main layout of a page | Grid |

They work well together: a grid for the page, and flexbox inside the parts.

## Practice

Build a photo gallery with eight boxes where the first one is two columns wide.
