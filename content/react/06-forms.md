---
title: Forms in React
summary: Read what people type, check it, and do something when they press the button.
quiz:
  - q: What makes an input "controlled"?
    options: ["It has a label", "Its `value` comes from state and `onChange` updates that state", "It is read-only"]
    answer: 1
    why: The state is always the same as what is in the box.
  - q: Why call `event.preventDefault()` when a form is submitted?
    options: ["To stop the browser reloading the page", "To clear the form", "To check the answers"]
    answer: 0
    why: The browser would normally send the form and load a new page, and your state would be lost.
  - q: The form works out a message from the name. Should the message be in state?
    options: ["Yes, everything goes in state", "Only if it is long", "No, work it out from the name each time"]
    answer: 2
    why: If you can work it out from other state, do not store it. Two copies can disagree.
---

## Follow what is typed

```jsx run
import { useState } from "react";

function App() {
  const [name, setName] = useState("");

  return (
    <div>
      <label>Your name <input value={name} onChange={(e) => setName(e.target.value)} /></label>
      <p>{name ? `Hello, ${name}! Your name has ${name.length} letters.` : "Type your name."}</p>
    </div>
  );
}
```

The box shows `name`, and typing changes `name`. This is called a **controlled input**: your state is always the truth.

Notice that the message is **not** in state. It is worked out from `name` each time, so it can never be wrong.

## Send a form

```jsx run
import { useState } from "react";

function App() {
  const [email, setEmail] = useState("");
  const [sent, setSent] = useState(false);

  function handleSubmit(event) {
    event.preventDefault();            // stay on this page
    setSent(true);
    console.log("Sending", email);
  }

  if (sent) return <p>Thank you! We will write to {email}.</p>;

  return (
    <form onSubmit={handleSubmit}>
      <label>Email <input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} /></label>{" "}
      <button>Join</button>
    </form>
  );
}
```

Use `onSubmit` on the form, not `onClick` on the button. Then pressing Enter works too.

## Several boxes, one object

```jsx run
import { useState } from "react";

function App() {
  const [form, setForm] = useState({ name: "", course: "python", agree: false });

  function change(e) {
    const { name, type, value, checked } = e.target;
    setForm({ ...form, [name]: type === "checkbox" ? checked : value });
  }

  return (
    <form onSubmit={(e) => e.preventDefault()}>
      <p><label>Name <input name="name" value={form.name} onChange={change} /></label></p>
      <p><label>Course{" "}
        <select name="course" value={form.course} onChange={change}>
          <option value="python">Python</option>
          <option value="web">Web design</option>
        </select></label></p>
      <p><label><input type="checkbox" name="agree" checked={form.agree} onChange={change} /> I agree</label></p>
      <pre>{JSON.stringify(form)}</pre>
    </form>
  );
}
```

`[name]: value` uses the input's `name` to choose which part to change, so one function works for every box.

## Show helpful errors

```jsx run
import { useState } from "react";

function App() {
  const [password, setPassword] = useState("");
  const [tried, setTried] = useState(false);
  const error = password.length < 12 ? "Use at least 12 characters." : "";

  return (
    <form onSubmit={(e) => { e.preventDefault(); setTried(true); }}>
      <label htmlFor="pw">New password</label><br />
      <input id="pw" type="password" value={password} aria-describedby="pw-help"
             onChange={(e) => setPassword(e.target.value)} />{" "}
      <button>Save</button>
      <p id="pw-help" style={{ color: tried && error ? "crimson" : "inherit" }}>
        {tried ? error || "Looks good!" : "At least 12 characters."}
      </p>
    </form>
  );
}
```

We wait until the person presses **Save** before turning red. Nobody likes being told off while they are still typing.

**Remember:** Checks in the browser are only for helping people. The server must check everything again.

## Practice

Build a form that asks for two numbers and shows their total as you type. (Text from a box is a string, so use `Number(value)`.)
