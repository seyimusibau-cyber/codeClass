---
title: Sorting and Limits
summary: Put results in order, take the top few, remove repeats and rename columns.
quiz:
  - q: How do you put the oldest student first?
    options: ["`ORDER BY age`", "`ORDER BY age DESC`", "`SORT age DOWN`"]
    answer: 1
    why: DESC means descending, from largest to smallest. The default is ascending.
  - q: What does `SELECT DISTINCT city` do?
    options: ["Shows each city once", "Counts the cities", "Shows the furthest city"]
    answer: 0
    why: DISTINCT removes repeated rows from the result.
  - q: Without ORDER BY, what order do the rows come in?
    options: ["Always alphabetical", "Always the order they were added", "Any order the database likes"]
    answer: 2
    why: It may look sorted today and change tomorrow. Ask for the order you need.
---

## ORDER BY

```sql run
SELECT name, age FROM students ORDER BY age DESC, name;
```

This sorts by age from oldest to youngest (`DESC` means descending). Students of the same age are then sorted by name.

**Remember:** Without `ORDER BY`, the database may return rows in **any** order. If the order matters, ask for it.

## Only the first few

```sql run
SELECT title, fee
FROM courses
ORDER BY fee DESC
LIMIT 2;
```

`LIMIT` on its own is handy for a quick look at a big table: `SELECT * FROM sales LIMIT 10;`

To get the next page of results, skip some with `OFFSET`:

```sql run
SELECT name FROM students ORDER BY name LIMIT 3 OFFSET 3;
```

## Remove repeats

```sql run
SELECT DISTINCT city FROM students WHERE city IS NOT NULL ORDER BY city;
```

## Work things out

You can calculate in the `SELECT`, and give the answer a name with `AS`:

```sql run
SELECT title,
       fee,
       fee * 0.9 AS discounted,
       fee / 3 AS per_month
FROM courses
ORDER BY fee;
```

## Text tools

```sql run
SELECT UPPER(name) AS name,
       LENGTH(name) AS letters,
       name || ' from ' || city AS label
FROM students
WHERE id <= 3;
```

`||` joins pieces of text. (MySQL uses `CONCAT()` instead.)

## Fill in the gaps

`COALESCE` gives the first value that is not `NULL`:

```sql run
SELECT name, COALESCE(city, 'Not given') AS city
FROM students
WHERE id >= 6;
```

## The order you write it

The parts must come in this order:

```sql
SELECT ...
FROM ...
WHERE ...
ORDER BY ...
LIMIT ...;
```

## Practice

Show the three youngest students with their ages. If two have the same age, sort them by name.
