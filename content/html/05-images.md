---
title: Images
summary: Add pictures that load quickly and make sense to everyone.
quiz:
  - q: What is the `alt` text for?
    options: ["A caption under the picture", "Describing the picture for people who cannot see it", "The size of the picture"]
    answer: 1
    why: Screen readers say it aloud, and browsers show it if the picture does not load.
  - q: Which format suits a photo?
    options: ["JPG or WebP", "SVG", "TXT"]
    answer: 0
    why: JPG and WebP keep photos small. SVG is for drawings and logos.
  - q: Why give `width` and `height`?
    options: ["The picture will not show without them", "They change the file size", "The page does not jump while the picture loads"]
    answer: 2
    why: The browser can keep the right amount of space ready.
---

```html run
<img src="/img/lagos.svg" alt="Drawing of tall buildings beside the water at sunrise" width="300" height="180">
```

`<img>` has no closing tag. It needs two attributes:

- `src` (source) is where the picture is
- `alt` (alternative text) describes it in words

## What if the picture is missing?

```html run
<img src="/img/not-here.png" alt="Students working in the computer lab" width="300" height="60">
```

The `alt` text appears instead, so people still know what they are missing.

**Tip:** Write what matters in the picture, as you would say it on the phone. If a picture is only decoration, use `alt=""` so screen readers skip it.

## Add a caption

```html run
<figure>
  <img src="/img/lagos.svg" alt="Drawing of tall buildings beside the water at sunrise" width="300" height="180">
  <figcaption>Lagos in the morning</figcaption>
</figure>
```

## A picture as a link

```html run
<a href="https://en.wikipedia.org/wiki/Lagos">
  <img src="/img/lagos.svg" alt="Read about Lagos" width="150" height="90">
</a>
```

When a picture is a link, the `alt` text should say where the link goes.

## Choose the right format

| Format | Good for |
|---|---|
| JPG, WebP | Photos |
| PNG | Screenshots, and pictures with a see-through background |
| SVG | Logos, icons and drawings. Sharp at any size |

A photo straight from a phone can be 5 MB, which is slow and costs visitors data. Make it smaller before you upload it. For most pages, 1,200 pixels wide is plenty.

```html
<img src="lab.webp" alt="The computer lab" width="1200" height="800" loading="lazy">
```

`loading="lazy"` waits to download the picture until the reader scrolls near it.

**Watch out:** Only use pictures you made, or that you have permission to use.

## Practice

Add a picture with a caption to your page. Then change `src` to a wrong name and check that your `alt` text still makes sense.
