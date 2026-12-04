---
title: The DOM and Events
summary: Use JavaScript to change a web page, respond to clicks and read what users type.
quiz:
  - q: Which method finds the first element that matches a CSS selector?
    options: ["document.querySelector()", "document.find()", "console.select()"]
    answer: 0
    why: querySelector takes a CSS selector such as "#title" or ".btn".
  - q: Which property changes the text inside an element?
    options: ["textContent", "value", "length"]
    answer: 0
    why: textContent sets or reads the text inside an element.
  - q: How do you run code when a button is clicked?
    options: ["button.onClick = true", "button.addEventListener(\"click\", fn)", "button.click(fn)"]
    answer: 1
    why: addEventListener runs your function every time the event happens.
---

So far everything has happened in the console. Now we connect JavaScript to a real web page. The **DOM** (Document Object Model) is the browser's version of your HTML page as JavaScript objects you can read and change.

Examples in this lesson contain HTML. When you press **Try it yourself**, the page appears right below the code, and you can click it and type into it.

## Finding an element and changing it

```html run
<h1 id="title">Hello!</h1>
<p class="note">This text will change.</p>

<script>
  const title = document.querySelector("#title");
  title.textContent = "Welcome to CodeClass";

  const note = document.querySelector(".note");
  note.textContent = "JavaScript changed this paragraph.";
  note.style.color = "green";
</script>
```

- `document.querySelector()` finds the **first** element matching a CSS selector: `#id`, `.class` or a tag name like `p`.
- `textContent` changes the text inside an element.
- `style` changes its CSS.

## Responding to a click

An **event** is something that happens on the page: a click, a key press, a form being submitted. `addEventListener` runs your function every time the event happens.

```html run
<button id="btn">Click me</button>
<p id="count">You have clicked 0 times.</p>

<script>
  let clicks = 0;
  const btn = document.querySelector("#btn");
  const count = document.querySelector("#count");

  btn.addEventListener("click", () => {
    clicks++;
    count.textContent = `You have clicked ${clicks} times.`;
  });
</script>
```

## Reading what the user types

The `value` property of an input holds whatever the user has typed.

```html run
<label>Your name: <input id="name" placeholder="Type here"></label>
<button id="greet">Greet me</button>
<p id="out"></p>

<script>
  document.querySelector("#greet").addEventListener("click", () => {
    const name = document.querySelector("#name").value.trim();
    document.querySelector("#out").textContent =
      name ? `Hello, ${name}! Welcome to the class.` : "Please type your name first.";
  });
</script>
```

## Creating new elements

You can build new parts of the page with JavaScript, for example a list from an array.

```html run
<h3>Today's subjects</h3>
<ul id="list"></ul>

<script>
  const subjects = ["Maths", "English", "Computer Studies", "Physics"];
  const list = document.querySelector("#list");

  for (const subject of subjects) {
    const li = document.createElement("li");
    li.textContent = subject;
    list.appendChild(li);
  }
</script>
```

## A mini app: a score checker

Putting it all together: read a number, decide a grade, show the result.

```html run
<label>Score: <input id="score" type="number" min="0" max="100" value="68"></label>
<button id="check">Check grade</button>
<p id="result"></p>

<script>
  function getGrade(score) {
    if (score >= 75) return "A";
    if (score >= 60) return "B";
    if (score >= 50) return "C";
    return "F";
  }

  document.querySelector("#check").addEventListener("click", () => {
    const score = Number(document.querySelector("#score").value);
    const grade = getGrade(score);
    const result = document.querySelector("#result");
    result.textContent = `A score of ${score} is grade ${grade}.`;
    result.style.color = grade === "F" ? "crimson" : "seagreen";
  });
</script>
```

**Note:** Input values are always **strings**, even when the input type is number. That is why we wrap the value in `Number()` before comparing it.

## Practice

Build a tip calculator: an input for the bill amount, a button, and a paragraph that shows a 10% tip and the total.
