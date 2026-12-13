---
title: State and Events
summary: Let a component remember things and react when people click and type.
quiz:
  - q: What does `useState(0)` give you?
    options: ["Only the number 0", "The current value and a function to change it", "A new component"]
    answer: 1
    why: Calling the function tells React to show the component again with the new value.
  - q: Why does `count = count + 1` not work?
    options: ["React does not know that it changed", "Numbers cannot change", "It needs a semicolon"]
    answer: 0
    why: You must use the set function, so that React updates the page.
  - q: Which is right?
    options: ["`onClick={save()}`", "`onclick=\"save\"`", "`onClick={save}`"]
    answer: 2
    why: Give React the function itself. With brackets, it would run at once, not on click.
---

Props come from outside. **State** is a component's own memory.

```jsx run
import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>You clicked {count} times.</p>
      <button onClick={() => setCount(count + 1)}>Add one</button>
      <button onClick={() => setCount(0)}>Start again</button>
    </div>
  );
}
```

`useState(0)` gives you two things:

- `count`: the value now (it starts at 0)
- `setCount`: a function that changes it

When you call `setCount`, React runs `App` again and updates the page. Functions whose names start with `use` are called **hooks**.

## Give the function, do not call it

```jsx
<button onClick={save}>Right: React calls it on click</button>
<button onClick={save()}>Wrong: it runs straight away</button>
<button onClick={() => save(5)}>Right: use this to pass a value</button>
```

## Each copy has its own state

```jsx run
import { useState } from "react";

function Likes({ name }) {
  const [likes, setLikes] = useState(0);
  return <p>{name} <button onClick={() => setLikes(likes + 1)}>❤️ {likes}</button></p>;
}

function App() {
  return (
    <>
      <Likes name="Ada" />
      <Likes name="Bayo" />
    </>
  );
}
```

Click one heart. The other does not change.

## When the new value depends on the old one

Calling `setCount(count + 1)` three times adds only **one**, because `count` stays the same until React runs the component again. Pass a function instead:

```jsx run
import { useState } from "react";

function App() {
  const [count, setCount] = useState(0);

  function addThree() {
    setCount((c) => c + 1);
    setCount((c) => c + 1);
    setCount((c) => c + 1);
  }

  return <button onClick={addThree}>Total: {count} (add 3)</button>;
}
```

## Objects and arrays: make a new one

```jsx run
import { useState } from "react";

function App() {
  const [user, setUser] = useState({ name: "Ada", points: 10 });

  return (
    <div>
      <p>{user.name} has {user.points} points.</p>
      <button onClick={() => setUser({ ...user, points: user.points + 5 })}>Add 5 points</button>
    </div>
  );
}
```

`{ ...user, points: 15 }` copies everything, then changes one part. If you change the old object directly, React sees the same object and may not update the page.

| To do this to an array | Write |
|---|---|
| Add an item | `setItems([...items, newItem])` |
| Remove an item | `setItems(items.filter((i) => i.id !== id))` |
| Change an item | `setItems(items.map((i) => i.id === id ? { ...i, done: true } : i))` |

## Two rules for hooks

1. Call them at the **top** of a component, never inside an `if` or a loop.
2. Call them only from components or from other hooks.

## Practice

Make a counter that cannot go below zero, with buttons for plus one and minus one.
