---
title: Utility Types and Enums
summary: Build new types from existing ones with Partial, Pick, Omit and Record, and group constants with enums.
quiz:
  - q: 'What does `Partial<Student>` do?'
    options: ["Deletes the Student type", "Makes every property of Student optional", "Makes every property read-only"]
    answer: 1
    why: Partial turns all properties into optional ones, handy for updates.
  - q: 'Which utility type creates a type with only some chosen properties?'
    options: ["Pick", "Record", "Readonly"]
    answer: 0
    why: Pick<Type, "a" | "b"> keeps only the listed properties.
  - q: 'What does `Record<string, number>` describe?'
    options: ["An array of numbers", "An object whose keys are strings and values are numbers", "A tuple"]
    answer: 1
    why: Record<Keys, Value> describes an object map.
---

TypeScript ships with **utility types**: ready-made tools that build new types from ones you already have, so you do not repeat yourself.

We will use this interface throughout:

```ts
interface Student {
  id: number;
  name: string;
  email: string;
  score: number;
}
```

## `Partial`: everything optional

Perfect for updates, where you only send the fields that changed.

```ts run
interface Student {
  id: number;
  name: string;
  email: string;
  score: number;
}

function updateStudent(student: Student, changes: Partial<Student>): Student {
  return { ...student, ...changes };
}

const ada: Student = { id: 1, name: "Ada", email: "ada@school.ng", score: 70 };
console.log(updateStudent(ada, { score: 85 }));
```

## `Pick` and `Omit`: choose properties

```ts run
interface Student {
  id: number;
  name: string;
  email: string;
  score: number;
}

type PublicProfile = Pick<Student, "name" | "score">; // only these two
type NewStudent = Omit<Student, "id">;               // everything except id

const profile: PublicProfile = { name: "Ada", score: 85 };
const signup: NewStudent = { name: "Bayo", email: "bayo@school.ng", score: 0 };

console.log(profile, signup);
```

`Omit<Student, "id">` is great for forms: the server creates the `id`, so the form should not ask for one.

## `Readonly`: nothing can change

```ts error
interface Student {
  id: number;
  name: string;
}

const saved: Readonly<Student> = { id: 1, name: "Ada" };
saved.name = "Adaeze";
```

## `Record`: objects used as lookup tables

```ts run
type Subject = "Maths" | "English" | "Physics";

const passMarks: Record<Subject, number> = {
  Maths: 50,
  English: 45,
  Physics: 50,
};

console.log(passMarks.English);
```

Because the keys are a literal union, TypeScript makes sure **every** subject has a pass mark:

```ts error
type Subject = "Maths" | "English" | "Physics";

const passMarks: Record<Subject, number> = {
  Maths: 50,
  English: 45,
};
```

## Enums

An **enum** groups related named constants. TypeScript has them as a built-in feature.

```ts run
enum Role {
  Student = "STUDENT",
  Teacher = "TEACHER",
  Admin = "ADMIN",
}

function canEditScores(role: Role): boolean {
  return role === Role.Teacher || role === Role.Admin;
}

console.log(canEditScores(Role.Student));
console.log(canEditScores(Role.Teacher));
```

**Note:** Many TypeScript developers prefer a literal union (`type Role = "STUDENT" | "TEACHER" | "ADMIN"`) instead of an enum, because unions are plain strings at runtime and need no extra code. Both are fine. You will see enums in many real codebases, so it is good to recognise them.

## Practice

Using the `Student` interface, create a type `StudentSummary` with only `name` and `score` using `Pick`, and write a function that turns a `Student[]` into a `StudentSummary[]`.
