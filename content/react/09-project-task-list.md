---
title: "Project: Task List"
summary: Build a complete app that adds, finishes, filters and deletes tasks.
quiz:
  - q: Why is the number of tasks left not in state?
    options: ["State cannot hold numbers", "It can be worked out from the list of tasks", "It changes too often"]
    answer: 1
    why: One source of truth means the number is always right.
  - q: Why does each task get its own id?
    options: ["To use as the key and to know which task to change", "To sort the tasks", "To show it on the page"]
    answer: 0
    why: Two tasks can have the same words, but never the same id.
  - q: "`localStorage` keeps the tasks where?"
    options: ["On your server", "In the cloud", "In this browser on this device only"]
    answer: 2
    why: Another phone will not see them. For that you need a server and a database.
---

Let's use everything: components, props, state, lists, conditions and forms.

```jsx run
import { useState } from "react";

function AddTask({ onAdd }) {
  const [text, setText] = useState("");

  function submit(e) {
    e.preventDefault();
    const clean = text.trim();
    if (!clean) return;
    onAdd(clean);
    setText("");
  }

  return (
    <form onSubmit={submit}>
      <label>New task <input value={text} onChange={(e) => setText(e.target.value)} /></label>{" "}
      <button>Add</button>
    </form>
  );
}

function Task({ task, onToggle, onDelete }) {
  return (
    <li>
      <label style={{ textDecoration: task.done ? "line-through" : "none" }}>
        <input type="checkbox" checked={task.done} onChange={onToggle} /> {task.text}
      </label>{" "}
      <button onClick={onDelete} aria-label={`Delete ${task.text}`}>✕</button>
    </li>
  );
}

function App() {
  const [tasks, setTasks] = useState([
    { id: 1, text: "Finish the React course", done: false },
    { id: 2, text: "Learn about props", done: true },
  ]);
  const [filter, setFilter] = useState("all");

  const left = tasks.filter((t) => !t.done).length;
  const shown = tasks.filter((t) => filter === "all" || (filter === "done") === t.done);

  const add = (text) => setTasks([...tasks, { id: Date.now(), text, done: false }]);
  const toggle = (id) => setTasks(tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));
  const remove = (id) => setTasks(tasks.filter((t) => t.id !== id));

  return (
    <main>
      <h1>My tasks</h1>
      <AddTask onAdd={add} />
      <p>
        {["all", "to do", "done"].map((f) => (
          <button key={f} onClick={() => setFilter(f)} aria-pressed={filter === f}
                  style={{ fontWeight: filter === f ? 700 : 400 }}>{f}</button>
        ))}
      </p>
      {shown.length === 0 && <p>Nothing here.</p>}
      <ul>
        {shown.map((t) => (
          <Task key={t.id} task={t} onToggle={() => toggle(t.id)} onDelete={() => remove(t.id)} />
        ))}
      </ul>
      <p>{left === 0 ? "All done! 🎉" : `${left} left to do`}</p>
    </main>
  );
}
```

## How it fits together

| Component | Owns | Receives |
|---|---|---|
| `App` | the tasks and the filter | nothing |
| `AddTask` | the words being typed | `onAdd` |
| `Task` | nothing | one task and two functions |

`left` and `shown` are worked out every time. They are not in state, so they can never be out of date.

## Remember the tasks

On your own computer, the list can survive closing the page. `localStorage` is a small store inside the browser:

```jsx
const [tasks, setTasks] = useState(() => JSON.parse(localStorage.getItem("tasks") ?? "[]"));

useEffect(() => {
  localStorage.setItem("tasks", JSON.stringify(tasks));
}, [tasks]);
```

(This does not work in our "Try it yourself" box, which is locked down for safety.)

## Make it your own

1. Add a button that deletes all the finished tasks.
2. Give each task a date, and sort by it.
3. Add a way to change the words of a task.

## Put it online

`npm run build` makes a `dist` folder with your finished site. Put your code on [GitHub](../git/index.html), then connect it to a free host such as Vercel or Netlify.

## Where to go next

- **Next.js** or **React Router**, for websites with many pages
- [TypeScript](../ts/index.html), which catches wrong props before your users do
- [Node.js](../node/index.html), to build the server that stores the tasks

Well done for finishing the course!
