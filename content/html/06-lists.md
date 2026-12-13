---
title: Lists
summary: Bullet points, numbered steps, and lists inside lists.
quiz:
  - q: Which list is best for the steps of a recipe?
    options: ["`<ul>`", "`<ol>`", "`<p>`"]
    answer: 1
    why: The order matters, so use an ordered list.
  - q: What goes directly inside `<ul>` and `<ol>`?
    options: ["`<li>` elements", "Plain text", "`<br>` elements"]
    answer: 0
    why: Every item in a list needs its own li.
  - q: Where does a list inside a list go?
    options: ["After the closing `</ul>`", "Before the first `<li>`", "Inside an `<li>`"]
    answer: 2
    why: The inner list belongs to one item, so it goes inside that item.
---

## Bullet points

Use `<ul>` (unordered list) when the order does not matter. Each item is an `<li>`.

```html run
<h2>What to bring</h2>
<ul>
  <li>Exercise book</li>
  <li>Two pens</li>
  <li>Water bottle</li>
</ul>
```

## Numbered lists

Use `<ol>` (ordered list) when the order matters. The browser does the numbering for you.

```html run
<h2>How to make tea</h2>
<ol>
  <li>Boil the water</li>
  <li>Add the tea bag</li>
  <li>Wait three minutes</li>
  <li>Add milk and sugar</li>
</ol>
```

Delete one step and run it again. The numbers fix themselves.

```html run
<ol start="5">
  <li>This is number five</li>
  <li>This is number six</li>
</ol>
```

## A list inside a list

```html run
<ul>
  <li>Science
    <ul>
      <li>Biology</li>
      <li>Physics</li>
    </ul>
  </li>
  <li>Arts</li>
</ul>
```

Look closely: the inner `<ul>` sits **inside** the `Science` item, before its closing `</li>`.

## Words and their meanings

```html run
<dl>
  <dt>HTML</dt>
  <dd>The structure of a page</dd>
  <dt>CSS</dt>
  <dd>The look of a page</dd>
</dl>
```

`<dt>` is the term and `<dd>` is the description. This suits a glossary, or questions and answers.

## Menus are lists too

Most website menus are a list of links. CSS makes them look like a menu.

```html run
<nav>
  <ul>
    <li><a href="#home">Home</a></li>
    <li><a href="#courses">Courses</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
</nav>
```

## Practice

Write your favourite recipe: a bullet list for the ingredients and a numbered list for the steps.
