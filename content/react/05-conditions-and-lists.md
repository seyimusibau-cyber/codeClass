---
title: Conditions and Lists
summary: Show things only when they are needed, and turn arrays into lists.
quiz:
  - q: How do you show one thing or another inside JSX?
    options: ["`if ... else`", "`condition ? <A /> : <B />`", "`switch`"]
    answer: 1
    why: The question-mark form gives a value, so it can go inside curly brackets.
  - q: Why does each item in a list need a `key`?
    options: ["So React can tell the items apart when the list changes", "To sort the list", "To make it secret"]
    answer: 0
    why: Without keys, React can mix up items when you add or remove one.
  - q: "`items` is empty. What does `{items.length && <List />}` show?"
    options: ["Nothing", "An error", "The number 0"]
    answer: 2
    why: 0 is a value that React shows. Write items.length > 0 instead.
---

## One or the other

```jsx run
function Result({ score }) {
  return <p>{score} {score >= 50 ? "✅ Pass" : "❌ Try again"}</p>;
}

function App() {
  return (
    <>
      <Result score={82} />
      <Result score={41} />
    </>
  );
}
```

`condition ? a : b` means: if the condition is true use `a`, otherwise use `b`.

## Show it, or show nothing

```jsx run
function Message({ count }) {
  return (
    <p>
      Hello!
      {count > 0 && <strong> You have {count} new messages.</strong>}
    </p>
  );
}

function App() {
  return (
    <>
      <Message count={3} />
      <Message count={0} />
    </>
  );
}
```

**Watch out:** Write `count > 0 &&`, not `count &&`. If `count` is 0, the second one puts a lonely `0` on your page.

## For bigger choices, use a normal if

```jsx run
function Page({ status }) {
  if (status === "loading") return <p>Loading…</p>;
  if (status === "error") return <p>Something went wrong. Please try again.</p>;
  return <p>Here is your timetable.</p>;
}

function App() {
  return (
    <>
      <Page status="loading" />
      <Page status="error" />
      <Page status="ready" />
    </>
  );
}
```

## Turn an array into a list

`map` changes each item in an array into some JSX:

```jsx run
function App() {
  const courses = [
    { id: 1, title: "Python", places: 4 },
    { id: 2, title: "Web design", places: 0 },
    { id: 3, title: "Robotics", places: 9 },
  ];

  return (
    <ul>
      {courses.map((course) => (
        <li key={course.id}>
          {course.title} {course.places === 0 ? "(full)" : `(${course.places} places)`}
        </li>
      ))}
    </ul>
  );
}
```

Each item needs a `key` that is **unique and stays the same**, such as an id from your database. Avoid using the position in the array: if you remove the first item, every position changes, and React can mix up what people typed.

## Filter and sort first

```jsx run
function App() {
  const students = [
    { id: 1, name: "Chika", score: 91 },
    { id: 2, name: "Ada", score: 82 },
    { id: 3, name: "Bayo", score: 47 },
  ];
  const passed = students
    .filter((s) => s.score >= 50)
    .sort((a, b) => a.name.localeCompare(b.name));

  return (
    <>
      <h3>Passed: {passed.length}</h3>
      <ol>{passed.map((s) => <li key={s.id}>{s.name}</li>)}</ol>
    </>
  );
}
```

`filter` makes a new array, so it is safe to sort it. Do not call `sort` directly on state or props, because it changes the original. Use `[...items].sort()` instead.

## Practice

Show a list of five foods with prices. Put "⭐" beside the ones under ₦1,000.
