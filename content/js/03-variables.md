---
title: Variables
summary: Store values with let and const, give them good names, and update them as your program runs.
quiz:
  - q: Which keyword should you use for a value that will never be reassigned?
    options: ["let", "const", "var"]
    answer: 1
    why: const creates a variable that cannot be reassigned. Use it by default.
  - q: Which is a valid variable name?
    options: ["`2ndPlace`", "`first-name`", "`firstName`"]
    answer: 2
    why: Names cannot start with a number or contain dashes. firstName (camelCase) is the usual style.
  - q: "After `let score = 10; score = score + 5;`, what is `score`?"
    options: ["10", "15", "score + 5"]
    answer: 1
    why: The right side is worked out first (10 + 5) and the result is stored back in score.
---

A **variable** is a named box that holds a value. You put a value in, give the box a name, and use the name later instead of repeating the value.

## Creating variables with `let` and `const`

```js run
let studentName = "Amina";
const schoolName = "Lagos Model College";

console.log(studentName);
console.log(schoolName);
```

- `let` creates a variable whose value **can change** later.
- `const` creates a variable that **cannot be reassigned**. "const" is short for *constant*.

## Changing a variable

Use `=` to give a `let` variable a new value. Notice you do not write `let` again.

```js run
let score = 50;
console.log("Start:", score);

score = 65;
console.log("After the test:", score);

score = score + 10; // take the current score, add 10, store it back
console.log("After bonus marks:", score);
```

**Remember:** In programming, `=` means *store this value*, not *is equal to*. `score = score + 10` makes perfect sense: work out the right side, then store it in `score`.

## What happens if you change a `const`?

```js
const pi = 3.14;
pi = 3; // TypeError: Assignment to constant variable.
```

JavaScript stops with an error. That is a good thing: `const` protects values that should never change by accident.

**Tip:** Use `const` by default. Only switch to `let` when you know the value needs to change. This makes your code easier to read, because anyone can see which values stay fixed.

## Naming rules

Variable names:

- can contain letters, numbers, `_` and `$`
- **cannot start with a number** (`2ndPlace` is not allowed)
- cannot contain spaces or dashes (`first-name` is not allowed)
- are case-sensitive: `age` and `Age` are two different variables
- cannot be reserved words such as `let`, `if` or `function`

JavaScript programmers write multi-word names in **camelCase**: the first word lowercase, then a capital letter for each new word.

```js run
const firstName = "Tunde";
const numberOfSubjects = 9;
const isRegistered = true;

console.log(firstName, numberOfSubjects, isRegistered);
```

## Choose names that explain themselves

```js run
// Hard to understand
const x = 2500;
const y = 4;
console.log(x * y);

// Easy to understand
const ticketPrice = 2500;
const numberOfTickets = 4;
console.log(ticketPrice * numberOfTickets);
```

Both print the same number, but the second version tells you what the number *means*.

## What about `var`?

You will see `var` in older code and tutorials. It is the original way to create variables, but it has some confusing behaviour. Modern JavaScript uses `let` and `const`, and so will we.

## Practice

Create variables for your name, your age and your favourite subject. Print a sentence that uses all three. Then change your age with a `let` variable and print it again.
