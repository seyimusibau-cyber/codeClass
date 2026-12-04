---
title: If and Else
summary: Make decisions in your code with if, else if, else, the ternary operator and switch.
quiz:
  - q: "With `score = 55`, what prints?\n\n`if (score >= 70) { console.log(\"A\") } else if (score >= 50) { console.log(\"C\") } else { console.log(\"F\") }`"
    options: ["A", "C", "F"]
    answer: 1
    why: 55 is not >= 70, but it is >= 50, so the else if branch runs.
  - q: 'What does `age >= 18 ? "adult" : "minor"` give when age is 15?'
    options: ["\"adult\"", "\"minor\"", "true"]
    answer: 1
    why: The condition is false, so the value after the colon is used.
  - q: In a switch statement, what does `break` do?
    options: ["Stops the whole program", "Stops running the switch so the next case does not run", "Restarts the switch"]
    answer: 1
    why: Without break, JavaScript keeps running into the next case.
---

Programs need to make decisions: *if the student passed, show a congratulations message, otherwise show revision tips*. In JavaScript, decisions are made with `if`.

## The `if` statement

```js run
const score = 72;

if (score >= 50) {
  console.log("You passed!");
}
```

The code inside the curly braces `{ }` only runs **if** the condition in brackets is `true`.

## `else`: what to do otherwise

```js run
const score = 38;

if (score >= 50) {
  console.log("You passed!");
} else {
  console.log("Keep practising. You can do it next time.");
}
```

## `else if`: more than two choices

JavaScript checks each condition from the top and runs the **first** one that is true.

```js run
const score = 64;

if (score >= 75) {
  console.log("Grade A");
} else if (score >= 60) {
  console.log("Grade B");
} else if (score >= 50) {
  console.log("Grade C");
} else {
  console.log("Grade F");
}
```

**Watch out:** Order matters. If you checked `score >= 50` first, a score of 90 would get a C, because that condition is also true and it would be found first.

## Combining conditions

Use `&&` (and) and `||` (or) to check several things at once.

```js run
const age = 17;
const hasParentalConsent = true;

if (age >= 18 || hasParentalConsent) {
  console.log("You can join the coding club.");
} else {
  console.log("Please bring a consent form.");
}
```

## The ternary operator: a short if/else

For simple choices between two values, the **ternary operator** fits on one line:

```js run
const balance = 1500;
const message = balance >= 2000 ? "Enough for data" : "Top up first";
console.log(message);
```

Read it as: *condition `?` value if true `:` value if false*.

## `switch`: comparing one value to many options

When you compare one value against a list of exact options, `switch` can be tidier than many `else if`s.

```js run
const day = "Saturday";

switch (day) {
  case "Saturday":
  case "Sunday":
    console.log("Weekend: time for a coding project!");
    break;
  case "Friday":
    console.log("Almost the weekend.");
    break;
  default:
    console.log("School day.");
}
```

Each `case` ends with `break`, otherwise JavaScript keeps running into the next case. `default` runs when no case matches. Notice how two cases can share the same code.

## Truthy and falsy values

`if` does not only accept booleans. These values count as **false**: `false`, `0`, `""` (empty string), `null`, `undefined` and `NaN`. Everything else counts as **true**.

```js run
const username = "";

if (username) {
  console.log(`Welcome, ${username}`);
} else {
  console.log("Please enter a username.");
}
```

## Practice

Write a program that takes a temperature in a variable and prints "Hot" above 30, "Warm" from 20 to 30, and "Cool" below 20. Then try changing the temperature to test every branch.
