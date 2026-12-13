---
title: Creating Tables
summary: Design tables with the right types, keys and rules, so bad data cannot get in.
quiz:
  - q: What is a primary key?
    options: ["The password of the database", "The column that identifies each row", "The first column, always"]
    answer: 1
    why: No two rows can share it, so you can always point to exactly one row.
  - q: What does a foreign key do?
    options: ["Makes sure a value exists in another table", "Translates text", "Makes a table faster to read"]
    answer: 0
    why: You cannot enrol a student who does not exist.
  - q: How should you store several phone numbers for one person?
    options: ["In one column, with commas between them", "In columns phone1, phone2 and phone3", "In a second table, with one row for each number"]
    answer: 2
    why: Then a person can have any number of phones, and each one is easy to search.
---

## Make a table

```sql run
CREATE TABLE books (
  id        INTEGER PRIMARY KEY,
  title     TEXT NOT NULL,
  price     INTEGER NOT NULL CHECK (price >= 0),
  in_stock  INTEGER NOT NULL DEFAULT 1
);

INSERT INTO books (title, price) VALUES ('Learn SQL', 4500);

SELECT * FROM books;
```

Each column has a **name**, a **type** and, if you like, some **rules**:

| Rule | Meaning |
|---|---|
| `PRIMARY KEY` | Identifies the row. No repeats |
| `NOT NULL` | Must have a value |
| `UNIQUE` | No two rows can have the same value |
| `DEFAULT 1` | Used when you do not give a value |
| `CHECK (...)` | Must pass this test |

Common types are `INTEGER`, `TEXT`, `REAL` (decimals) and, in most databases, `DATE` and `BOOLEAN`.

**Tip:** Store money as a whole number of the smallest unit, such as kobo, or use a type made for money like `NUMERIC`. Decimal types such as `REAL` can make tiny rounding mistakes.

## Rules protect you

```sql error
CREATE TABLE books (title TEXT NOT NULL, price INTEGER CHECK (price >= 0));
INSERT INTO books VALUES ('Free money', -500);
```

The database refused. That is good news: a mistake in someone's program cannot fill your table with nonsense.

## Keys that point to other tables

In our school, `enrolments.student_id` is a **foreign key**. It must match a real student:

```sql error
INSERT INTO enrolments (student_id, course_id) VALUES (99, 1);
```

There is no student 99, so the database says no.

**Note:** SQLite only checks foreign keys after `PRAGMA foreign_keys = ON;`. Our practice database does this for you. PostgreSQL always checks.

## Three simple design rules

1. **One table for each kind of thing**: students, courses, teachers.
2. **Store each fact once.** If a phone number is in two places, one day they will disagree.
3. **One value in each box.** Not `'Python, SQL'` in a single column.

When two things can each have many of the other, put a table between them. A student takes many courses and a course has many students, so `enrolments` sits in the middle.

## Change or remove a table

```sql run
ALTER TABLE students ADD COLUMN email TEXT;
UPDATE students SET email = 'ada@example.com' WHERE id = 1;
SELECT id, name, email FROM students WHERE id <= 2;
```

`DROP TABLE books;` removes a table and everything in it. There is no recycle bin.

## Make searching faster

On a big table, finding a name means reading every row. An **index** works like the index at the back of a book:

```sql run
CREATE INDEX students_by_city ON students (city);
EXPLAIN QUERY PLAN SELECT name FROM students WHERE city = 'Lagos';
```

The plan says it will *search* using the index, not *scan* the whole table. Indexes take space and make adding rows a little slower, so add them for columns you often search.

## Practice

Create a `teachers` table with an id, a name that is required, and a phone number that must be unique. Add two teachers.
