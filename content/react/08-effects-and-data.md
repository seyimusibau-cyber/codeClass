---
title: Effects and Loading Data
summary: Fetch data from a server, and handle waiting and errors properly.
quiz:
  - q: What is `useEffect` for?
    options: ["Styling a component", "Connecting your component to something outside React", "Every calculation"]
    answer: 1
    why: Examples are a server, a timer or the page's title.
  - q: What does an empty list `[]` as the second argument mean?
    options: ["Run once, when the component first appears", "Never run", "Run after every change"]
    answer: 0
    why: The list holds the values the effect depends on. Empty means it depends on nothing.
  - q: Why return a function from an effect?
    options: ["To show something on the page", "To make it run twice", "To clean up, such as stopping a timer"]
    answer: 2
    why: React calls it before the effect runs again and when the component disappears.
---

Most of React is working out what to show. Sometimes you must also reach **outside**: ask a server for data, start a timer, or change the tab's title. That is what `useEffect` is for.

## A timer

```jsx run
import { useEffect, useState } from "react";

function App() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const id = setInterval(() => setSeconds((s) => s + 1), 1000);
    return () => clearInterval(id);        // clean up
  }, []);

  return <p>You have been here for {seconds} seconds.</p>;
}
```

An effect has three parts:

1. **What to do**: start the timer.
2. **How to clean up**: the function you return. Without it, the timer would keep going after the component has gone.
3. **When to run again**: the list at the end. `[]` means only once.

| Second argument | The effect runs |
|---|---|
| `[]` | once, when the component appears |
| `[city]` | at the start, and whenever `city` changes |
| nothing | after every update (rarely what you want) |

## Load data

```jsx run
import { useEffect, useState } from "react";

function App() {
  const [courses, setCourses] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;
    fakeFetch()
      .then((data) => { if (!ignore) setCourses(data); })
      .catch(() => { if (!ignore) setError("Could not load the courses."); });
    return () => { ignore = true; };
  }, []);

  if (error) return <p>{error}</p>;
  if (!courses) return <p>Loading…</p>;
  return <ul>{courses.map((c) => <li key={c}>{c}</li>)}</ul>;
}

// Pretends to be a slow server, so this example works without one
function fakeFetch() {
  return new Promise((done) => setTimeout(() => done(["Python", "SQL", "React"]), 1500));
}
```

Press **Try it yourself** to see "Loading…" and then the list. With a real server, the fetch looks like this:

```js
const response = await fetch("/api/courses");
if (!response.ok) throw new Error("The server said " + response.status);
const data = await response.json();
```

**Always handle three cases**: loading, error and ready. Beginners often forget the first two, and people see a blank page.

## Why the "ignore" line?

Imagine someone clicks "Lagos" and then quickly "Abuja". If the Lagos answer arrives last, it would replace the Abuja one. The clean-up function tells the old request: "you are too late".

## You might not need an effect

| You want to | Use |
|---|---|
| Work something out from props or state | A normal variable |
| Do something when a button is clicked | The click function |
| Load data when the component appears | An effect, or your framework's own tool |

**Tip:** In bigger apps, most people use a library such as TanStack Query, or a framework such as Next.js, to load data. They handle repeats, errors and caching for you.

**Note:** While you are developing, React may run effects twice on purpose. This helps you find missing clean-ups. It does not happen on the finished website.

## Practice

Change the timer so it counts down from 10 and then shows "Time's up!".
