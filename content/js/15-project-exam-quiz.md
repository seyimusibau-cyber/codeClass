---
title: "Project: Exam Practice Quiz"
summary: Use everything from the course to build a past-questions quiz that marks answers and reports a grade by subject.
quiz:
  - q: In our quiz, why is `answer` stored as a number like 2 instead of the text of the answer?
    options: ["Numbers use less memory", "It is the index of the correct option in the options array", "Text answers are not allowed in JavaScript"]
    answer: 1
    why: Storing the position lets us compare it directly with the option the student picked.
  - q: Which array method did we use to count the total correct answers?
    options: ["filter", "sort", "push"]
    answer: 0
    why: We filtered the results down to the correct ones and took the length.
---

Time to build something real. You will write a quiz program for exam practice, the kind of tool that helps students revise past questions for WAEC, JAMB or university exams. It uses variables, arrays, objects, functions, loops, conditions and array methods: everything from this course.

## Step 1: The question bank

Each question is an object. All the questions go in an array.

```js
const questions = [
  { subject: "Mathematics", text: "Simplify 2^3 x 2^2", options: ["2^5", "2^6", "4^5", "2^1"], answer: 0 },
  { subject: "Biology", text: "Which organelle is the powerhouse of the cell?", options: ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], answer: 2 },
  { subject: "Physics", text: "What is the SI unit of force?", options: ["Joule", "Newton", "Watt", "Pascal"], answer: 1 },
  { subject: "Mathematics", text: "What is 15% of 200?", options: ["15", "20", "30", "45"], answer: 2 },
  { subject: "English", text: "Choose the correctly spelt word.", options: ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], answer: 1 },
];
```

`answer` is the **index** of the correct option. Arrays start at 0, so `answer: 2` means the third option.

## Step 2: Marking and grading functions

```js
function checkAnswer(question, choice) {
  return question.answer === choice;
}

function getGrade(percent) {
  if (percent >= 75) return "A";
  if (percent >= 60) return "B";
  if (percent >= 50) return "C";
  return "F";
}
```

## Step 3: The complete program

Here is the whole quiz. It marks a student's answers, shows which questions were wrong with the correct answer, works out the grade, and breaks the score down by subject. Press **Try it yourself** and change the student's choices to see different results.

```js run
const questions = [
  { subject: "Mathematics", text: "Simplify 2^3 x 2^2", options: ["2^5", "2^6", "4^5", "2^1"], answer: 0 },
  { subject: "Biology", text: "Which organelle is the powerhouse of the cell?", options: ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], answer: 2 },
  { subject: "Physics", text: "What is the SI unit of force?", options: ["Joule", "Newton", "Watt", "Pascal"], answer: 1 },
  { subject: "Mathematics", text: "What is 15% of 200?", options: ["15", "20", "30", "45"], answer: 2 },
  { subject: "English", text: "Choose the correctly spelt word.", options: ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], answer: 1 },
];

function checkAnswer(question, choice) {
  return question.answer === choice;
}

function getGrade(percent) {
  if (percent >= 75) return "A";
  if (percent >= 60) return "B";
  if (percent >= 50) return "C";
  return "F";
}

// The student's picks, one per question (0 = first option)
const studentChoices = [0, 2, 3, 2, 0];

// 1. Mark every question
const results = questions.map((q, i) => ({
  ...q,
  choice: studentChoices[i],
  correct: checkAnswer(q, studentChoices[i]),
}));

// 2. Show the corrections
for (const r of results) {
  if (!r.correct) {
    console.log(`Wrong: ${r.text}`);
    console.log(`  You chose "${r.options[r.choice]}", the answer is "${r.options[r.answer]}"`);
  }
}

// 3. Overall score and grade
const score = results.filter((r) => r.correct).length;
const percent = Math.round((score / questions.length) * 100);
console.log(`\nScore: ${score}/${questions.length} (${percent}%), Grade ${getGrade(percent)}`);

// 4. Score by subject
const bySubject = results.reduce((acc, r) => {
  acc[r.subject] = acc[r.subject] || { right: 0, total: 0 };
  acc[r.subject].total++;
  if (r.correct) acc[r.subject].right++;
  return acc;
}, {});

console.log("\nBy subject:");
for (const [subject, s] of Object.entries(bySubject)) {
  console.log(`  ${subject}: ${s.right}/${s.total}`);
}
```

## How it works

1. **`map`** turns each question into a result object. `...q` (the *spread* operator) copies all the question's properties, then we add the student's `choice` and whether it was `correct`.
2. A **`for...of`** loop with an **`if`** prints a correction for every wrong answer, using the indexes to look up the option text.
3. **`filter`** keeps the correct results, and `.length` counts them.
4. **`reduce`** builds an object that counts right answers per subject, and **`Object.entries`** lets us loop over it.

## Make it your own

1. **Add ten real questions** from a past paper in your favourite subject.
2. **Shuffle the questions** so every session is different. (Search for "Fisher-Yates shuffle".)
3. **Turn it into a web page** using what you learned in the DOM lesson: show one question at a time with a button for each option.
4. **Save the best score** in the browser with `localStorage.setItem("best", score)`.

## You finished the JavaScript course!

You can now write real programs with variables, conditions, loops, functions, arrays, objects, the DOM and asynchronous code. That is the foundation every JavaScript developer builds on.

**Next step:** the TypeScript course. You will take this exact quiz and add **types**, and watch TypeScript catch bugs that JavaScript lets slip through silently.
