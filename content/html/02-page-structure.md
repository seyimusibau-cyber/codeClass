---
title: The Structure of a Page
summary: The parts every complete HTML page needs, and what goes in the head and the body.
quiz:
  - q: Where does the content people can see go?
    options: ["In `<head>`", "In `<body>`", "In `<title>`"]
    answer: 1
    why: The body holds everything shown on the page. The head holds information about the page.
  - q: What does `<title>` change?
    options: ["The name on the browser tab", "The biggest heading on the page", "The file name"]
    answer: 0
    why: The title shows on the tab and in search results.
  - q: Why add the viewport line?
    options: ["It makes the page load faster", "It is needed for images", "It makes the page fit phone screens properly"]
    answer: 2
    why: Without it, phones show the page as if it were on a wide desktop screen, with tiny text.
---

Browsers are forgiving, so small pieces of HTML work on their own. But a real page should have the full structure.

```html run
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Ada's Page</title>
  </head>
  <body>
    <h1>Welcome</h1>
    <p>This is the part people see.</p>
  </body>
</html>
```

## Line by line

| Part | What it does |
|---|---|
| `<!doctype html>` | Tells the browser this is a modern HTML page |
| `<html lang="en">` | Wraps everything, and says the page is in English |
| `<head>` | Information **about** the page, not shown on it |
| `<meta charset="utf-8">` | Lets you use any letter or symbol, such as ₦, é or ẹ |
| `<meta name="viewport" ...>` | Makes the page fit phone screens |
| `<title>` | The name on the browser tab and in search results |
| `<body>` | Everything people can see |

You do not need to memorise this. Most developers copy it into every new page. In VS Code, type `!` and press Tab to get it.

## Spaces do not matter much

The browser turns any number of spaces and new lines into **one** space:

```html run
<p>These    words
have      strange
spacing.</p>
```

So use new lines and indentation to make your code easy to read.

## Comments

Notes for yourself go between `<!--` and `-->`. The browser does not show them.

```html run
<!-- Remember to update this every term -->
<p>Term starts on 11 January.</p>
```

**Watch out:** Visitors can still read your comments with "View page source". Never put passwords in them.

## Practice

Copy the full page above. Change the title and the heading, then add a comment saying when you wrote it.
