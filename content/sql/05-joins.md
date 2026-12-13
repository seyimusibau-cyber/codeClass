---
title: Joining Tables
summary: Bring facts from two or three tables together in one answer.
quiz:
  - q: What does the `ON` part of a join say?
    options: ["Which table is bigger", "How the rows of the two tables match", "Which columns to show"]
    answer: 1
    why: For example, students.id = enrolments.student_id.
  - q: You want every student, even those with no course. Which join?
    options: ["`LEFT JOIN` starting from students", "`JOIN`", "No join can do that"]
    answer: 0
    why: A left join keeps all rows from the first table and fills the gaps with NULL.
  - q: Why write `s.name` and not just `name`?
    options: ["It is faster", "SQL needs a dot", "To show which table the column comes from"]
    answer: 2
    why: It is clear for readers, and needed when both tables have a column with that name.
---

The `enrolments` table only has numbers. Who is student 3? The name is in another table, so we **join** them.

```sql run
SELECT students.name, enrolments.course_id, enrolments.score
FROM students
JOIN enrolments ON enrolments.student_id = students.id
ORDER BY students.name, enrolments.course_id;
```

`ON` explains how rows match: the `student_id` in one table is the `id` in the other.

## Short names

Nobody wants to type full table names all day. Give them a short name:

```sql run
SELECT s.name, c.title, e.score
FROM enrolments AS e
JOIN students AS s ON s.id = e.student_id
JOIN courses  AS c ON c.id = e.course_id
ORDER BY c.title, e.score DESC;
```

That is three tables in one answer, and now a person can read it.

## Who is missing?

Count the names above. Hauwa is not there, and neither is the Robotics course. A normal `JOIN` (also called an **inner join**) only shows rows that match on both sides.

`LEFT JOIN` keeps **every** row from the first table:

```sql run
SELECT s.name, e.course_id
FROM students AS s
LEFT JOIN enrolments AS e ON e.student_id = s.id
WHERE s.id >= 6
ORDER BY s.name;
```

Hauwa is back, with `NULL` because there was nothing to match.

## Find what has no match

This is one of the most useful tricks in SQL: keep everything, then look for the `NULL`s.

```sql run
SELECT c.title AS course_with_no_students
FROM courses AS c
LEFT JOIN enrolments AS e ON e.course_id = c.id
WHERE e.student_id IS NULL;
```

Shops use the same idea to find products nobody bought.

## Join, then group

```sql run
SELECT c.title,
       COUNT(e.student_id) AS students,
       COUNT(e.student_id) * c.fee AS income
FROM courses AS c
LEFT JOIN enrolments AS e ON e.course_id = c.id
GROUP BY c.id, c.title, c.fee
ORDER BY income DESC;
```

We count `e.student_id`, not `*`. Robotics still has one row in the joined table, full of `NULL`s, so `COUNT(*)` would wrongly say 1.

**Watch out:** If you forget the `ON`, some databases match every row with every other row. With 8 students and 4 courses you would get 32 rows. If a result is far too big, check your `ON`.

## Practice

Show the name and score of every student who takes a course taught by Mrs Bello.
