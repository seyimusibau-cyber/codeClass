---
title: Functions
summary: Type function parameters and return values, use optional and default parameters, and type arrow functions.
quiz:
  - q: 'In `function f(name?: string)`, what does the `?` mean?'
    options: ["name must be a string", "name is optional and may be undefined", "name can be any type"]
    answer: 1
    why: A ? after a parameter name makes it optional.
  - q: What return type does a function that only logs and returns nothing have?
    options: ["null", "void", "undefined[]"]
    answer: 1
    why: void means the function does not return a useful value.
  - q: 'Why annotate a function''s return type?'
    options: ["It is required for code to run", "TypeScript then checks that every return gives the promised type", "It makes the function faster"]
    answer: 1
    why: The annotation is a promise, and TypeScript checks you keep it.
---

Functions are where types help the most. Typing the parameters means nobody can call your function with the wrong kind of data.

## Parameter and return types

```ts run
function calculateAverage(scores: number[]): number {
  const total = scores.reduce((sum, s) => sum + s, 0);
  return total / scores.length;
}

console.log(calculateAverage([70, 85, 64]));
```

- `scores: number[]` means the function must be given an array of numbers.
- `: number` after the brackets means it must return a number.

TypeScript checks both sides: the callers **and** the function itself.

```ts error
function calculateAverage(scores: number[]): number {
  const total = scores.reduce((sum, s) => sum + s, 0);
  return `Average: ${total / scores.length}`;
}

calculateAverage(70, 85, 64);
```

## `void`: functions that return nothing

```ts run
function printReceipt(item: string, price: number): void {
  console.log(`${item}: ${price} naira`);
}

printReceipt("Exercise book", 600);
```

## Optional parameters

Add `?` after a parameter name to make it optional. Inside the function, it might be `undefined`, and TypeScript makes you handle that.

```ts run
function greet(name: string, title?: string): string {
  if (title) {
    return `Good morning, ${title} ${name}`;
  }
  return `Good morning, ${name}`;
}

console.log(greet("Okafor", "Mr"));
console.log(greet("Ngozi"));
```

## Default parameters

A default value makes a parameter optional, and TypeScript infers its type from the default.

```ts run
function dataBundle(gigabytes = 1, days = 30): string {
  return `${gigabytes}GB valid for ${days} days`;
}

console.log(dataBundle());
console.log(dataBundle(10, 7));
```

## Typing arrow functions

```ts run
const toNaira = (dollars: number, rate: number): number => dollars * rate;
const isPass = (score: number): boolean => score >= 50;

console.log(toNaira(20, 1500));
console.log(isPass(47));
```

## Functions as parameters

You can describe the type of a function that is passed in, using arrow syntax in the type.

```ts run
function applyToAll(scores: number[], change: (score: number) => number): number[] {
  return scores.map(change);
}

const curved = applyToAll([45, 60, 72], (s) => Math.min(100, s + 10));
console.log(curved);
```

`(score: number) => number` reads as: *a function that takes a number and returns a number*.

**Tip:** Notice we did not have to write a type for `s` in the arrow function on the last line. TypeScript knows from `change`'s type that `s` is a number. This is called **contextual typing**.

## Practice

Write a typed function `getGrade(score: number): string` that returns A, B, C or F. Then write `formatResult(name: string, score: number, showGrade = true): string`.
