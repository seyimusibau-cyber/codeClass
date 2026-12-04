---
title: TypeScript Introduction
summary: What TypeScript is, why developers use it, and how it catches mistakes before your code runs.
quiz:
  - q: What is TypeScript?
    options: ["A completely different language from JavaScript", "JavaScript with types added", "A JavaScript framework like React"]
    answer: 1
    why: TypeScript is a superset of JavaScript. All JavaScript is valid TypeScript, plus you can add types.
  - q: When does TypeScript report type errors?
    options: ["Before the code runs, while you write or compile it", "Only after users report a bug", "Never, it only runs code faster"]
    answer: 0
    why: The TypeScript compiler checks your code before it runs.
  - q: What do browsers and Node.js actually run?
    options: ["TypeScript directly", "The JavaScript that TypeScript compiles to"]
    answer: 1
    why: TypeScript is compiled (turned) into plain JavaScript, and that is what runs.
---

**TypeScript** is JavaScript with **types**. You write normal JavaScript, and you can also say what *kind* of value each variable, parameter and return value should hold. A tool called the TypeScript compiler checks your code against those types **before it runs**, then turns it into plain JavaScript.

TypeScript was created by Microsoft and is now used by most large JavaScript projects, including VS Code, Slack, Airbnb and many Nigerian fintechs.

## Why bother with types?

JavaScript is forgiving. That sounds nice, but it means many mistakes run silently and give wrong answers. Look at this JavaScript:

```js run
function addMarks(current, bonus) {
  return current + bonus;
}

console.log(addMarks(60, 5));
console.log(addMarks(60, "5")); // the bonus came from a form, so it is text
```

The second line prints `605` instead of `65`. No error, no warning: a student just got a score of 605 out of 100.

Now the same function in TypeScript, with types:

```ts error
function addMarks(current: number, bonus: number): number {
  return current + bonus;
}

console.log(addMarks(60, "5"));
```

TypeScript refuses to compile it and points at the exact line. The bug is caught while you are writing the code, not after a student complains.

## TypeScript is still JavaScript

Every JavaScript program is already a valid TypeScript program. You add types gradually. When there are no errors, TypeScript produces normal JavaScript:

```ts run
function addMarks(current: number, bonus: number): number {
  return current + bonus;
}

console.log(addMarks(60, 5));
```

The `: number` parts are removed when the code is compiled. They exist only to help you while you write.

## How to run TypeScript

**In your browser, no install:** every example on this site has a **Try it yourself** button. For full type checking with red underlines, you can also paste code into the official **TypeScript Playground** at typescriptlang.org/play.

**On your computer:** install Node.js, then in your project folder:

```bash
npm install typescript
npx tsc --init
npx tsc hello.ts
node hello.js
```

`tsc` is the TypeScript compiler. It checks `hello.ts` and writes `hello.js`, which Node.js runs.

**Tip:** Use VS Code as your editor. It understands TypeScript out of the box and underlines mistakes in red as you type, so you see errors before you even run the compiler.

## Before you start

This course assumes you know basic JavaScript: variables, functions, arrays and objects. If those are new, take the JavaScript course first.
