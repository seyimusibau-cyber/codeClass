---
title: Waiting Well
summary: Promises, async and await, and doing several slow things at the same time.
quiz:
  - q: What does `await` do?
    options: ["Stops the whole computer", "Pauses this function until the promise is finished", "Makes code run faster"]
    answer: 1
    why: Other work can go on while this function waits.
  - q: Three requests take 1 second each. How long does `Promise.all` take?
    options: ["About 1 second", "3 seconds", "9 seconds"]
    answer: 0
    why: They all run at the same time, so you wait only for the slowest.
  - q: You call an async function without `await`. What do you get?
    options: ["The answer", "An error", "A promise"]
    answer: 2
    why: The answer is not ready yet. This is a very common mistake.
---

Servers spend most of their time **waiting**: for a disk, a database or another server. Node is good at this because it can wait for thousands of things at once.

## What order does this print in?

```node run
console.log("1. Order the rice");

setTimeout(() => console.log("3. The rice is ready"), 100);

console.log("2. Lay the table");
```

Node does not stand at the cooker. It starts the timer, carries on, and comes back when it rings.

## async and await

```node run
import { setTimeout as wait } from "node:timers/promises";

async function cook(dish, ms) {
  await wait(ms);
  return dish + " is ready";
}

console.log(await cook("Rice", 50));
console.log(await cook("Beans", 20));
```

- An `async` function always gives back a **promise**: "the answer will come later"
- `await` waits for the promise and gives you the answer

## One by one, or all together?

```node run
import { setTimeout as wait } from "node:timers/promises";

const cook = async (dish) => { await wait(200); return dish; };

let start = Date.now();
await cook("Rice");
await cook("Beans");
await cook("Plantain");
console.log("One by one: about", Math.round((Date.now() - start) / 200) * 200, "ms");

start = Date.now();
const meal = await Promise.all([cook("Rice"), cook("Beans"), cook("Plantain")]);
console.log("Together: about", Math.round((Date.now() - start) / 200) * 200, "ms");
console.log(meal);
```

If the jobs do not depend on each other, start them together with `Promise.all`.

## Handle errors

```node run
async function pay(amount) {
  if (amount <= 0) throw new Error("The amount must be more than zero");
  return "Paid ₦" + amount;
}

try {
  console.log(await pay(500));
  console.log(await pay(-5));
} catch (error) {
  console.log("Payment failed:", error.message);
} finally {
  console.log("Done");
}
```

If one job in `Promise.all` fails, the whole thing fails. To get every result, good and bad, use `Promise.allSettled`:

```node run
const results = await Promise.allSettled([
  Promise.resolve("Lagos: 31°C"),
  Promise.reject(new Error("Abuja: no answer")),
]);
for (const r of results) console.log(r.status, "-", r.value ?? r.reason.message);
```

## The classic mistake

```node run
async function getScore() { return 82; }

const wrong = getScore();
const right = await getScore();
console.log(wrong);
console.log(right);
```

If you see `Promise { ... }` where you expected a value, you forgot `await`.

## Do not wait for ever

```node run
import { setTimeout as wait } from "node:timers/promises";

const slow = wait(5000, "Finally!", { signal: AbortSignal.timeout(100) });
try {
  console.log(await slow);
} catch (error) {
  console.log("Gave up:", error.name);
}
```

`fetch` accepts the same `signal`: `fetch(url, { signal: AbortSignal.timeout(5000) })`.

## Practice

Write an async function that waits a random time and returns a number. Run five at once and print the total.
