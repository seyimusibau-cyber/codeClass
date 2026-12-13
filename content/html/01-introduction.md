---
title: HTML Introduction
summary: What HTML is, what a tag is, and your first web page in four lines.
quiz:
  - q: What does HTML describe?
    options: ["The colours of a page", "The structure and content of a page", "The speed of a website"]
    answer: 1
    why: HTML says what each part is, such as a heading or a list. CSS handles the looks.
  - q: How do you write a closing tag?
    options: ["`<p/>`", "`<!p>`", "`</p>`"]
    answer: 2
    why: A closing tag has a forward slash before the name.
  - q: Which tag makes a paragraph?
    options: ["`<p>`", "`<h1>`", "`<body>`"]
    answer: 0
    why: p is short for paragraph.
---

**HTML** (HyperText Markup Language) is how every web page is built. Open any website and, underneath the colours and pictures, there is HTML.

HTML tells the browser what each piece of the page **is**: this is a heading, this is a paragraph, this is a link.

## Your first HTML

Press **Try it yourself**, change the words, and press **Run**.

```html run
<h1>Hello, world!</h1>
<p>My name is Ada and this is my first web page.</p>
```

## Tags and elements

HTML is made of **tags**. Most come in pairs:

```html
<p>Some text</p>
```

- `<p>` is the **opening tag**
- `</p>` is the **closing tag** (notice the `/`)
- the whole thing, with the text inside, is called an **element**

A few elements have nothing inside, so they need no closing tag. `<br>`, which starts a new line, is one.

```html run
<p>Roses are red,<br>violets are blue.</p>
```

## Tags can go inside tags

```html run
<p>HTML is <strong>easy</strong> to start and <em>fun</em> to learn.</p>
```

Close them in the reverse order: the last tag you opened is the first one you close.

```html
<p>This is <strong>right</strong></p>
<p>This is <strong>wrong</p></strong>
```

## Three languages, three jobs

| Language | Its job | Think of a house |
|---|---|---|
| HTML | Structure | The walls and rooms |
| CSS | Looks | The paint and furniture |
| JavaScript | Behaviour | The lights and doors that work |

## On your own computer

1. Open a text editor such as VS Code or Notepad.
2. Type some HTML and save the file as `index.html`.
3. Double-click the file. It opens in your browser.

## Practice

Write a page with your name as the heading and two paragraphs: one about your town and one about what you want to build.
