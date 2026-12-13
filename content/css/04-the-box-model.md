---
title: 'The Box Model'
summary: 'Every element is a box. Learn padding, border and margin, and most layout puzzles disappear.'
quiz:
  - q: 'Where is padding?'
    options: ["Outside the border", "Between the content and the border", "Between two boxes"]
    answer: 1
    why: 'Padding is inside the box. Margin is outside it.'
  - q: 'With `box-sizing: border-box` and `width: 200px`, how wide is the box?'
    options: ["200px, with the padding and border inside", "200px plus the padding and border", "It depends on the text"]
    answer: 0
    why: 'border-box makes the width mean the whole box, which is easier to plan.'
  - q: 'What does `margin: 0 auto` do to a block with a width?'
    options: ["Removes it", "Moves it to the right", "Centres it from left to right"]
    answer: 2
    why: 'The browser shares the spare space equally between the left and right.'
---

Every element on a page is a rectangle, even a round button. From the inside out, each box has four layers:

| Layer | What it is | Think of a framed photo |
|---|---|---|
| Content | The text or picture | The photo |
| Padding | Space inside the border | The white card around the photo |
| Border | The edge | The frame |
| Margin | Space outside the border | The gap to the next frame |

```html run
<style>
  .box {
    background: #e7f5f5;
    padding: 20px;
    border: 4px solid #0f7f82;
    margin: 30px;
  }
</style>
<div class="box">I have padding, a border and a margin.</div>
<div class="box">So do I.</div>
```

Change each number and see what moves.

## One side at a time

```css
padding: 10px;                  /* all four sides */
padding: 10px 20px;             /* top and bottom, then left and right */
padding: 10px 20px 30px 40px;   /* top, right, bottom, left (clockwise) */
margin-top: 16px;               /* only the top */
```

## The width surprise

```html run
<style>
  div { width: 200px; padding: 20px; border: 5px solid #14213d; margin-bottom: 10px; background: #fff6e0; }
  .new { box-sizing: border-box; }
</style>
<div>Normal: really 250px wide</div>
<div class="new">border-box: exactly 200px wide</div>
```

By default, `width` is only the **content**, so padding and border are added on top: 200 + 20 + 20 + 5 + 5 = 250. Most developers put this at the top of every CSS file, so that the width means the whole box:

```css
* { box-sizing: border-box; }
```

## Centre a box

```html run
<style>
  .page { max-width: 300px; margin: 0 auto; background: #eef1f6; padding: 16px; }
</style>
<div class="page">I stay in the middle.</div>
```

Use `max-width`, not `width`. On a small phone the box can still shrink.

## Margins can overlap

When two blocks are stacked, their top and bottom margins **overlap** instead of adding up. With margins of 30px and 20px, the gap is 30px, not 50px. This often surprises beginners, but it keeps paragraphs evenly spaced.

## Round corners and shadows

```html run
<style>
  .card { max-width: 260px; margin: 16px auto; padding: 20px; background: white;
          border-radius: 12px; box-shadow: 0 8px 24px rgb(20 33 61 / 18%); font-family: sans-serif; }
</style>
<div class="card"><strong>Backpack</strong><br>₦14,500</div>
```

## Practice

Build a card for a book: title, author and price, with padding, round corners and a soft shadow. Centre it on the page.
