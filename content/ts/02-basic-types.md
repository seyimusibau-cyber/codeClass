---
title: Basic Types
summary: Annotate variables with string, number and boolean, let TypeScript infer types, and know when to use any and unknown.
quiz:
  - q: 'What type does TypeScript infer for `let city = "Abuja"`?'
    options: ["any", "string", "\"Abuja\""]
    answer: 1
    why: A let variable assigned a string is inferred as string.
  - q: Which type switches type checking OFF for a value?
    options: ["unknown", "any", "never"]
    answer: 1
    why: any lets you do anything with a value, so TypeScript stops protecting you.
  - q: 'Is `let count: number = "ten";` allowed?'
    options: ["Yes", "No, a string is not assignable to number"]
    answer: 1
    why: The annotation says number, so a string is rejected.
---

## Type annotations

You add a type with a colon after the name. This is called a **type annotation**.

```ts run
let studentName: string = "Halima";
let age: number = 16;
let isRegistered: boolean = true;

console.log(studentName, age, isRegistered);
```

The three basic types are the same ones you met in JavaScript: `string`, `number` and `boolean`.

## TypeScript protects your variables

Once a variable has a type, TypeScript will not let you put the wrong kind of value in it.

```ts error
let score: number = 70;
score = "seventy";

let passed: boolean = "yes";
```

## Type inference: you often do not need annotations

When you give a variable a value straight away, TypeScript works out the type for you. This is called **inference**.

```ts error
let city = "Abuja";   // TypeScript infers: string
let population = 3.8; // TypeScript infers: number

city = 42;
```

We never wrote `: string`, but TypeScript still knew `city` holds text.

**Tip:** Let TypeScript infer the type of variables when you assign them immediately. Add annotations where they help: function parameters, return values, and variables created without a value.

## `const` and literal types

A `const` can never change, so TypeScript gives it an even more exact type: the value itself.

```ts run
const subject = "Physics"; // type is "Physics", not just string
let other = "Physics";     // type is string

console.log(typeof subject, typeof other);
```

Both print `string` when the code runs, because types like `"Physics"` exist only while TypeScript checks your code; they are removed from the JavaScript that actually runs. You will see why literal types matter in the lesson on union types.

## Arrays and objects get types too

Inference works for arrays and objects as well. Hover over variables in VS Code or the Playground to see the types TypeScript has worked out.

```ts error
const scores = [72, 58, 91]; // number[]
scores.push("100");

const student = { name: "Halima", age: 16 }; // { name: string; age: number }
student.age = "sixteen";
```

## `any`: the escape hatch

`any` means "this could be anything, do not check it". TypeScript stops protecting you, so bugs slip through again.

```ts run
let data: any = "hello";
data = 42;
data = true;
console.log(data.toUpperCase); // no error, even though booleans have no toUpperCase
```

**Watch out:** Avoid `any`. Every `any` is a hole in your safety net. If you truly do not know a type yet, use `unknown` instead.

## `unknown`: the safe alternative

`unknown` also accepts any value, but TypeScript makes you **check** what it is before you use it.

```ts error
let input: unknown = "42";
console.log(input.toUpperCase());
```

```ts run
let input: unknown = "42";

if (typeof input === "string") {
  console.log(input.toUpperCase()); // safe: we checked it is a string
}
```

## Practice

Declare typed variables for a phone: brand (string), price in naira (number) and whether it is in stock (boolean). Then try assigning a wrong type to each and read the error messages.
