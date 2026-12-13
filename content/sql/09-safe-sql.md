---
title: SQL in Your Programs
summary: Run SQL from Python, and stop the most famous attack on websites.
quiz:
  - q: What is SQL injection?
    options: ["A fast way to add rows", "When someone's input is treated as part of your SQL", "A type of join"]
    answer: 1
    why: The input changes what the query does, which can expose or destroy data.
  - q: How do you prevent it?
    options: ["Use placeholders and pass the values separately", "Check that the input is short", "Write SQL in capitals"]
    answer: 0
    why: With placeholders the database never treats a value as a command.
  - q: How should passwords be stored?
    options: ["As plain text", "In a hidden column", "As a slow, salted hash, using a trusted library"]
    answer: 2
    why: Then even someone who steals the table does not have the passwords.
---

Real apps run SQL from code. Python has SQLite built in, so let's use it.

```py run
import sqlite3

db = sqlite3.connect(":memory:")          # a database that lives in memory
db.execute("CREATE TABLE users (name TEXT, role TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)",
               [("ada", "student"), ("bello", "teacher")])
db.commit()

for row in db.execute("SELECT name, role FROM users"):
    print(row)
```

## The dangerous way

Suppose a page asks for your name and puts it straight into the SQL:

```py run
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, role TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)",
               [("ada", "student"), ("bello", "teacher")])

typed = "nobody' OR '1'='1"                              # what a visitor typed
sql = f"SELECT name, role FROM users WHERE name = '{typed}'"
print(sql)
print(db.execute(sql).fetchall())
```

The visitor typed a quote mark, which ended the text early. The rest became part of the **command**. Because `'1'='1'` is always true, they got every user. This is **SQL injection**, and it has leaked the data of millions of people.

## The safe way

Put a `?` where the value goes, and pass the value separately:

```py run
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, role TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)",
               [("ada", "student"), ("bello", "teacher")])

typed = "nobody' OR '1'='1"
found = db.execute("SELECT name, role FROM users WHERE name = ?", (typed,))
print(found.fetchall())
```

Now the database looks for someone whose name really is `nobody' OR '1'='1`. There isn't one.

**Remember:** Never build SQL by joining text with something a person typed. Every language has placeholders:

| Language | Placeholder |
|---|---|
| Python (sqlite3) | `?` |
| PHP (PDO) | `?` or `:name` |
| Node.js (pg) | `$1` |
| C# | `@name` |
| Java (JDBC) | `?` |

## More good habits

- **Give each program only the access it needs.** A report only has to read, so do not let it delete.
- **Never store plain passwords.** Use a trusted library that makes a slow, salted hash, such as Argon2 or bcrypt.
- **Back up**, and practise restoring the backup.
- **Keep the database password out of your code.** Put it in an environment variable.

## Practice

Change the safe example so that it finds `ada`. Then write a safe query that finds all the teachers.
