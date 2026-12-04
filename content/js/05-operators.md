---
title: Operators
summary: Arithmetic, comparison and logical operators, and why === is safer than ==.
quiz:
  - q: What is `17 % 5`?
    options: ["3.4", "2", "3"]
    answer: 1
    why: "% gives the remainder: 17 divided by 5 is 3 remainder 2."
  - q: What does `5 === "5"` give?
    options: ["true", "false"]
    answer: 1
    why: === checks the type too. A number is not a string, so the answer is false.
  - q: What is `true && false`?
    options: ["true", "false"]
    answer: 1
    why: "&& (AND) is only true when both sides are true."
---

**Operators** are the symbols that do work on values: adding, comparing, combining.

## Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 3` | `10` |
| `-` | subtract | `7 - 3` | `4` |
| `*` | multiply | `7 * 3` | `21` |
| `/` | divide | `7 / 2` | `3.5` |
| `%` | remainder | `7 % 3` | `1` |
| `**` | power | `2 ** 3` | `8` |

```js run
const price = 1200;
const quantity = 3;
console.log("Total:", price * quantity);
console.log("Split between 2:", (price * quantity) / 2);
console.log("17 % 5 =", 17 % 5);
console.log("2 to the power 10 =", 2 ** 10);
```

The **remainder** operator `%` is surprisingly useful. For example, a number is even when dividing by 2 leaves no remainder:

```js run
console.log(10 % 2); // 0, so 10 is even
console.log(7 % 2);  // 1, so 7 is odd
```

## Shortcuts for updating a variable

```js run
let balance = 5000;
balance += 2000; // same as balance = balance + 2000
console.log(balance);
balance -= 1500; // same as balance = balance - 1500
console.log(balance);

let count = 0;
count++; // add 1
count++;
console.log(count);
```

## Comparison operators

Comparisons ask a question and give back a boolean (`true` or `false`).

```js run
const score = 68;
console.log(score > 50);   // greater than
console.log(score >= 70);  // greater than or equal to
console.log(score < 40);   // less than
console.log(score === 68); // equal to
console.log(score !== 68); // not equal to
```

## Always use `===`, not `==`

JavaScript has two "equals" checks:

- `===` (strict) checks the value **and** the type
- `==` (loose) tries to convert the types first, which gives surprising results

```js run
console.log(5 === 5);
console.log(5 === "5");
console.log(5 == "5");
console.log(0 == "");
```

`0 == ""` is `true`, which makes no sense. Stick to `===` and `!==` and you will avoid a whole family of bugs.

## Logical operators

Logical operators combine true/false values:

| Operator | Name | True when... |
|---|---|---|
| `&&` | AND | both sides are true |
| `\|\|` | OR | at least one side is true |
| `!` | NOT | flips true to false and false to true |

```js run
const age = 17;
const hasId = true;

console.log("Can register:", age >= 16 && hasId);
console.log("Discount:", age < 18 || age > 65);
console.log("Not registered:", !hasId);
```

## Order of operations

JavaScript follows the same rules as maths: brackets first, then `*` and `/`, then `+` and `-`.

```js run
console.log(2 + 3 * 4);
console.log((2 + 3) * 4);
```

**Tip:** When in doubt, add brackets. They make your intention clear to anyone reading the code.

## Practice

A student scored 45, 72 and 88 in three tests. Calculate the total and the average, then print whether the average is at least 60.
