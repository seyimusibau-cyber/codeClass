---
title: Loops
summary: Repeat code with for, while and for...of loops, and control them with break and continue.
quiz:
  - q: How many times does `for (let i = 0; i < 3; i++)` run?
    options: ["2", "3", "4"]
    answer: 1
    why: i takes the values 0, 1 and 2, then stops when i < 3 becomes false.
  - q: Which loop is best for going through every item in an array?
    options: ["for...of", "switch", "if"]
    answer: 0
    why: for...of gives you each item of the array in turn.
  - q: What does `continue` do inside a loop?
    options: ["Ends the loop completely", "Skips to the next round of the loop", "Repeats the current round"]
    answer: 1
    why: continue skips the rest of this round and moves on to the next one.
---

A **loop** repeats a block of code. Instead of writing the same line 100 times, you write it once and tell JavaScript how many times to run it.

## The `for` loop

```js run
for (let i = 1; i <= 5; i++) {
  console.log(`Question ${i}`);
}
```

A `for` loop has three parts inside the brackets, separated by semicolons:

1. `let i = 1`: **start**. Create a counter.
2. `i <= 5`: **condition**. Keep looping while this is true.
3. `i++`: **step**. Add 1 to the counter after each round.

## Counting with a loop

Loops are perfect for adding things up.

```js run
let total = 0;
for (let i = 1; i <= 10; i++) {
  total += i;
}
console.log("1 + 2 + ... + 10 =", total);
```

## Times tables

```js run
const n = 7;
for (let i = 1; i <= 12; i++) {
  console.log(`${n} x ${i} = ${n * i}`);
}
```

## The `for...of` loop: one item at a time

When you have a list of things, `for...of` hands you each item in turn. You will use this all the time with arrays.

```js run
const subjects = ["Maths", "English", "Physics", "Biology"];

for (const subject of subjects) {
  console.log(`Revising ${subject}...`);
}
```

## The `while` loop

A `while` loop keeps going as long as its condition is true. Use it when you do not know in advance how many rounds you need.

```js run
let savings = 0;
let weeks = 0;

while (savings < 10000) {
  savings += 1500; // save 1500 naira a week
  weeks++;
}
console.log(`It takes ${weeks} weeks to save ${savings} naira.`);
```

**Watch out:** If the condition never becomes false, the loop runs forever and your program freezes. Always make sure something inside the loop moves it towards the end.

## `break`: stop early

```js run
const scores = [45, 62, 38, 91, 70];

for (const score of scores) {
  if (score > 90) {
    console.log("Found a score above 90:", score);
    break; // no need to keep looking
  }
}
```

## `continue`: skip this round

```js run
for (let i = 1; i <= 10; i++) {
  if (i % 2 !== 0) {
    continue; // skip odd numbers
  }
  console.log(i);
}
```

## Practice

Use a loop to print every number from 1 to 20. For multiples of 3 print "Fizz" instead of the number, for multiples of 5 print "Buzz", and for multiples of both print "FizzBuzz". This is a classic interview question!
