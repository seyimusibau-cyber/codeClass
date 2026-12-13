---
title: React Introduction
summary: What React is, why people use it, and your first component.
quiz:
  - q: What is a component?
    options: ["A type of database", "A function that returns a piece of the page", "A CSS file"]
    answer: 1
    why: You build small pieces and put them together to make the page.
  - q: How must a component's name start?
    options: ["With a capital letter", "With an underscore", "With the word React"]
    answer: 0
    why: React treats lower-case names as ordinary HTML tags.
  - q: What should you know before React?
    options: ["Nothing", "SQL and Linux", "HTML, CSS and basic JavaScript"]
    answer: 2
    why: React is JavaScript, so functions, arrays and objects come up all the time.
---

**React** is a JavaScript library for building websites from small pieces called **components**. A button is a component. So is a menu, a comment or a whole page. Facebook made it, and many well-known websites use it.

You should know [HTML](../html/index.html), [CSS](../css/index.html) and [JavaScript](../js/index.html) first, especially functions, arrays and objects.

## Your first component

```jsx run
function App() {
  return <h1>Hello, React!</h1>;
}
```

A component is just a **function that returns what to show**. Its name starts with a capital letter. In these lessons, the page always shows the component called `App`.

## Why not plain HTML?

Think of a page with twenty product cards. In HTML you would copy the same code twenty times. In React you write one card and use it twenty times:

```jsx run
function Card() {
  return <p>🎒 Backpack, ₦14,500</p>;
}

function App() {
  return (
    <div>
      <h2>Our shop</h2>
      <Card />
      <Card />
      <Card />
    </div>
  );
}
```

`<Card />` means "put a Card here". Change `Card` once and all three change. Try it!

## The big idea

With plain JavaScript you give orders: find this element, change its text, add this class. With React, you describe **what the page should look like** for the data you have. When the data changes, React updates the page for you.

```jsx run
import { useState } from "react";

function App() {
  const [likes, setLikes] = useState(0);
  return <button onClick={() => setLikes(likes + 1)}>❤️ {likes}</button>;
}
```

Press **Try it yourself**, then click the heart. You will learn how this works in the lesson on state.

**Note:** The results you see before pressing **Try it yourself** are pictures of the first moment, so their buttons do nothing.

## React on your own computer

You need [Node.js](../node/index.html). Then, in a terminal:

```bash
npm create vite@latest my-app -- --template react
cd my-app
npm install
npm run dev
```

Open the address it shows, then edit `src/App.jsx`. The page updates every time you save.

## Practice

Add a second component called `Footer` that shows your name, and use it at the bottom of `App`.
