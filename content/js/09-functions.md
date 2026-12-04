---
title: Functions
summary: Package code into reusable functions with parameters and return values, and write arrow functions.
quiz:
  - q: What does `return` do in a function?
    options: ["Prints a value", "Sends a value back to the code that called the function", "Restarts the function"]
    answer: 1
    why: return hands a result back. console.log only prints it.
  - q: "Given `function add(a, b) { return a + b; }`, what is `add(2, 3)`?"
    options: ["\"23\"", "5", "undefined"]
    answer: 1
    why: The arguments 2 and 3 become a and b, and a + b is returned.
  - q: Which is an arrow function?
    options: ["`const double = (n) => n * 2;`", "`function => double(n)`", "`double(n) -> n * 2`"]
    answer: 0
    why: Arrow functions use => between the parameters and the body.
---

A **function** is a named block of code that does one job. You write it once and **call** it as many times as you like. Functions are the most important building block in programming.

## Declaring and calling a function

```js run
function greet() {
  console.log("Welcome to CodeClass!");
}

greet();
greet();
```

Writing the function only *defines* it. Nothing happens until you **call** it with its name and brackets: `greet()`.

## Parameters: giving a function inputs

```js run
function greet(name) {
  console.log(`Welcome to CodeClass, ${name}!`);
}

greet("Femi");
greet("Zainab");
```

`name` is a **parameter**: a placeholder. The values you pass in (`"Femi"`, `"Zainab"`) are called **arguments**.

## Return values: getting a result back

`return` sends a value back to wherever the function was called. This is how functions calculate things for you.

```js run
function average(a, b, c) {
  return (a + b + c) / 3;
}

const result = average(70, 85, 64);
console.log("Average:", result);
console.log("Rounded:", Math.round(result));
```

**Remember:** `console.log` only *shows* a value. `return` *gives it back* so the rest of your program can use it. A function without `return` gives back `undefined`.

## Functions make code reusable

```js run
function getGrade(score) {
  if (score >= 75) return "A";
  if (score >= 60) return "B";
  if (score >= 50) return "C";
  return "F";
}

console.log(getGrade(82));
console.log(getGrade(55));
console.log(getGrade(31));
```

As soon as `return` runs, the function stops. That is why we do not need `else` here.

## Default parameters

```js run
function orderData(gigabytes = 1) {
  return `You ordered ${gigabytes}GB of data.`;
}

console.log(orderData(5));
console.log(orderData());
```

## Arrow functions

Arrow functions are a shorter way to write functions. You will see them everywhere in modern JavaScript.

```js run
const square = (n) => n * n;
const add = (a, b) => a + b;
const sayHi = () => console.log("Hi!");

console.log(square(9));
console.log(add(4, 6));
sayHi();
```

When an arrow function's body is a single expression, its result is returned automatically, so you do not need `return` or curly braces.

## Scope: where variables live

A variable created inside a function only exists inside that function.

```js run
function makeMessage() {
  const message = "I only exist inside makeMessage";
  return message;
}

console.log(makeMessage());
console.log(typeof message); // message does not exist out here
```

This is a good thing: each function keeps its own variables to itself, so different parts of a program cannot accidentally interfere with each other.

## Practice

Write a function `toNaira(dollars, rate)` that converts dollars to naira and returns the result. Then write an arrow function `isEven(n)` that returns `true` for even numbers.
