---
title: 'Objects'
summary: 'Group related values into objects, read and update properties, add methods, and loop over keys.'
quiz:
  - q: "Given `const s = { name: \"Ife\", age: 15 }`, how do you read the name?"
    options: ["`s(name)`", "`s.name`", "`s[0]`"]
    answer: 1
    why: 'Dot notation reads a property by its name.'
  - q: 'What is a method?'
    options: ["A function stored as a property of an object", "A type of loop", "A variable that cannot change"]
    answer: 0
    why: 'When a property''s value is a function, we call it a method.'
  - q: 'What does `Object.keys({ a: 1, b: 2 })` return?'
    options: ["[1, 2]", "[\"a\", \"b\"]", "2"]
    answer: 1
    why: 'Object.keys gives you an array of the property names.'
---

Arrays are great for lists. But what about one student who has a name, an age, a class and some scores? For values that **belong together**, JavaScript uses **objects**.

## Creating an object

An object is a set of **key: value** pairs inside curly braces.

```js run
const student = {
  name: "Ifeoma",
  age: 15,
  className: "SS2",
  isPrefect: true,
};

console.log(student);
```

Each `key: value` pair is called a **property**. The keys are like labels on the boxes.

## Reading properties

```js run
const student = { name: "Ifeoma", age: 15, className: "SS2" };

console.log(student.name);       // dot notation
console.log(student["className"]); // bracket notation
console.log(student.phone);       // a property that does not exist
```

Use **dot notation** most of the time. Bracket notation is useful when the key is stored in a variable:

```js run
const student = { name: "Ifeoma", age: 15 };
const field = "age";
console.log(student[field]);
```

## Changing and adding properties

```js run
const student = { name: "Ifeoma", age: 15 };

student.age = 16;            // change
student.school = "Queen's College"; // add a new one
delete student.name;         // remove one

console.log(student);
```

## Objects inside objects, and arrays inside objects

Real data is often nested. Read it by chaining dots and brackets.

```js run
const student = {
  name: "Musa",
  scores: [78, 64, 85],
  address: { city: "Kano", state: "Kano" },
};

console.log(student.scores[0]);
console.log(student.address.city);
console.log(`${student.name} lives in ${student.address.city}.`);
```

## Methods: functions inside objects

A property can hold a function. Then it is called a **method**. Inside a method, `this` refers to the object itself.

```js run
const account = {
  owner: "Chioma",
  balance: 5000,
  deposit(amount) {
    this.balance += amount;
    return this.balance;
  },
};

account.deposit(2500);
console.log(`${account.owner} now has ${account.balance} naira.`);
```

## Looping over an object

```js run
const scores = { Maths: 78, English: 64, Physics: 85 };

for (const subject in scores) {
  console.log(`${subject}: ${scores[subject]}`);
}

console.log(Object.keys(scores));
console.log(Object.values(scores));
```

## Arrays of objects

This is how most real data looks: a list of things, where each thing is an object.

```js run
const classList = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 57 },
  { name: "Chika", score: 91 },
];

for (const s of classList) {
  console.log(`${s.name}: ${s.score}`);
}
```

In the next lesson you will learn powerful array methods that make working with lists like this much easier.

## Practice

Create an object for your favourite phone with properties for brand, model, price and storage. Add a method `describe()` that returns a sentence about the phone, then print it.
