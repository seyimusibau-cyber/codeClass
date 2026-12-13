---
title: Node.js Introduction
summary: What Node.js is, how to install it, and your first program outside the browser.
quiz:
  - q: What is Node.js?
    options: ["A new programming language", "A program that runs JavaScript outside the browser", "A website builder"]
    answer: 1
    why: It is the same language, but with access to files, networks and servers.
  - q: Which of these does NOT exist in Node.js?
    options: ["`document`", "`console.log`", "`setTimeout`"]
    answer: 0
    why: There is no web page in Node, so there is no document.
  - q: How do you run the file app.mjs?
    options: ["Double-click it", "`open app.mjs`", "`node app.mjs`"]
    answer: 2
    why: Type node and then the file's name in your terminal.
---

JavaScript used to live only in browsers. **Node.js** lets it run anywhere: on your laptop, on servers, even on tiny computers. With it you can build websites' servers, command-line tools and automatic jobs.

You should know basic [JavaScript](../js/index.html) first.

## Install it

Download the **LTS** version from [nodejs.org](https://nodejs.org). LTS means long-term support: it is the steady version. Then check it in your terminal:

```bash
node --version
npm --version
```

`npm` comes with Node and installs other people's code. You will use it soon.

## Your first program

Save this as `app.mjs`:

```node run
console.log("Hello from Node!");
console.log("2 + 3 =", 2 + 3);
```

Then run it in a terminal, in the same folder:

```bash
node app.mjs
```

**Note:** Node can read and write files, so it cannot run inside a web page. The outputs in this course are real, but you will need Node on your computer to try the examples.

## What is different from the browser?

| In the browser | In Node.js |
|---|---|
| `document`, `window` | do not exist |
| Cannot touch your files | Can read and write files |
| Someone visits your page | You run it, or it waits for visitors |

```node run
console.log(typeof document);
console.log(typeof process);
```

`process` tells you about the running program.

## Words typed after the command

```node run
const [, , ...words] = process.argv;
console.log("Extra words:", words);
console.log("Hello,", words[0] ?? "stranger");
```

Run it as `node app.mjs Ada` and it says `Hello, Ada`.

## .js or .mjs?

Node has two ways to share code between files. This course uses the modern one, `import`. Node uses it for files ending in `.mjs`, or for `.js` files when your `package.json` says `"type": "module"`. In older code, you will see `require()`.

## Practice

Write a program that takes a name and a birth year from the command line, and prints the person's age this year.
