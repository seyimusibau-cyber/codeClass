---
title: JSX
summary: The HTML-like code inside JavaScript, and the few rules that make it different.
quiz:
  - q: What do curly brackets `{ }` do inside JSX?
    options: ["Make text bold", "Run JavaScript and show the result", "Start a comment"]
    answer: 1
    why: You can put any JavaScript expression between them.
  - q: Which is right in JSX?
    options: ["`<p className=\"note\">`", "`<p class=\"note\">`", "`<p css=\"note\">`"]
    answer: 0
    why: class already means something in JavaScript, so React uses className.
  - q: A component must return two paragraphs. How?
    options: ["Return them one after the other", "Return twice", "Wrap them in one parent, such as `<>...</>`"]
    answer: 2
    why: A component returns one thing, and a fragment groups items without adding a tag.
---

The HTML-looking code in React is called **JSX**. It is turned into ordinary JavaScript before it runs.

## JavaScript inside curly brackets

```jsx run
function App() {
  const name = "Ada";
  const scores = [82, 74, 91];
  const best = Math.max(...scores);

  return (
    <div>
      <h2>Hello, {name.toUpperCase()}!</h2>
      <p>You took {scores.length} tests. Your best score is {best}.</p>
      <p>Next year is {new Date(2026, 0, 1).getFullYear() + 1}.</p>
    </div>
  );
}
```

Anything that gives a **value** can go between `{` and `}`. An `if` or a `for` cannot, because they do not give a value. You will learn what to use instead.

## How JSX differs from HTML

| HTML | JSX | Why |
|---|---|---|
| `class="note"` | `className="note"` | `class` is a JavaScript word |
| `for="email"` | `htmlFor="email"` | so is `for` |
| `<br>` | `<br />` | every tag must be closed |
| `onclick="..."` | `onClick={...}` | it takes a function, not text |
| `style="color: red"` | `style={{ color: "red" }}` | it takes an object |

```jsx run
function App() {
  const card = { border: "2px solid #087ea4", borderRadius: 12, padding: 16, backgroundColor: "#eef9fd" };
  return (
    <div style={card}>
      <label htmlFor="city">City</label><br />
      <input id="city" defaultValue="Lagos" />
    </div>
  );
}
```

In `style`, names such as `background-color` become `backgroundColor`, and plain numbers mean pixels. Real projects usually use `className` with a CSS file.

## Return one thing

A component returns **one** element. To return several, wrap them. If you do not want an extra `<div>`, use an empty tag called a **fragment**:

```jsx run
function App() {
  return (
    <>
      <h2>Two things</h2>
      <p>Wrapped in a fragment.</p>
    </>
  );
}
```

## Comments

```jsx run
function App() {
  return (
    <div>
      {/* This note does not appear on the page */}
      <p>Only this does.</p>
    </div>
  );
}
```

**Tip:** When `return` covers several lines, start with a bracket on the same line: `return (`. If you put the JSX on the next line without one, JavaScript returns nothing.

## Safe by default

React shows values as plain text, so a comment containing HTML cannot do harm:

```jsx run
function App() {
  const comment = "<b>Hello</b> <script>steal()</script>";
  return <p>{comment}</p>;
}
```

## Practice

Make a component with your name, your birth year, and your age worked out inside curly brackets.
