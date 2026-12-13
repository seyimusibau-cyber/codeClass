---
title: 'Responsive Design'
summary: 'Make one page work on a small phone, a tablet and a big screen.'
quiz:
  - q: 'What does "mobile first" mean?'
    options: ["Only supporting phones", "Writing the phone design first, then adding rules for bigger screens", "Making an app before a website"]
    answer: 1
    why: 'The simple design comes first, and bigger screens get extras.'
  - q: 'What does `@media (min-width: 700px)` do?'
    options: ["Uses these rules on screens 700px wide or more", "Makes the page 700px wide", "Uses these rules on phones only"]
    answer: 0
    why: 'min-width means this wide or wider.'
  - q: 'Which rule stops images spilling off a small screen?'
    options: ["`img { width: 800px; }`", "`img { display: none; }`", "`img { max-width: 100%; height: auto; }`"]
    answer: 2
    why: 'The image can shrink to fit, and it keeps its shape.'
---

More than half of web visits come from phones. A **responsive** page changes to fit the screen it is on.

## Start with the viewport line

Without this in the `<head>`, a phone pretends to be a wide desktop and makes everything tiny:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

## Let things be flexible

Many problems disappear if you avoid fixed widths:

```html run
<style>
  .fixed { width: 900px; background: #fbefed; padding: 10px; margin-bottom: 8px; }
  .flexible { max-width: 900px; background: #ebf6ef; padding: 10px; }
  .wrap { overflow: auto; }
</style>
<div class="wrap">
  <div class="fixed">I am always 900px wide, so small screens have to scroll sideways.</div>
  <div class="flexible">I am up to 900px wide, but I shrink to fit.</div>
</div>
```

Images need the same care:

```css
img { max-width: 100%; height: auto; }
```

## Media queries

A **media query** switches rules on when the screen is big enough:

```html run
<style>
  body { font-family: sans-serif; }
  .cards { display: grid; gap: 10px; }
  .cards div { background: #e7f5f5; padding: 20px; }
  @media (min-width: 500px) {
    .cards { grid-template-columns: 1fr 1fr; }
  }
  @media (min-width: 800px) {
    .cards { grid-template-columns: repeat(4, 1fr); }
  }
</style>
<div class="cards"><div>One</div><div>Two</div><div>Three</div><div>Four</div></div>
```

Make your browser window narrow, then wide. On a phone you get one column, then two, then four.

This is called **mobile first**: write the simple phone design with no media query, then add to it for bigger screens.

## Text that grows with the screen

```html run
<style>
  h1 { font-size: clamp(1.5rem, 6vw, 3.5rem); font-family: sans-serif; margin: 0; }
</style>
<h1>I grow with the screen</h1>
```

`clamp(smallest, ideal, largest)` sets limits. `6vw` is 6% of the screen's width.

## Make it easy for fingers

- Buttons and links should be about 44px tall, with space between them
- Text should be at least 16px, or iPhones zoom in when you tap a box
- Nothing important should need a mouse

## Respect what people chose

```css
@media (prefers-color-scheme: dark) {
  body { background: #0f1729; color: #e6edf7; }
}
```

This gives a dark page to people whose phone or computer is set to dark mode.

## Test it

In Chrome, right-click, choose **Inspect**, then click the small phone-and-tablet icon. Try 360px wide, which is the size of many phones. Then test on a real phone, because fingers find problems that a mouse does not.

## Practice

Take the page you built in the HTML course and make it comfortable at 360px, 768px and 1200px.
