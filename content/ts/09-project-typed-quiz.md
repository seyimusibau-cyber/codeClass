---
title: "Project: A Type-Safe Exam Quiz"
summary: Rebuild the JavaScript exam quiz in TypeScript and watch types catch the bugs that slipped through before.
quiz:
  - q: 'In the typed quiz, what stops someone writing `subject: "Physic"`?'
    options: ["A runtime check", "The Subject literal union type", "Nothing"]
    answer: 1
    why: Subject only allows the exact listed names, so a typo is a compile error.
  - q: Which bug does TypeScript NOT catch?
    options: ["answer: \"1\" instead of 1", "A misspelled property name", "\"Score: \" + 2 + 1 giving \"Score: 21\""]
    answer: 2
    why: Joining text and numbers is legal TypeScript. Types catch a lot, but not everything.
---

In the JavaScript course you built an exam practice quiz. Now you will rebuild it in TypeScript, using interfaces, literal unions, typed functions and utility types, and see exactly what the types buy you.

## Step 1: Describe the data

Before writing any logic, describe the shapes of your data. This is how professional TypeScript projects start.

```ts
type Subject = "Mathematics" | "English" | "Biology" | "Physics" | "Chemistry";
type Grade = "A" | "B" | "C" | "F";

interface Question {
  subject: Subject;
  text: string;
  options: string[];
  answer: number; // index of the correct option
}

interface Result extends Question {
  choice: number;
  correct: boolean;
}
```

`Result` **extends** `Question`: a result is a question plus the student's choice and whether it was correct.

## Step 2: The complete typed quiz

```ts run
type Subject = "Mathematics" | "English" | "Biology" | "Physics" | "Chemistry";
type Grade = "A" | "B" | "C" | "F";

interface Question {
  subject: Subject;
  text: string;
  options: string[];
  answer: number;
}

interface Result extends Question {
  choice: number;
  correct: boolean;
}

const questions: Question[] = [
  { subject: "Mathematics", text: "Simplify 2^3 x 2^2", options: ["2^5", "2^6", "4^5", "2^1"], answer: 0 },
  { subject: "Biology", text: "Which organelle is the powerhouse of the cell?", options: ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], answer: 2 },
  { subject: "Physics", text: "What is the SI unit of force?", options: ["Joule", "Newton", "Watt", "Pascal"], answer: 1 },
  { subject: "Mathematics", text: "What is 15% of 200?", options: ["15", "20", "30", "45"], answer: 2 },
  { subject: "English", text: "Choose the correctly spelt word.", options: ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], answer: 1 },
];

function checkAnswer(question: Question, choice: number): boolean {
  return question.answer === choice;
}

function getGrade(percent: number): Grade {
  if (percent >= 75) return "A";
  if (percent >= 60) return "B";
  if (percent >= 50) return "C";
  return "F";
}

function markQuiz(qs: Question[], choices: number[]): Result[] {
  return qs.map((q, i) => ({ ...q, choice: choices[i], correct: checkAnswer(q, choices[i]) }));
}

function scoreBySubject(results: Result[]): Partial<Record<Subject, { right: number; total: number }>> {
  const out: Partial<Record<Subject, { right: number; total: number }>> = {};
  for (const r of results) {
    const s = out[r.subject] ?? { right: 0, total: 0 };
    s.total++;
    if (r.correct) s.right++;
    out[r.subject] = s;
  }
  return out;
}

const results = markQuiz(questions, [0, 2, 3, 2, 0]);
const score = results.filter((r) => r.correct).length;
const percent = Math.round((score / questions.length) * 100);

console.log(`Score: ${score}/${questions.length} (${percent}%), Grade ${getGrade(percent)}`);
for (const [subject, s] of Object.entries(scoreBySubject(results))) {
  console.log(`  ${subject}: ${s.right}/${s.total}`);
}
```

It produces the same result as the JavaScript version. The difference shows up when someone makes a mistake.

## Step 3: Break it on purpose

Here are three realistic mistakes: an answer typed as text, a misspelled subject, and a typo in a property name. In JavaScript all three run silently and give wrong results. In TypeScript:

```ts error
type Subject = "Mathematics" | "English" | "Biology" | "Physics" | "Chemistry";

interface Question {
  subject: Subject;
  text: string;
  options: string[];
  answer: number;
}

const questions: Question[] = [
  { subject: "Physics", text: "What is the SI unit of force?", options: ["Joule", "Newton", "Watt", "Pascal"], answer: "1" },
  { subject: "Physic", text: "What is the unit of power?", options: ["Watt", "Volt", "Amp", "Ohm"], answer: 0 },
];

console.log(questions[0].opton);
```

Every mistake is caught before the program runs, with the exact line, and twice TypeScript suggests the fix ("Did you mean...?"). In a real quiz app used by hundreds of students, the first bug alone would have marked correct answers as wrong, and nobody would have known why.

## What TypeScript cannot catch

Types are powerful, but they are not magic:

```ts run
const right = 2;
const bonus = 1;
console.log("Score: " + right + bonus);   // joins as text
console.log(`Score: ${right + bonus}`);   // adds first
```

`"Score: " + 2 + 1` is legal TypeScript, so it compiles and prints `Score: 21`. Logic mistakes like this still need careful thinking and testing. Knowing what your tools *cannot* catch is part of being a good developer.

## Make it your own

1. Add a `year: number` property to `Question` and print the year with each correction.
2. Add a `"D"` grade for 40 to 49. Notice TypeScript will not let `getGrade` return `"D"` until you add it to the `Grade` type.
3. Use `Omit<Question, "answer">` to create the type of a question as shown to students, without the answer.
4. Turn the quiz into a web page, with each question rendered as buttons.

## You finished the TypeScript course!

You can now describe data with interfaces and literal unions, write safe functions, use generics and utility types, and you have seen how types turn silent bugs into clear error messages. Keep building: the best way to learn is to make small projects you actually use, then improve them.
