---
title: Headings and Text
summary: Headings, paragraphs, and giving meaning to important words.
quiz:
  - q: How many `<h1>` headings should most pages have?
    options: ["As many as you like", "One", "Six"]
    answer: 1
    why: The h1 is the main title of the page. Use h2 and h3 for the parts under it.
  - q: You want small text. Should you use `<h6>`?
    options: ["No, use CSS to change the size", "Yes, that is what it is for", "Only on phones"]
    answer: 0
    why: Headings show the order of ideas. Size is a job for CSS.
  - q: What is `<strong>` for?
    options: ["Making a link", "Adding a new line", "Marking text as important"]
    answer: 2
    why: Browsers show it in bold, and it also carries meaning.
---

## Six levels of heading

```html run
<h1>My School</h1>
<h2>Subjects</h2>
<h3>Science</h3>
<h3>Arts</h3>
<h2>Sports</h2>
```

Think of a book: `<h1>` is the title, `<h2>` is a chapter and `<h3>` is a section in that chapter.

**Tip:** Do not skip levels or choose a heading for its size. People who cannot see the screen use **screen readers** that jump from heading to heading, so the order matters.

## Paragraphs

```html run
<p>The library opens at 8 am.</p>
<p>It closes at 4 pm, and at 1 pm on Fridays.</p>
```

Each `<p>` starts on a new line with a little space around it.

## Words with meaning

```html run
<p><strong>Warning:</strong> the floor is wet.</p>
<p>You <em>must</em> bring your ID card.</p>
<p>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save.</p>
<p>Type <code>print("hi")</code> to say hello.</p>
<p><del>₦5,000</del> now <mark>₦3,500</mark></p>
<p>Water is H<sub>2</sub>O and 5<sup>2</sup> is 25.</p>
```

## Quotes and lines

```html run
<blockquote>Practice a little every day.</blockquote>
<p>Our teacher, Mrs Bello</p>
<hr>
<p>A horizontal rule separates two topics.</p>
```

## Characters that need a code

`<` and `&` have a special meaning in HTML. To **show** them, write a code instead:

```html run
<p>5 &lt; 10 and 10 &gt; 5</p>
<p>Fish &amp; chips</p>
<p>&copy; 2026 CodeClass</p>
```

## Practice

Write a short news story about your school. Use one `<h1>`, two `<h2>` headings and at least one important word.
