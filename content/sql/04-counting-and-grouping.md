---
title: Counting and Grouping
summary: Add up, average and count, then compare groups with GROUP BY and HAVING.
quiz:
  - q: What is the difference between `COUNT(*)` and `COUNT(score)`?
    options: ["There is none", "`COUNT(score)` leaves out rows where the score is NULL", "`COUNT(*)` is slower and wrong"]
    answer: 1
    why: COUNT of a column counts only the rows that have a value.
  - q: What does `GROUP BY city` do?
    options: ["Makes one result row for each city", "Sorts by city", "Deletes repeated cities"]
    answer: 0
    why: Rows with the same city are put together, and each group gives one row.
  - q: How do you keep only the groups with more than one student?
    options: ["`WHERE COUNT(*) > 1`", "`LIMIT 1`", "`HAVING COUNT(*) > 1`"]
    answer: 2
    why: WHERE filters rows before grouping. HAVING filters the groups afterwards.
---

## One answer from many rows

```sql run
SELECT COUNT(*) AS students,
       MIN(age) AS youngest,
       MAX(age) AS oldest,
       AVG(age) AS average
FROM students;
```

| Function | Gives |
|---|---|
| `COUNT` | how many |
| `SUM` | the total |
| `AVG` | the average |
| `MIN`, `MAX` | the smallest and largest |

## NULL is left out

```sql run
SELECT COUNT(*) AS enrolments,
       COUNT(score) AS with_a_score,
       ROUND(AVG(score), 1) AS average
FROM enrolments;
```

Grace has not taken her test, so her score is `NULL`. `COUNT(score)` and `AVG(score)` ignore it. That is fairer than counting it as zero.

## One answer for each group

```sql run
SELECT city, COUNT(*) AS students
FROM students
GROUP BY city
ORDER BY students DESC, city;
```

Read it as: "Put students with the same city together, then count each group."

You can ask for several answers at once:

```sql run
SELECT course_id,
       COUNT(*) AS students,
       MAX(score) AS best,
       ROUND(AVG(score), 1) AS average
FROM enrolments
GROUP BY course_id;
```

**Watch out:** Every column in the `SELECT` should either be in the `GROUP BY` or be inside a function such as `COUNT`. Most databases stop you with an error. SQLite does not: it picks a value from any row, which can mislead you.

## Filter the groups

```sql run
SELECT city, COUNT(*) AS students
FROM students
WHERE city IS NOT NULL
GROUP BY city
HAVING COUNT(*) >= 2
ORDER BY city;
```

- `WHERE` removes **rows** before they are grouped
- `HAVING` removes **groups** afterwards

## Put rows into your own groups

`CASE` is SQL's if and else:

```sql run
SELECT CASE
         WHEN score >= 70 THEN 'Distinction'
         WHEN score >= 50 THEN 'Pass'
         WHEN score IS NULL THEN 'Not taken'
         ELSE 'Try again'
       END AS result,
       COUNT(*) AS students
FROM enrolments
GROUP BY result
ORDER BY students DESC, result;
```

## Practice

For each teacher, find how many courses they teach and the total of their fees.
