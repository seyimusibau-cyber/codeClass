---
title: Output and Comments
summary: Print several values at once, write clear output, and leave notes for yourself with comments.
quiz:
  - q: Which line is a comment that JavaScript will ignore?
    options: ["`console.log(\"hi\")`", "`// this is a note`", "`print(\"hi\")`"]
    answer: 1
    why: Anything after // on a line is a comment.
  - q: What does `console.log("Total:", 10 + 5)` print?
    options: ["Total: 10 + 5", "Total: 15", "Total:,15"]
    answer: 1
    why: Values separated by commas are printed with a space between them, and 10 + 5 is worked out first.
  - q: How do you write a comment that spans several lines?
    options: ["`/* ... */`", "`<!-- ... -->`", "`## ... ##`"]
    answer: 0
    why: /* starts a multi-line comment and */ ends it.
---

## Printing more than one thing

You can give `console.log()` several values separated by commas. It prints them all on one line with spaces in between.

```js run
console.log("Name:", "Chinedu");
console.log("Age:", 16);
console.log("Score:", 72, "out of", 100);
```

## Doing maths in your output

JavaScript works out calculations before printing them.

```js run
console.log("Total cost:", 1500 + 2500);
console.log("Half of 90 is", 90 / 2);
```

## Statements and semicolons

Each instruction in JavaScript is called a **statement**. Statements usually go on their own line and end with a semicolon `;`.

```js run
console.log("First");
console.log("Second");
console.log("Third");
```

JavaScript runs your statements **from top to bottom**, in order. That is why "First" always prints before "Second".

**Note:** JavaScript can often guess where a semicolon belongs if you leave it out, but writing them yourself is a good habit and avoids rare, confusing bugs.

## Comments: notes for humans

A **comment** is text in your code that JavaScript ignores. Comments explain *why* the code does something, for other people and for you in three weeks' time.

```js run
// A single-line comment starts with two slashes
console.log("Comments are ignored"); // they can go at the end of a line too

/*
  A multi-line comment starts with slash-star
  and ends with star-slash.
*/
console.log("Only the code runs");
```

Comments are also useful for switching code off while you test something:

```js run
console.log("This line runs");
// console.log("This line is switched off");
```

## Good comments vs bad comments

| Bad comment | Good comment |
|---|---|
| `// add 5` above `price + 5` | `// delivery fee is a flat 5 naira` |
| `// loop` | `// check every student's score` |

A good comment explains the *reason*, not what the code obviously already says.

## Practice

In a Try it yourself box, print three lines about yourself: your name, your school and your favourite subject. Add a comment above each line.
