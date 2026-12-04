---
title: Objects and Interfaces
summary: Describe the shape of objects with interface and type, and use optional and readonly properties.
quiz:
  - q: What does an interface describe?
    options: ["How fast an object runs", "The shape of an object: which properties it has and their types", "The order of lines in a file"]
    answer: 1
    why: An interface lists the properties an object must have and their types.
  - q: 'In `interface User { phone?: string }`, the phone property is...'
    options: ["required", "optional", "read-only"]
    answer: 1
    why: The ? makes the property optional.
  - q: What happens if you assign to a readonly property after creating the object?
    options: ["It works normally", "TypeScript reports an error"]
    answer: 1
    why: readonly properties can only be set when the object is created.
---

Most real data is made of objects: a student, a product, a bank transaction. TypeScript lets you describe exactly what those objects look like.

## Describing an object with `interface`

An **interface** gives a name to the *shape* of an object.

```ts run
interface Student {
  name: string;
  age: number;
  className: string;
}

const ada: Student = { name: "Ada", age: 16, className: "SS2" };
console.log(`${ada.name} is in ${ada.className}`);
```

Now TypeScript checks every `Student` you create: missing properties, extra properties, wrong types and typos are all caught.

```ts error
interface Student {
  name: string;
  age: number;
  className: string;
}

const bayo: Student = { name: "Bayo", age: "fifteen", className: "SS1" };
const chika: Student = { name: "Chika", age: 17 };
console.log(bayo.clasName);
```

Look at the last error: TypeScript even suggests the property you probably meant.

## Optional properties

Add `?` for properties that may be missing.

```ts run
interface Contact {
  name: string;
  email: string;
  phone?: string;
}

const c1: Contact = { name: "Tolu", email: "tolu@example.com" };
const c2: Contact = { name: "Emeka", email: "emeka@example.com", phone: "0803 000 0000" };

for (const c of [c1, c2]) {
  console.log(`${c.name}: ${c.phone ?? "no phone number"}`);
}
```

`??` gives a fallback value when the left side is `null` or `undefined`.

## Readonly properties

```ts error
interface Payment {
  readonly id: string;
  amount: number;
}

const p: Payment = { id: "TXN-001", amount: 5000 };
p.amount = 4500;
p.id = "TXN-999";
```

A payment's amount might be corrected, but its ID should never change. `readonly` makes TypeScript enforce that.

## Interfaces with methods

```ts run
interface BankAccount {
  owner: string;
  balance: number;
  deposit(amount: number): number;
}

const account: BankAccount = {
  owner: "Chioma",
  balance: 2000,
  deposit(amount) {
    this.balance += amount;
    return this.balance;
  },
};

console.log(account.deposit(3000));
```

## Using interfaces in functions

This is where interfaces pay off: functions that accept objects become safe and self-documenting.

```ts run
interface Product {
  name: string;
  price: number;
  quantity: number;
}

function totalCost(items: Product[]): number {
  return items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

const cart: Product[] = [
  { name: "Notebook", price: 600, quantity: 3 },
  { name: "Pen", price: 150, quantity: 5 },
];

console.log(`Total: ${totalCost(cart)} naira`);
```

## `type` aliases

You can also name an object shape with `type`. For objects, `type` and `interface` are nearly interchangeable.

```ts run
type Point = { x: number; y: number };

const start: Point = { x: 0, y: 0 };
console.log(start);
```

**Tip:** A simple rule: use `interface` for object shapes, and `type` for everything else (unions, tuples and combinations), which you will meet in the next lesson.

## Extending an interface

One interface can build on another with `extends`.

```ts run
interface Person {
  name: string;
}

interface Teacher extends Person {
  subject: string;
}

const t: Teacher = { name: "Mrs Bello", subject: "Chemistry" };
console.log(`${t.name} teaches ${t.subject}`);
```

## Practice

Create an interface `Book` with a title, author, year and an optional `isbn`. Write a function that takes a `Book[]` and returns the titles of books published after 2010.
