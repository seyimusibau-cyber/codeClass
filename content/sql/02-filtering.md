---
title: Filtering with WHERE
summary: Ask for only the rows you need, using comparisons, AND, OR, lists and patterns.
quiz:
  - q: Which finds students from Lagos?
    options: ["`WHERE city == Lagos`", "`WHERE city = 'Lagos'`", "`WHERE 'city' = Lagos`"]
    answer: 1
    why: Text goes in single quotes, and the column name does not.
  - q: How do you find rows with no city?
    options: ["`WHERE city IS NULL`", "`WHERE city = NULL`", "`WHERE city = ''`"]
    answer: 0
    why: NULL means unknown, so it is never equal to anything. Use IS NULL.
  - q: What does `LIKE 'D%'` match?
    options: ["Only the letter D", "Text that contains a percent sign", "Text that starts with D"]
    answer: 2
    why: The percent sign stands for any number of characters.
---

## Keep some rows

```sql run
SELECT name, age
FROM students
WHERE city = 'Lagos';
```

`WHERE` checks every row and keeps the ones where the condition is true.

| Symbol | Meaning |
|---|---|
| `=` | equal to |
| `<>` | not equal to |
| `<` `>` | less than, more than |
| `<=` `>=` | at most, at least |

## AND, OR and NOT

```sql run
SELECT name, city, age
FROM students
WHERE city = 'Lagos' AND age >= 18;
```

When you mix `AND` with `OR`, use brackets so there is no doubt:

```sql run
SELECT name, city, age
FROM students
WHERE (city = 'Lagos' OR city = 'Abuja') AND age < 20;
```

**Watch out:** Without the brackets, `AND` is done first. This would mean "everyone from Lagos, plus people from Abuja under 20".

## Shorter ways to write it

```sql run
SELECT name, city FROM students WHERE city IN ('Abuja', 'Enugu');

SELECT name, age FROM students WHERE age BETWEEN 18 AND 19;
```

`BETWEEN` includes both ends.

## Match part of a word

```sql run
SELECT name FROM students WHERE name LIKE '%a';

SELECT title, teacher FROM courses WHERE teacher LIKE 'Mrs%';
```

- `%` means any number of characters, even none
- `_` means exactly one character

## Missing values

`NULL` means "unknown". Is an unknown city equal to Lagos? We cannot say. So comparing with `NULL` never gives true:

```sql run
SELECT name FROM students WHERE city = NULL;

SELECT name FROM students WHERE city IS NULL;
```

The first query finds nothing. Always use `IS NULL` or `IS NOT NULL`.

**Remember:** This can surprise you. `WHERE city <> 'Lagos'` leaves Grace out too, because her city is unknown.

```sql run
SELECT name, city FROM students WHERE city <> 'Lagos';
```

## Practice

Find the courses that cost less than ₦20,000 and are taught by Mrs Bello.
