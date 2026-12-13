---
title: Testing Your Code
summary: Use Node's built-in test tool to check your code every time you change it.
quiz:
  - q: Why write tests?
    options: ["They make code run faster", "They tell you when a change breaks something", "Node will not start without them"]
    answer: 1
    why: You can change code with confidence, because the tests check the old behaviour still works.
  - q: Which is the most useful thing to test?
    options: ["The edges, such as empty, zero and very large", "Only the normal case", "The colour of the output"]
    answer: 0
    why: Most bugs hide at the edges.
  - q: You find a bug. What is a good first step?
    options: ["Delete the tests", "Ignore it", "Write a test that fails because of it, then fix the code"]
    answer: 2
    why: The test proves the bug is fixed, and stops it coming back.
---

You change one line, and something far away breaks. **Tests** are small programs that check your code for you. Node has a test tool built in.

## Your first test

```node
import { test } from "node:test";
import assert from "node:assert/strict";
import { grade } from "./grade.mjs";

test("80 is an A", () => {
  assert.equal(grade(80), "A");
});
```

Save it as `grade.test.mjs`, then run:

```bash
node --test
```

Node finds every file with `test` in its name and tells you what passed.

## What does assert do?

It stays quiet when things are right, and complains when they are not:

```node run
import assert from "node:assert/strict";

function grade(score) {
  if (score >= 70) return "A";
  if (score >= 50) return "B";
  return "C";
}

assert.equal(grade(80), "A");
assert.equal(grade(70), "A");         // exactly on the line
assert.equal(grade(69), "B");
assert.deepEqual([80, 55, 20].map(grade), ["A", "B", "C"]);
console.log("All correct");

try {
  assert.equal(grade(50), "C");
} catch (error) {
  console.log("Expected", error.expected, "but got", error.actual);
}
```

| Check | Use it for |
|---|---|
| `assert.equal(a, b)` | numbers, text, true or false |
| `assert.deepEqual(a, b)` | arrays and objects |
| `assert.throws(fn)` | code that should stop with an error |
| `assert.rejects(promise)` | async code that should fail |

## Think about the edges

Suppose a function works out an average. The normal case is easy. What about an empty list?

```node run
const average = (numbers) => numbers.reduce((a, b) => a + b, 0) / numbers.length;

console.log(average([10, 20]));
console.log(average([]));
```

`NaN` means "not a number". On a web page that looks terrible. Decide what **should** happen, write a test for it, then fix the code:

```node run
import assert from "node:assert/strict";

function average(numbers) {
  if (numbers.length === 0) return null;
  return numbers.reduce((a, b) => a + b, 0) / numbers.length;
}

assert.equal(average([10, 20]), 15);
assert.equal(average([]), null);
assert.equal(average([7]), 7);
console.log("All correct");
```

Good edges to try: empty, one item, zero, negative, very large, the wrong type.

## Test before you share

Add this to `package.json`, and `npm test` runs everything:

```json
{
  "scripts": {
    "test": "node --test"
  }
}
```

Services such as GitHub Actions can run your tests each time someone pushes code. Then a mistake is found before it reaches your users.

## Practice

Write a function that gives a 10% discount on orders over ₦20,000. Test ₦19,999, ₦20,000, ₦20,001 and zero.
