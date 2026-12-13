---
title: Your First Web Server
summary: Answer requests from a browser using only what comes with Node.
quiz:
  - q: What does status code 404 mean?
    options: ["Everything is fine", "Not found", "The server crashed"]
    answer: 1
    why: Codes in the 400s mean a problem with the request, and 500s mean a problem on the server.
  - q: What does `server.listen(3000)` do?
    options: ["Starts waiting for requests on port 3000", "Plays a sound", "Allows 3000 visitors"]
    answer: 0
    why: Then you can open http://localhost:3000 in your browser.
  - q: Why set the `Content-Type` header?
    options: ["To make the answer smaller", "It is a password", "So the browser knows what kind of data it received"]
    answer: 2
    why: The same text could be a web page, plain text or JSON.
---

When you open a web page, your browser sends a **request** and a server sends back a **response**. Let's build the server.

```js
import http from "node:http";

const server = http.createServer((request, response) => {
  response.end("Hello from my server!");
});

server.listen(3000, () => console.log("Open http://localhost:3000"));
```

Save it as `server.mjs` and run `node server.mjs`. Then open that address in your browser. Press `Ctrl + C` in the terminal to stop the server.

`localhost` means "this computer", so only you can see it for now.

## Different pages

Here the program visits its own server, so you can see the answers:

```node run
import http from "node:http";

const server = http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");

  if (url.pathname === "/") {
    res.setHeader("Content-Type", "text/html; charset=utf-8");
    res.end("<h1>Welcome</h1>");
  } else if (url.pathname === "/hello") {
    const name = url.searchParams.get("name") ?? "stranger";
    res.setHeader("Content-Type", "text/plain; charset=utf-8");
    res.end(`Hello, ${name}`);
  } else {
    res.statusCode = 404;
    res.end("Page not found");
  }
});

await new Promise((ready) => server.listen(0, ready));
const base = `http://localhost:${server.address().port}`;

for (const path of ["/", "/hello?name=Ada", "/nothing"]) {
  const r = await fetch(base + path);
  console.log(r.status, path, "->", await r.text());
}
server.close();
```

- `url.pathname` is the page that was asked for
- `url.searchParams` holds what comes after the `?`

**Watch out:** We used `text/plain` for the name on purpose. If you put a visitor's words straight into HTML, they could add their own `<script>`. This attack is called **cross-site scripting**.

## Status codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 301, 302 | It has moved |
| 400 | Your request was wrong |
| 401 | Please sign in |
| 403 | You are not allowed |
| 404 | Not found |
| 500 | The server made a mistake |

## Send JSON

Phones and web pages usually want data, not HTML:

```node run
import http from "node:http";

const courses = [{ id: 1, title: "Python" }, { id: 2, title: "SQL" }];

const server = http.createServer((req, res) => {
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify(courses));
});

await new Promise((ready) => server.listen(0, ready));
const r = await fetch(`http://localhost:${server.address().port}/api/courses`);
const data = await r.json();
console.log(data[1].title);
server.close();
```

A server that sends data like this is called an **API**.

## Practice

Add an `/about` page and a `/time` page that shows the time now.
