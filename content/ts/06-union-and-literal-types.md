---
title: Union and Literal Types
summary: Allow more than one type with unions, restrict values with literal types, and narrow types safely.
quiz:
  - q: 'What values can a variable of type `"A" | "B" | "C"` hold?'
    options: ["Any string", "Only \"A\", \"B\" or \"C\"", "Any letter"]
    answer: 1
    why: A union of literal types allows exactly those values and nothing else.
  - q: 'With `id: string | number`, why does `id.toUpperCase()` fail?'
    options: ["Strings have no toUpperCase", "id might be a number, and numbers have no toUpperCase", "Unions cannot have methods"]
    answer: 1
    why: TypeScript only allows what is safe for EVERY type in the union, until you narrow it.
  - q: What is narrowing?
    options: ["Making a variable name shorter", "Checking a value so TypeScript knows its more specific type in that block", "Deleting a type"]
    answer: 1
    why: After a check like typeof x === "string", TypeScript treats x as a string inside that block.
---

## Union types: this OR that

Sometimes a value can legitimately be more than one type. A **union type** uses `|` (meaning "or") to allow several.

```ts run
let studentId: string | number;

studentId = "LAG-2026-114";
console.log(studentId);

studentId = 114;
console.log(studentId);
```

## Literal types: exact values only

A **literal type** is a type that allows one exact value. Combine several with `|` and you get a precise list of allowed values.

```ts run
type Grade = "A" | "B" | "C" | "D" | "F";
type ClassLevel = "JSS1" | "JSS2" | "JSS3" | "SS1" | "SS2" | "SS3";

let myGrade: Grade = "B";
let myClass: ClassLevel = "SS2";
console.log(myGrade, myClass);
```

Now typos and invalid values are impossible:

```ts error
type Grade = "A" | "B" | "C" | "D" | "F";
type ClassLevel = "JSS1" | "JSS2" | "JSS3" | "SS1" | "SS2" | "SS3";

let myGrade: Grade = "E";
let myClass: ClassLevel = "SS4";
```

**Tip:** Literal unions are one of TypeScript's most useful features. Anywhere you would use a fixed set of strings (statuses, categories, roles, days) use a literal union and TypeScript will check every use.

## Narrowing: checking which type you have

With a union, TypeScript only lets you do things that are safe for **every** member of the union.

```ts error
function formatId(id: string | number) {
  return id.toUpperCase();
}
```

`id` might be a number, and numbers have no `toUpperCase`. To fix it, **check** the type first. Inside each branch, TypeScript knows the exact type. This is called **narrowing**.

```ts run
function formatId(id: string | number): string {
  if (typeof id === "string") {
    return id.toUpperCase(); // here id is a string
  }
  return `ID-${id.toString().padStart(5, "0")}`; // here id is a number
}

console.log(formatId("lag-114"));
console.log(formatId(42));
```

## Narrowing `null` and `undefined`

With strict mode on, TypeScript knows when a value might be missing and makes you check before using it.

```ts error
function shout(message: string | undefined) {
  return message.toUpperCase();
}
```

```ts run
function shout(message: string | undefined): string {
  if (!message) return "(nothing to say)";
  return message.toUpperCase();
}

console.log(shout("we won the hackathon"));
console.log(shout(undefined));
```

This catches the famous "Cannot read properties of undefined" crash before it ever happens.

## Discriminated unions

A powerful pattern: a union of object types that each have a common property with a different literal value. That property tells TypeScript which shape you have.

```ts run
type Payment =
  | { method: "card"; cardLast4: string }
  | { method: "transfer"; bankName: string }
  | { method: "cash" };

function describe(p: Payment): string {
  switch (p.method) {
    case "card":
      return `Card ending ${p.cardLast4}`;
    case "transfer":
      return `Bank transfer from ${p.bankName}`;
    case "cash":
      return "Cash payment";
  }
}

console.log(describe({ method: "card", cardLast4: "4821" }));
console.log(describe({ method: "transfer", bankName: "GTBank" }));
console.log(describe({ method: "cash" }));
```

Inside `case "card"`, TypeScript knows `p` has `cardLast4`. Trying to read `p.bankName` there would be an error. If you later add a new payment method and forget to handle it, TypeScript can tell you.

## Practice

Create a type `TrafficLight = "red" | "amber" | "green"` and a function that returns what a driver should do for each colour. Then try calling it with `"blue"` and read the error.
