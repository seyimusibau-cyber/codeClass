---
title: 'Flexbox'
summary: 'Line things up in a row or a column, and share the space between them.'
quiz:
  - q: 'Where do you write `display: flex`?'
    options: ["On each item", "On the parent that holds the items", "On the body only"]
    answer: 1
    why: 'The parent becomes the flex container and its children line up inside it.'
  - q: 'Which property spreads the items along a row?'
    options: ["`justify-content`", "`text-align`", "`font-size`"]
    answer: 0
    why: 'justify-content works along the row, and align-items works across it.'
  - q: 'What does `flex-wrap: wrap` do?'
    options: ["Wraps text in quotes", "Hides extra items", "Lets items move to a new line when there is no room"]
    answer: 2
    why: 'Without it, items squash together or overflow on small screens.'
---

Before flexbox, putting two boxes side by side was surprisingly hard. Now it takes one line.

```html run
<style>
  .row { display: flex; gap: 12px; }
  .row div { background: #e7f5f5; padding: 16px; }
</style>
<div class="row">
  <div>One</div><div>Two</div><div>Three</div>
</div>
```

`display: flex` goes on the **parent**. `gap` adds space between the items.

## Along the row: justify-content

```html run
<style>
  .row { display: flex; background: #eef1f6; margin-bottom: 8px; padding: 6px; }
  .row b { background: #0f7f82; color: white; padding: 8px 14px; }
  .start { justify-content: flex-start; }
  .center { justify-content: center; }
  .between { justify-content: space-between; }
</style>
<div class="row start"><b>1</b><b>2</b><b>3</b></div>
<div class="row center"><b>1</b><b>2</b><b>3</b></div>
<div class="row between"><b>1</b><b>2</b><b>3</b></div>
```

## Across the row: align-items

This is the famous "centre something in both directions" trick:

```html run
<style>
  .stage { display: flex; justify-content: center; align-items: center; height: 140px; background: #14213d; color: white; }
</style>
<div class="stage">Right in the middle</div>
```

## A real menu bar

```html run
<style>
  nav { display: flex; align-items: center; gap: 16px; padding: 12px; background: #14213d; font-family: sans-serif; }
  nav a { color: white; text-decoration: none; }
  nav .login { margin-left: auto; background: #e8a317; color: #14213d; padding: 6px 12px; border-radius: 8px; }
</style>
<nav><a href="#h"><strong>CodeClass</strong></a><a href="#c">Courses</a><a href="#l" class="login">Log in</a></nav>
```

`margin-left: auto` takes all the spare space, so it pushes "Log in" to the far end.

## Share the space

```html run
<style>
  .row { display: flex; gap: 10px; }
  .side { width: 110px; background: #fff6e0; padding: 12px; }
  .main { flex: 1; background: #e7f5f5; padding: 12px; }
</style>
<div class="row"><div class="side">Menu</div><div class="main">I take whatever is left.</div></div>
```

`flex: 1` means "grow to fill the rest". Two items with `flex: 1` share the space equally.

## Wrap onto new lines

```html run
<style>
  .cards { display: flex; flex-wrap: wrap; gap: 10px; }
  .cards div { flex: 1 1 140px; background: #eef1f6; padding: 16px; }
</style>
<div class="cards"><div>Python</div><div>Java</div><div>SQL</div><div>Git</div><div>React</div></div>
```

`flex: 1 1 140px` means: start at 140px, grow if there is room, shrink if there isn't.

**Remember:** `flex-direction: column` stacks the items instead. Then `justify-content` works up and down, and `align-items` works left and right.

## Practice

Build a menu bar with your name on the left and three links on the right.
