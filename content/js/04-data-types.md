---
title: Data Types
summary: Strings, numbers, booleans, undefined and null, and how to check a value's type with typeof.
quiz:
  - q: What is the type of `"42"`?
    options: ["number", "string", "boolean"]
    answer: 1
    why: Anything inside quote marks is a string, even if it looks like a number.
  - q: What does `typeof true` give?
    options: ["\"string\"", "\"boolean\"", "\"true\""]
    answer: 1
    why: true and false are booleans.
  - q: A variable that has been created but not given a value is...
    options: ["null", "0", "undefined"]
    answer: 2
    why: JavaScript uses undefined for "no value has been assigned yet".
---

Every value in JavaScript has a **type**. The type decides what you can do with the value: you can multiply numbers, but you cannot multiply names.

## The main types

| Type | Example | Used for |
|---|---|---|
| `string` | `"Hello"` | text |
| `number` | `42`, `3.5` | any number, whole or decimal |
| `boolean` | `true`, `false` | yes/no answers |
| `undefined` | `undefined` | no value assigned yet |
| `null` | `null` | deliberately "nothing" |

Later you will meet two more important ones: **arrays** (lists) and **objects** (groups of related values).

## Checking a type with `typeof`

```js run
console.log(typeof "Ngozi");
console.log(typeof 17);
console.log(typeof 98.5);
console.log(typeof true);
console.log(typeof undefined);
```

## Strings

A string is text inside quote marks. You can use double quotes, single quotes or backticks.

```js run
const a = "double quotes";
const b = 'single quotes';
const c = `backticks`;
console.log(a, b, c);
```

## Numbers

JavaScript has just one number type for whole numbers and decimals.

```js run
const students = 35;
const averageScore = 67.4;
const temperature = -2;
console.log(students, averageScore, temperature);
```

## Booleans

A boolean is either `true` or `false`. They answer yes/no questions, and you will use them constantly with `if` statements.

```js run
const hasPaidFees = true;
const isLate = false;
console.log("Paid fees?", hasPaidFees);
console.log("Late?", isLate);
console.log(10 > 5);
```

`10 > 5` is a question ("is 10 greater than 5?") and the answer is a boolean.

## `undefined` and `null`

```js run
let nextExam;
console.log(nextExam);

let winner = null; // no winner yet, on purpose
console.log(winner);
```

- `undefined` means *no value has been given yet*. JavaScript sets it automatically.
- `null` means *empty on purpose*. You set it yourself.

## Watch out: "42" is not 42

A number in quote marks is a **string**, and that changes how `+` behaves.

```js run
console.log(42 + 8);
console.log("42" + 8);
console.log(typeof "42");
```

With two numbers, `+` adds. With a string, `+` **joins** the values together, so `"42" + 8` becomes `"428"`. This is one of the most common beginner bugs, and it is exactly the kind of mistake TypeScript catches for you (you will see that in the TypeScript course).

To turn a string into a number, use `Number()`:

```js run
const typed = "42";
console.log(Number(typed) + 8);
```

## Practice

Create one variable of each type: a string, a number, a boolean, one left `undefined` and one set to `null`. Print each with `typeof`.
