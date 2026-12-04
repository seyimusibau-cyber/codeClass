---
title: Arrays
summary: Store lists of values, read and change items by position, and add or remove items.
quiz:
  - q: "In `const c = [\"red\", \"green\", \"blue\"]`, what is `c[1]`?"
    options: ["\"red\"", "\"green\"", "\"blue\""]
    answer: 1
    why: Arrays start at position 0, so position 1 is the second item.
  - q: Which method adds an item to the end of an array?
    options: ["push", "pop", "shift"]
    answer: 0
    why: push adds to the end. pop removes from the end.
  - q: What is `[10, 20, 30].length`?
    options: ["2", "3", "30"]
    answer: 1
    why: length is the number of items in the array.
---

An **array** is an ordered list of values. A class register, a shopping list and a set of exam scores are all natural arrays.

## Creating an array

```js run
const subjects = ["Maths", "English", "Physics"];
const scores = [72, 58, 91];
const mixed = ["Ada", 17, true];

console.log(subjects);
console.log(scores);
console.log(mixed);
```

## Reading items by position

Each item has a position number called an **index**. Indexes start at **0**.

```js run
const subjects = ["Maths", "English", "Physics"];

console.log(subjects[0]);
console.log(subjects[2]);
console.log(subjects.length);
console.log(subjects[subjects.length - 1]); // the last item
console.log(subjects[5]); // no item here
```

## Changing an item

```js run
const scores = [72, 58, 91];
scores[1] = 64; // the English script was remarked
console.log(scores);
```

**Note:** You can change the items of an array stored in a `const` variable. `const` stops you replacing the whole array with a different one, but the list itself can still be edited.

## Adding and removing items

```js run
const queue = ["Tobi", "Musa"];

queue.push("Grace");    // add to the end
console.log(queue);

queue.unshift("Ibrahim"); // add to the start
console.log(queue);

const last = queue.pop();   // remove from the end
console.log("Removed:", last, queue);

const first = queue.shift(); // remove from the start
console.log("Served:", first, queue);
```

## Looping through an array

```js run
const scores = [72, 58, 91, 45];
let total = 0;

for (const score of scores) {
  total += score;
}

console.log("Total:", total);
console.log("Average:", total / scores.length);
```

## Finding things in an array

```js run
const fruits = ["mango", "orange", "pawpaw"];

console.log(fruits.includes("orange")); // is it in the list?
console.log(fruits.indexOf("pawpaw"));  // where is it?
console.log(fruits.indexOf("apple"));   // -1 means not found
```

## Joining and sorting

```js run
const names = ["Zara", "Bayo", "Chika"];
console.log(names.join(", "));

names.sort();
console.log(names);

const numbers = [40, 100, 7];
numbers.sort((a, b) => a - b); // numbers need a compare function
console.log(numbers);
```

**Watch out:** `sort()` without a compare function sorts everything as text, so `[40, 100, 7]` would become `[100, 40, 7]`. For numbers, always use `sort((a, b) => a - b)`.

## Practice

Create an array of five exam scores. Print the highest score, the lowest score and the average. (Hint: loop through and keep track of the highest and lowest so far.)
