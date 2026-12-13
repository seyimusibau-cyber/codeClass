---
title: Queries Inside Queries
summary: Use the answer to one question to ask another, and keep long queries readable.
quiz:
  - q: What runs first in `WHERE fee > (SELECT AVG(fee) FROM courses)`?
    options: ["The outer query", "The query in the brackets", "They run in a random order"]
    answer: 1
    why: The outer query needs the average before it can compare.
  - q: What is a CTE (`WITH ... AS`) good for?
    options: ["Naming a step so a long query is easier to read", "Saving data for ever", "Making tables bigger"]
    answer: 0
    why: It is like giving a name to part of the work. It lasts only for that query.
  - q: What does `RANK()` with `PARTITION BY course_id` do?
    options: ["Deletes low scores", "Joins two courses", "Ranks the rows inside each course separately"]
    answer: 2
    why: PARTITION BY starts the ranking again for each course.
---

## Compare with the average

Which courses cost more than the average? You need the average first:

```sql run
SELECT title, fee
FROM courses
WHERE fee > (SELECT AVG(fee) FROM courses);
```

The part in brackets is a **subquery**. It runs first and gives one number.

## Use a list from another table

```sql run
SELECT name
FROM students
WHERE id IN (SELECT student_id FROM enrolments WHERE score >= 80);
```

## Does a match exist?

```sql run
SELECT name
FROM students AS s
WHERE NOT EXISTS (
  SELECT 1 FROM enrolments AS e WHERE e.student_id = s.id
);
```

This reads nicely: students for whom no enrolment exists.

**Watch out:** Avoid `NOT IN` when the list could contain a `NULL`. The answer is then always empty. `NOT EXISTS` is safer.

## Name your steps with WITH

Long queries get hard to read. `WITH` lets you name a step and use it like a table:

```sql run
WITH averages AS (
  SELECT student_id, AVG(score) AS average
  FROM enrolments
  GROUP BY student_id
)
SELECT s.name, a.average
FROM averages AS a
JOIN students AS s ON s.id = a.student_id
WHERE a.average >= 70
ORDER BY a.average DESC;
```

This is called a **common table expression**, or CTE. Read it from top to bottom, like a recipe: first work out the averages, then add the names.

## Rank inside each group

Who came first in each course? **Window functions** answer this without losing any rows:

```sql run
SELECT c.title, s.name, e.score,
       RANK() OVER (PARTITION BY e.course_id ORDER BY e.score DESC) AS place
FROM enrolments AS e
JOIN students AS s ON s.id = e.student_id
JOIN courses AS c ON c.id = e.course_id
WHERE e.score IS NOT NULL
ORDER BY c.title, place;
```

- `PARTITION BY` starts again for each course
- `ORDER BY e.score DESC` puts the best score first

To keep only the winners, put that query in a `WITH` and filter it:

```sql run
WITH ranked AS (
  SELECT course_id, student_id, score,
         RANK() OVER (PARTITION BY course_id ORDER BY score DESC) AS place
  FROM enrolments
  WHERE score IS NOT NULL
)
SELECT c.title, s.name, r.score
FROM ranked AS r
JOIN students AS s ON s.id = r.student_id
JOIN courses AS c ON c.id = r.course_id
WHERE r.place = 1
ORDER BY c.title;
```

## Practice

Find the students who are older than the average age.
