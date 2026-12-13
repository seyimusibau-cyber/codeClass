---
title: "Project: A Notes API"
summary: Build, test and run a small API that creates, lists, changes and deletes notes.
quiz:
  - q: Why does the code put `app` in a function called `makeApp`?
    options: ["Express needs it", "Each test can start with a fresh, empty app", "It runs faster"]
    answer: 1
    why: Tests should not affect one another.
  - q: What happens to the notes when this server restarts?
    options: ["They are lost, because they are only in memory", "They are saved on GitHub", "They are emailed to you"]
    answer: 0
    why: Use a file or, better, a database to keep them.
  - q: Why does DELETE answer with status 204?
    options: ["It means an error", "It means try again", "It means success, with nothing to send back"]
    answer: 2
    why: The note is gone, so there is nothing to show.
---

A notes app on a phone needs a server to talk to. Let's build it.

| Request | What it does |
|---|---|
| `GET /notes` | list the notes |
| `POST /notes` | add a note |
| `PATCH /notes/:id` | change a note |
| `DELETE /notes/:id` | remove a note |

## The whole program

```node run
import express from "express";
import assert from "node:assert/strict";

function makeApp() {
  const app = express();
  const notes = new Map();
  let nextId = 1;

  app.use(express.json({ limit: "20kb" }));

  // Returns clean text, or null if it is not acceptable
  const cleanText = (value) => {
    const text = typeof value === "string" ? value.trim() : "";
    return text.length >= 1 && text.length <= 500 ? text : null;
  };

  app.get("/notes", (req, res) => res.json([...notes.values()]));

  app.post("/notes", (req, res) => {
    const text = cleanText(req.body?.text);
    if (!text) return res.status(400).json({ error: "text must be 1 to 500 characters" });
    const note = { id: nextId++, text, done: false };
    notes.set(note.id, note);
    res.status(201).json(note);
  });

  app.patch("/notes/:id", (req, res) => {
    const note = notes.get(Number(req.params.id));
    if (!note) return res.status(404).json({ error: "No such note" });
    if (typeof req.body?.done === "boolean") note.done = req.body.done;
    res.json(note);
  });

  app.delete("/notes/:id", (req, res) => {
    const found = notes.delete(Number(req.params.id));
    res.status(found ? 204 : 404).end();
  });

  return app;
}

// ---- Check that it works ----
const server = makeApp().listen(0);
const call = async (method, path, data) => {
  const r = await fetch(`http://localhost:${server.address().port}${path}`, {
    method,
    headers: { "Content-Type": "application/json" },
    body: data && JSON.stringify(data),
  });
  const text = await r.text();
  console.log(r.status, method, path, text);
  return { status: r.status, body: text ? JSON.parse(text) : null };
};

assert.equal((await call("POST", "/notes", { text: "Learn Node" })).status, 201);
assert.equal((await call("POST", "/notes", { text: "   " })).status, 400);
assert.equal((await call("PATCH", "/notes/1", { done: true })).body.done, true);
assert.equal((await call("GET", "/notes")).body.length, 1);
assert.equal((await call("DELETE", "/notes/1")).status, 204);
assert.equal((await call("DELETE", "/notes/1")).status, 404);
console.log("Every check passed");
server.close();
```

## Run it for real

Split it into two files: `app.mjs`, which exports `makeApp`, and `server.mjs`:

```js
import { makeApp } from "./app.mjs";

const port = process.env.PORT ?? 3000;
makeApp().listen(port, () => console.log(`Notes API on http://localhost:${port}`));
```

Try it from another terminal:

```bash
curl http://localhost:3000/notes
curl -X POST http://localhost:3000/notes -H "Content-Type: application/json" -d '{"text":"Buy pens"}'
```

## What is missing?

This is a good start, not a finished product. Before real people use it, you need:

1. **A database**, so a restart does not lose the notes. Node has SQLite built in (`node:sqlite`), or use PostgreSQL.
2. **Sign-in**, so people see only their own notes.
3. **Limits**, so one person cannot send a million requests.

## Make it your own

- Let people change the words of a note as well.
- Add `GET /notes?done=true` to show only the finished ones.
- Build the page for it with [React](../react/index.html).

Well done for finishing the course!
