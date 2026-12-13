---
title: Links
summary: Connect pages together with links that tell people where they are going.
quiz:
  - q: What does `href` hold?
    options: ["The address the link goes to", "The colour of the link", "The words people click"]
    answer: 0
    why: href is the address. The words go between the tags.
  - q: Which link text is best?
    options: ["Click here", "Read more", "Download the 2026 timetable"]
    answer: 2
    why: Good link text makes sense on its own.
  - q: How do you link to the part of this page with `id="fees"`?
    options: ["`href=\"fees\"`", "`href=\"#fees\"`", "`href=\"id=fees\"`"]
    answer: 1
    why: A hash means "the element with this id".
---

Links are what make the web a *web*. The tag is `<a>`, short for anchor.

```html run
<p>Read about <a href="https://en.wikipedia.org/wiki/HTML">HTML on Wikipedia</a>.</p>
```

`href` is an **attribute**: extra information inside the opening tag. Attributes look like `name="value"`.

## Links to your own pages

For a page in the same folder, just write the file name:

```html
<a href="about.html">About us</a>
<a href="lessons/python.html">Python lessons</a>
<a href="../index.html">Back to the home page</a>
```

- `about.html` is in the **same** folder
- `lessons/python.html` is **inside** a folder called lessons
- `../` means go **up** one folder

## Jump to a part of the page

Give an element an `id`, then link to it with `#`:

```html run
<p><a href="#fees">Jump to fees</a></p>
<h2>Courses</h2>
<p>Python, web design and databases.</p>
<h2 id="fees">Fees</h2>
<p>From ₦12,000 a term.</p>
```

## Email and phone links

```html run
<p><a href="mailto:hello@example.com">Email the school</a></p>
<p><a href="tel:+2340000000000">Call the office</a></p>
```

On a phone, the second one opens the dialler.

## Open in a new tab

```html
<a href="https://example.com" target="_blank" rel="noopener">Our partner school (opens in a new tab)</a>
```

Use this rarely, and say so in the words. People like to choose for themselves.

## Write good link text

Someone looking quickly, or listening with a screen reader, may only get the link words.

| Poor | Better |
|---|---|
| Click here | See the exam timetable |
| More | More about our teachers |

## Practice

Make a list of your three favourite websites. Write link text that tells people what they will find there.
