---
title: "Project: A School Report"
summary: Answer a head teacher's questions with everything you know about SQL.
quiz:
  - q: Why start by counting the rows in each table?
    options: ["It makes later queries faster", "To know the size of the data and spot anything odd", "SQL needs it"]
    answer: 1
    why: If a later answer has more students than the table does, something is wrong.
  - q: Why use LEFT JOIN in the course report?
    options: ["So courses with no students still appear", "It is faster", "To remove NULL scores"]
    answer: 0
    why: The head teacher needs to know that nobody chose Robotics.
  - q: What is a view?
    options: ["A picture of the table", "A copy of the database", "A saved query you can use like a table"]
    answer: 2
    why: It stores the question, not the answer, so it is always up to date.
---

The head teacher wants a short report. Let's write it one question at a time.

## 1. How big is the school?

```sql run
SELECT (SELECT COUNT(*) FROM students) AS students,
       (SELECT COUNT(*) FROM courses) AS courses,
       (SELECT COUNT(*) FROM enrolments) AS enrolments;
```

## 2. How is each course doing?

```sql run
SELECT c.title,
       c.teacher,
       COUNT(e.student_id) AS students,
       ROUND(AVG(e.score), 1) AS average,
       COUNT(e.student_id) * c.fee AS income
FROM courses AS c
LEFT JOIN enrolments AS e ON e.course_id = c.id
GROUP BY c.id, c.title, c.teacher, c.fee
ORDER BY students DESC, c.title;
```

Nobody has chosen Robotics. It is also the most expensive course. That is worth a conversation, but the data does not **prove** that the price is the reason.

## 3. Who needs help?

```sql run
SELECT s.name, c.title, e.score
FROM enrolments AS e
JOIN students AS s ON s.id = e.student_id
JOIN courses AS c ON c.id = e.course_id
WHERE e.score < 50
ORDER BY e.score;
```

## 4. Who deserves a prize?

The best average, for students who took at least two tests:

```sql run
SELECT s.name,
       COUNT(e.score) AS tests,
       AVG(e.score) AS average
FROM students AS s
JOIN enrolments AS e ON e.student_id = s.id
GROUP BY s.id, s.name
HAVING COUNT(e.score) >= 2
ORDER BY average DESC
LIMIT 3;
```

## 5. What is still to do?

```sql run
SELECT s.name, 'Has not chosen a course' AS to_do
FROM students AS s
LEFT JOIN enrolments AS e ON e.student_id = s.id
WHERE e.student_id IS NULL
UNION ALL
SELECT s.name, 'Has not taken the ' || c.title || ' test'
FROM enrolments AS e
JOIN students AS s ON s.id = e.student_id
JOIN courses AS c ON c.id = e.course_id
WHERE e.score IS NULL
ORDER BY name;
```

`UNION ALL` puts the rows of two queries in one list. Both must have the same number of columns.

## Save it for next month

A **view** is a saved query that you can use like a table:

```sql run
CREATE VIEW results AS
  SELECT s.name, c.title, e.score
  FROM enrolments AS e
  JOIN students AS s ON s.id = e.student_id
  JOIN courses AS c ON c.id = e.course_id;

SELECT * FROM results WHERE title = 'Python' ORDER BY score DESC;
```

A view stores the question, not the answer. When new scores arrive, it shows them.

## Make it your own

- Which city has the best average score?
- Which teacher brings in the most money?
- Add five students of your own, enrol them, and run the report again.

## Where to go next

- [Data Analysis](../data/index.html) turns your query results into charts.
- Install **PostgreSQL**, which many companies use, and try these queries there.
- Use a database from your own program in [Node.js](../node/index.html) or [PHP](../php/index.html).

Well done for finishing the course!
