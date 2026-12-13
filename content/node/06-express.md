---
title: Express
summary: Build a tidy API with routes, data from the visitor, and proper error messages.
quiz:
  - q: What does `req.params.id` hold in the route `/courses/:id`?
    options: ["The number of courses", "The part of the address where `:id` is", "The visitor's id card"]
    answer: 1
    why: For /courses/7 it is the text "7".
  - q: What does `app.use(express.json())` do?
    options: ["Reads JSON that visitors send and puts it in `req.body`", "Turns every page into JSON", "Saves data to a file"]
    answer: 0
    why: Without it, req.body has nothing in it.
  - q: Which method is normally used to create something?
    options: ["GET", "DELETE", "POST"]
    answer: 2
    why: GET reads, POST creates, PUT or PATCH changes, and DELETE removes.
---

The server in the last lesson works, but a long list of `if` and `else` soon gets messy. **Express** is the most popular tool for tidying it up.

```bash
npm install express
```

## Routes

```node run
import express from "express";

const app = express();
const courses = [{ id: 1, title: "Python" }, { id: 2, title: "SQL" }];

app.get("/courses", (req, res) => {
  res.json(courses);
});

app.get("/courses/:id", (req, res) => {
  const course = courses.find((c) => c.id === Number(req.params.id));
  if (!course) return res.status(404).json({ error: "No such course" });
  res.json(course);
});

// Visit our own server to see what it says
const server = app.listen(0);
const base = `http://localhost:${server.address().port}`;
for (const path of ["/courses", "/courses/2", "/courses/9"]) {
  const r = await fetch(base + path);
  console.log(r.status, path, await r.text());
}
server.close();
```

`:id` matches anything in that place, and you read it from `req.params.id`. It is always text, so use `Number()`.

In your own project, finish with `app.listen(3000)` and open it in the browser.

## Receive data

```node run
import express from "express";

const app = express();
app.use(express.json({ limit: "10kb" }));

const students = [];

app.post("/students", (req, res) => {
  const name = String(req.body?.name ?? "").trim();
  const age = Number(req.body?.age);

  if (name.length < 2 || name.length > 50) return res.status(400).json({ error: "Please give a name" });
  if (!Number.isInteger(age) || age < 5 || age > 100) return res.status(400).json({ error: "Please give a real age" });

  const student = { id: students.length + 1, name, age };
  students.push(student);
  res.status(201).json(student);
});

const server = app.listen(0);
const send = async (data) => {
  const r = await fetch(`http://localhost:${server.address().port}/students`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  console.log(r.status, await r.text());
};
await send({ name: "Ada", age: 17 });
await send({ name: "", age: 17 });
await send({ name: "Bayo", age: "old" });
server.close();
```

**Remember:** Never trust what arrives. Check that every value is there, is the right type and is a sensible size.

## Four methods

| Method | Use it to | Example |
|---|---|---|
| GET | read | `GET /courses` |
| POST | create | `POST /courses` |
| PUT, PATCH | change | `PATCH /courses/2` |
| DELETE | remove | `DELETE /courses/2` |

## Middleware

**Middleware** is a function that runs before your route. It can look at the request, stop it, or pass it on with `next()`.

```node run
import express from "express";

const app = express();

app.use((req, res, next) => {
  console.log("Visitor asked for", req.method, req.path);
  next();
});

function teachersOnly(req, res, next) {
  if (req.get("x-role") !== "teacher") return res.status(403).json({ error: "Teachers only" });
  next();
}

app.get("/marks", teachersOnly, (req, res) => res.json({ ada: 82 }));

app.use((error, req, res, next) => {          // four arguments: the error handler, always last
  console.error(error);
  res.status(500).json({ error: "Something went wrong" });
});

const server = app.listen(0);
const url = `http://localhost:${server.address().port}/marks`;
console.log((await fetch(url)).status);
console.log((await fetch(url, { headers: { "x-role": "teacher" } })).status);
server.close();
```

This shows how middleware works, but it is **not** real security: anyone can send that header. Real sites check a signed-in session.

**Tip:** Send visitors a simple message such as "Something went wrong", and keep the details in your own logs. Error details can help attackers.

## Practice

Add a route to delete a student by id. Return 404 if the student does not exist.
