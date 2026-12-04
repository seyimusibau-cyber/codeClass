---
title: Array Methods
summary: Transform and search lists with map, filter, find, reduce, some and every.
quiz:
  - q: Which method creates a new array containing only the items that pass a test?
    options: ["map", "filter", "reduce"]
    answer: 1
    why: filter keeps items whose test returns true.
  - q: What does `[1, 2, 3].map(n => n * 10)` give?
    options: ["[10, 20, 30]", "60", "[1, 2, 3]"]
    answer: 0
    why: map runs the function on every item and collects the results in a new array.
  - q: Which method returns only the FIRST item that matches?
    options: ["filter", "find", "every"]
    answer: 1
    why: find stops at the first match and returns that item (or undefined).
---

Loops work, but JavaScript has built-in array methods that make common jobs shorter and clearer. Each one takes a **function** that is run on every item.

We will use this class list in the examples:

```js
const students = [
  { name: "Ada", score: 82, className: "SS2" },
  { name: "Bayo", score: 47, className: "SS1" },
  { name: "Chika", score: 91, className: "SS2" },
  { name: "Dapo", score: 65, className: "SS1" },
];
```

## `forEach`: do something with every item

```js run
const students = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
  { name: "Chika", score: 91 },
];

students.forEach((s, i) => {
  console.log(`${i + 1}. ${s.name}`);
});
```

## `map`: transform every item into something new

`map` returns a **new array** of the same length, with each item transformed.

```js run
const students = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
  { name: "Chika", score: 91 },
];

const names = students.map((s) => s.name);
console.log(names);

const curved = students.map((s) => s.score + 5);
console.log(curved);
```

## `filter`: keep only the items you want

```js run
const students = [
  { name: "Ada", score: 82, className: "SS2" },
  { name: "Bayo", score: 47, className: "SS1" },
  { name: "Chika", score: 91, className: "SS2" },
  { name: "Dapo", score: 65, className: "SS1" },
];

const passed = students.filter((s) => s.score >= 50);
console.log(passed.map((s) => s.name));

const ss2 = students.filter((s) => s.className === "SS2");
console.log(ss2.length, "students in SS2");
```

## `find`: get the first match

```js run
const students = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
  { name: "Chika", score: 91 },
];

const top = students.find((s) => s.score > 90);
console.log(top);

const missing = students.find((s) => s.name === "Zainab");
console.log(missing);
```

## `some` and `every`: yes/no questions about the whole list

```js run
const scores = [82, 47, 91, 65];

console.log(scores.some((n) => n < 50));   // did anyone score below 50?
console.log(scores.every((n) => n >= 40)); // did everyone score at least 40?
```

## `reduce`: combine a list into one value

`reduce` walks through the array carrying a running result (often called the **accumulator**). It is perfect for totals.

```js run
const scores = [82, 47, 91, 65];

const total = scores.reduce((sum, n) => sum + n, 0);
console.log("Total:", total);
console.log("Average:", total / scores.length);
```

The `0` at the end is the starting value of `sum`. Each round, the function returns the new `sum`.

## Chaining methods

Because `map` and `filter` return arrays, you can chain them together into a little pipeline:

```js run
const students = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
  { name: "Chika", score: 91 },
  { name: "Dapo", score: 65 },
];

const honourRoll = students
  .filter((s) => s.score >= 80)
  .map((s) => s.name.toUpperCase())
  .join(" and ");

console.log(`Honour roll: ${honourRoll}`);
```

**Tip:** Read a chain from top to bottom like a recipe: *take the students, keep the ones with 80 or more, turn each into an uppercase name, join them into one string.*

## Practice

Using the `students` array above, print: the names of SS1 students only, the highest score (try `reduce` or `Math.max(...scores)`), and whether every student passed.
