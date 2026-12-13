---
title: Adding, Changing and Deleting
summary: INSERT, UPDATE and DELETE, and the habits that stop a disaster.
quiz:
  - q: What happens with `UPDATE students SET city = 'Lagos';`?
    options: ["Only the first student changes", "Every student's city becomes Lagos", "Nothing, it needs a WHERE to run"]
    answer: 1
    why: Without WHERE, it changes every row in the table.
  - q: What should you do before a DELETE?
    options: ["Run a SELECT with the same WHERE and check the rows", "Turn off the computer", "Delete the table first"]
    answer: 0
    why: You see exactly what would be removed before it is gone.
  - q: What does `ROLLBACK` do?
    options: ["Saves the changes", "Deletes the database", "Cancels the changes made since BEGIN"]
    answer: 2
    why: COMMIT keeps the changes, and ROLLBACK throws them away.
---

## Add rows

```sql run
INSERT INTO students (name, city, age)
VALUES ('Ife', 'Ibadan', 18),
       ('John', 'Jos', 20);

SELECT * FROM students WHERE id > 7;
```

We did not give an `id`. The database chose the next numbers for us.

## Change rows

```sql run
UPDATE students
SET city = 'Kano'
WHERE name = 'Grace';

SELECT * FROM students WHERE name = 'Grace';
```

You can use the old value to work out the new one:

```sql run
UPDATE courses SET fee = fee + 1000 WHERE teacher = 'Mrs Bello';

SELECT title, fee FROM courses;
```

## Delete rows

```sql run
DELETE FROM enrolments WHERE score < 40;

SELECT COUNT(*) AS left_over FROM enrolments;
```

## The mistake everyone fears

```sql run
UPDATE students SET city = 'Lagos';

SELECT name, city FROM students;
```

No `WHERE`, so **every** student moved to Lagos. Here you can just press Run again. At work, you could not.

Three habits keep you safe:

1. Write it as a `SELECT` first, and check the rows.
2. Then change `SELECT *` to `DELETE`, or write the `UPDATE` with the same `WHERE`.
3. Look at the number of rows changed. Is it what you expected?

## Transactions: all or nothing

A bank transfer has two steps: take money from one account and add it to another. If the power fails between them, money disappears. A **transaction** makes both happen, or neither.

```sql run
BEGIN;
UPDATE courses SET fee = 0;
SELECT title, fee FROM courses;
ROLLBACK;
SELECT title, fee FROM courses;
```

- `BEGIN` starts the transaction
- `COMMIT` keeps the changes
- `ROLLBACK` cancels them, as if nothing happened

**Tip:** When you change important data by hand, type `BEGIN` first. Check the result, then choose `COMMIT` or `ROLLBACK`.

## Practice

Enrol Hauwa (student 8) in Robotics (course 4) with no score yet. Then show all her enrolments.
