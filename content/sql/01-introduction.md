---
title: SQL Introduction
summary: What a database is, what SQL does, and your first question to a real one.
quiz:
  - q: What is SQL used for?
    options: ["Designing web pages", "Asking questions of a database and changing its data", "Drawing charts"]
    answer: 1
    why: SQL is the language most databases understand.
  - q: In a table of students, what is one row?
    options: ["One student", "One fact, such as age", "The whole school"]
    answer: 0
    why: Each row is one record, and each column is one fact about it.
  - q: What does `*` mean in `SELECT * FROM students;`?
    options: ["Multiply", "The first row", "Every column"]
    answer: 2
    why: The star is short for all the columns.
---

A **database** stores information so that many people and programs can use it safely. Your bank balance, your messages and your exam results all live in one.

**SQL** (Structured Query Language) is how you talk to it. Some people say "S-Q-L" and some say "sequel".

## Your first question

Press **Try it yourself**. It runs a real database inside your browser.

```sql run
SELECT * FROM students;
```

That says: "Show me every column from the students table." A question like this is called a **query**.

`NULL` means "no value". We do not know Grace's city.

## The practice database

Every lesson uses the same small school, with three tables. All the people are invented.

```sql run
SELECT * FROM courses;

SELECT * FROM enrolments;
```

| Table | What one row is |
|---|---|
| `students` | One student |
| `courses` | One course |
| `enrolments` | One student taking one course, with a score |

Why three tables and not one big one? If Mrs Bello's name were repeated beside every student she teaches, a spelling mistake would need fixing in many places. Storing each fact **once** keeps the data correct.

## How SQL is written

- End every statement with a semicolon `;`
- Keywords such as `SELECT` are usually in capitals. It works without, but it is easier to read
- Text goes in **single** quotes: `'Lagos'`
- Notes start with two dashes: `-- like this`

```sql run
-- Only two of the columns
SELECT name, city FROM students;
```

**Note:** Every run starts with a fresh database, so you cannot break anything. Experiment!

## Which database is this?

We use **SQLite**, which is inside every phone. Other popular ones are PostgreSQL, MySQL and SQL Server. They share almost everything in this course, with small differences.

## Practice

Show only the `title` and `fee` of every course.
