---
title: Arrays and Tuples
summary: Type lists with string[] and number[], make arrays read-only, and use tuples for fixed-length data.
quiz:
  - q: Which type describes a list of numbers?
    options: ["number", "number[]", "[number]"]
    answer: 1
    why: number[] means an array where every item is a number.
  - q: What is a tuple?
    options: ["An array with a fixed length and a known type at each position", "A kind of loop", "An object with methods"]
    answer: 0
    why: "For example [string, number] is always a string followed by a number."
  - q: What does `readonly string[]` prevent?
    options: ["Reading the array", "Changing the array, such as push or assigning items"]
    answer: 1
    why: A readonly array can be read but not modified.
---

## Typing arrays

Write the type of the items followed by `[]`.

```ts run
const subjects: string[] = ["Maths", "English", "Biology"];
const scores: number[] = [72, 58, 91];

subjects.push("Chemistry");
console.log(subjects, scores);
```

TypeScript now guarantees every item has the right type.

```ts error
const scores: number[] = [72, 58, 91];
scores.push("85");

const first: string = scores[0];
```

## Array methods keep their types

When you use `map`, `filter` and friends, TypeScript follows the types through for you.

```ts run
const scores: number[] = [72, 58, 91, 45];

const passed = scores.filter((s) => s >= 50);       // number[]
const labels = scores.map((s) => `${s}%`);          // string[]
const total = scores.reduce((sum, s) => sum + s, 0); // number

console.log(passed, labels, total);
```

## Arrays of objects

```ts run
const classList: { name: string; score: number }[] = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
];

for (const s of classList) {
  console.log(`${s.name.toUpperCase()}: ${s.score}`);
}
```

That type is a bit long to write inline. In the lesson on objects you will learn to give it a name with `interface`.

## Read-only arrays

Add `readonly` when a list should never change, such as the days of the week.

```ts error
const weekdays: readonly string[] = ["Mon", "Tue", "Wed", "Thu", "Fri"];
weekdays.push("Sat");
```

## Tuples: fixed-length arrays

A **tuple** is an array with a fixed number of items, where each position has its own type. It is useful for small groups of values where the position has a meaning.

```ts run
// [subject, score]
const result: [string, number] = ["Physics", 74];

const [subject, score] = result; // unpack the tuple
console.log(`${subject}: ${score}`);
```

TypeScript checks both the order and the length:

```ts error
const result: [string, number] = [74, "Physics"];
const pair: [string, number] = ["Physics", 74, true];
```

**Tip:** Use tuples for small, obvious pairs like `[latitude, longitude]`. When the values need names to make sense, an object is clearer.

## Practice

Create a `number[]` of five test scores and use `filter` to get the ones above 60. Then create a tuple type `[string, number]` for a student's name and age, and unpack it into two variables.
