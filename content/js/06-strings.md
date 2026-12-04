---
title: Strings
summary: Join text, use template literals, and work with string length and handy string methods.
quiz:
  - q: "What does `` `Hello, ${name}!` `` do when name is \"Bola\"?"
    options: ["Prints the text exactly as written", "Gives \"Hello, Bola!\"", "Causes an error"]
    answer: 1
    why: Template literals (backticks) replace ${...} with the value inside.
  - q: What is `"school".length`?
    options: ["5", "6", "7"]
    answer: 1
    why: s-c-h-o-o-l is 6 characters.
  - q: What is `"Lagos"[0]`?
    options: ["\"L\"", "\"a\"", "undefined"]
    answer: 0
    why: Positions start at 0, so [0] is the first character.
---

Strings hold text: names, messages, questions, anything made of characters.

## Joining strings

The `+` operator joins strings together. This is called **concatenation**.

```js run
const firstName = "Kemi";
const lastName = "Adeyemi";
console.log(firstName + " " + lastName);
```

## Template literals: the easy way

Joining with `+` gets messy quickly. **Template literals** use backticks `` ` `` and let you drop values straight into the text with `${ }`.

```js run
const name = "Kemi";
const subject = "Chemistry";
const score = 81;

console.log(`${name} scored ${score} in ${subject}.`);
console.log(`Next year she wants ${score + 10}.`);
```

Anything inside `${ }` is worked out first, even calculations. Template literals can also span several lines:

```js run
const receipt = `RECEIPT
Item: Textbook
Price: 3500 naira`;
console.log(receipt);
```

**Tip:** Use template literals whenever you mix text with values. They are easier to read and you are less likely to forget a space.

## String length

Every string knows how many characters it has.

```js run
const password = "lagos2026";
console.log(password.length);
console.log(password.length >= 8 ? "Long enough" : "Too short");
```

## Getting a single character

Characters are numbered starting from **0**.

```js run
const city = "Ibadan";
console.log(city[0]);
console.log(city[1]);
console.log(city[city.length - 1]); // the last character
```

## Useful string methods

A **method** is an action a value can perform. You call it with a dot and brackets.

```js run
const text = "  JavaScript is Fun  ";

console.log(text.toUpperCase());
console.log(text.toLowerCase());
console.log(text.trim());              // removes spaces at both ends
console.log(text.includes("Fun"));     // does it contain "Fun"?
console.log(text.trim().startsWith("Java"));
console.log(text.replace("Fun", "Powerful"));
```

**Note:** String methods never change the original string. They give you back a **new** string. If you want to keep the result, store it in a variable.

## Cutting out part of a string

`slice(start, end)` returns the characters from `start` up to, but not including, `end`.

```js run
const course = "Computer Science";
console.log(course.slice(0, 8));
console.log(course.slice(9));
```

## Splitting a string into pieces

```js run
const subjects = "Maths,English,Biology";
console.log(subjects.split(","));
```

`split` gives you an **array** (a list). You will learn all about arrays soon.

## Practice

Store a student's full name in one variable. Print it in capital letters, print how many characters it has, and print only the first name using `split(" ")`.
