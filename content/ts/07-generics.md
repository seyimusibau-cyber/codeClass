---
title: Generics
summary: Write reusable functions and types that work with any type while keeping full type safety.
quiz:
  - q: 'In `function first<T>(items: T[]): T`, what is `T`?'
    options: ["A fixed type called T", "A type parameter: a placeholder filled in when the function is used", "A variable holding a number"]
    answer: 1
    why: T is a type parameter. Calling first([1, 2]) makes T = number.
  - q: 'Why use a generic instead of `any`?'
    options: ["Generics are faster", "Generics keep track of the real type, so you stay type-safe", "any is not allowed in functions"]
    answer: 1
    why: With any, the type information is lost. A generic remembers it.
  - q: What does `Array<string>` mean?
    options: ["The same as string[]", "An array of arrays", "A string that looks like an array"]
    answer: 0
    why: Array<string> is the generic way of writing string[].
---

Sometimes you write a function that works the same way for many types. **Generics** let you write it once while TypeScript still keeps track of the exact type each time it is used.

## The problem

Here is a function that returns the first item of a list. With `any`, it works for every type, but TypeScript forgets what the type was:

```ts run
function firstAny(items: any[]): any {
  return items[0];
}

const subject = firstAny(["Maths", "English"]);
console.log(subject.toFixed); // no error, but strings have no toFixed: we lost type safety
```

## The generic solution

Add a **type parameter** in angle brackets. `T` is a placeholder that TypeScript fills in each time you call the function.

```ts run
function first<T>(items: T[]): T | undefined {
  return items[0];
}

const subject = first(["Maths", "English"]); // T is string
const score = first([72, 58, 91]);          // T is number

console.log(subject?.toUpperCase());
console.log(score?.toFixed(1));
```

TypeScript worked out `T` from the argument. `subject` is a `string` and `score` is a `number`, so you get full checking:

```ts error
function first<T>(items: T[]): T | undefined {
  return items[0];
}

const score = first([72, 58, 91]);
score?.toUpperCase();
```

**Note:** The `?.` (optional chaining) is needed because the list could be empty, in which case `first` returns `undefined`.

## You have already used generics

`Array<string>` is the generic form of `string[]`. Promises are generic too: `Promise<number>` is a promise that will give you a number.

```ts run
const names: Array<string> = ["Ada", "Bayo"];

async function fetchScore(): Promise<number> {
  return 87;
}

fetchScore().then((s) => console.log(names[0], s));
```

## Generic interfaces

Types can be generic as well. Here is a common pattern for API responses, where the shape is always the same but the data changes:

```ts run
interface ApiResponse<T> {
  success: boolean;
  data: T;
}

interface Student {
  name: string;
  score: number;
}

const one: ApiResponse<Student> = { success: true, data: { name: "Ada", score: 82 } };
const many: ApiResponse<string[]> = { success: true, data: ["Maths", "Physics"] };

console.log(one.data.name, many.data.length);
```

## Constraints: limiting what `T` can be

Sometimes your function needs `T` to have certain properties. Use `extends` to set a **constraint**.

```ts run
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}

console.log(longest("Lagos", "Abuja"));
console.log(longest([1, 2, 3], [4, 5]));
```

`T extends { length: number }` means "T can be any type, as long as it has a numeric `length`". Strings and arrays both qualify; numbers do not:

```ts error
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}

longest(10, 20);
```

## Practice

Write a generic function `last<T>(items: T[]): T | undefined` that returns the final item. Then write a generic `ApiResponse<T>` for a list of products and create a sample value.
