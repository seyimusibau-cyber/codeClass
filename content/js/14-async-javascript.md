---
title: Asynchronous JavaScript
summary: Understand code that finishes later, using setTimeout, promises and async/await.
quiz:
  - q: "What prints first?\n\n`setTimeout(() => console.log(\"A\"), 0); console.log(\"B\");`"
    options: ["A", "B"]
    answer: 1
    why: setTimeout schedules its function for later, so the rest of the code runs first, even with a 0 delay.
  - q: What does the `await` keyword do?
    options: ["Pauses the async function until a promise finishes", "Makes code run faster", "Creates a new variable"]
    answer: 0
    why: await waits for the promise's result without freezing the rest of the program.
  - q: How do you handle an error from an awaited promise?
    options: ["With try / catch", "With a for loop", "Errors cannot be handled"]
    answer: 0
    why: Wrap the await in try { ... } catch (error) { ... }.
---

Some things take time: downloading data, reading a file, waiting for a timer. JavaScript does not stop and wait for them. It starts the slow job, carries on with other work, and comes back when the job is done. Code that works like this is called **asynchronous**.

## Waiting with `setTimeout`

```js run
console.log("Order placed");

setTimeout(() => {
  console.log("Food delivered!");
}, 1000); // 1000 milliseconds = 1 second

console.log("Waiting for delivery...");
```

Notice the order: "Waiting for delivery..." prints **before** "Food delivered!" even though it comes later in the code. `setTimeout` schedules the function for later, and JavaScript moves straight on.

## Promises

A **promise** is an object that represents a result that is not ready yet, like a receipt for food you ordered. Later it is either **fulfilled** (you get your food) or **rejected** (something went wrong).

```js run
function cookJollof() {
  return new Promise((resolve) => {
    setTimeout(() => resolve("A plate of jollof rice"), 500);
  });
}

cookJollof().then((meal) => {
  console.log("Ready:", meal);
});

console.log("The kitchen is cooking...");
```

## `async` and `await`: the easy way

`.then()` works, but `async`/`await` lets you write asynchronous code that reads from top to bottom like normal code.

```js run
function wait(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function morningRoutine() {
  console.log("Wake up");
  await wait(300);
  console.log("Shower");
  await wait(300);
  console.log("Breakfast");
  return "Ready for school";
}

morningRoutine().then((status) => console.log(status));
```

- Put `async` before a function to allow `await` inside it.
- `await` pauses **that function** until the promise finishes, then gives you its result.
- The rest of your program keeps running in the meantime.

## Handling errors with `try`/`catch`

When a promise is rejected, `await` throws an error. Catch it with `try`/`catch`.

```js run
function checkResult(examNumber) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (examNumber.startsWith("WAEC")) {
        resolve({ examNumber, grade: "B2" });
      } else {
        reject(new Error("Exam number not recognised"));
      }
    }, 300);
  });
}

async function main() {
  try {
    const result = await checkResult("WAEC-2026-0042");
    console.log("Result:", result.grade);

    await checkResult("ABC123");
  } catch (error) {
    console.log("Something went wrong:", error.message);
  }
}

main();
```

## Real data with `fetch`

In a real app, the slow job is usually a request to a server. `fetch` asks a web address for data and returns a promise:

```js
async function loadQuestions() {
  try {
    const response = await fetch("https://example.com/api/questions");
    const questions = await response.json();
    console.log(`Loaded ${questions.length} questions`);
  } catch (error) {
    console.log("Could not load questions:", error.message);
  }
}
```

`fetch` gives back a response, and `response.json()` (also asynchronous) turns the body into JavaScript objects and arrays. The pattern is always the same: `await`, then handle the result, with `try`/`catch` around it.

## Running jobs at the same time

If two jobs do not depend on each other, start them together with `Promise.all` instead of waiting for one before starting the next.

```js run
const wait = (ms, value) => new Promise((r) => setTimeout(() => r(value), ms));

async function main() {
  const start = Date.now();
  const [maths, english] = await Promise.all([
    wait(400, "Maths: 78"),
    wait(400, "English: 66"),
  ]);
  console.log(maths, "|", english);
  console.log(Date.now() - start < 700 ? "Both finished together" : "One after the other");
}

main();
```

## Practice

Write an async function `downloadFile(name)` that waits 500ms and then returns `"<name> downloaded"`. Call it for three files one after another with `await`, then try it again with `Promise.all` and compare.
