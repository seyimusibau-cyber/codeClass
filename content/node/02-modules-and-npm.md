---
title: Modules and npm
summary: Split your code into files, and use packages written by other people.
quiz:
  - q: What does `export` do?
    options: ["Deletes a function", "Lets other files import it", "Sends it to npm"]
    answer: 1
    why: Anything without export stays private to its file.
  - q: Should you put `node_modules` on GitHub?
    options: ["No, `npm install` can make it again", "Yes, always", "Only the big files"]
    answer: 0
    why: It can hold thousands of files. package.json and package-lock.json are enough.
  - q: What is `package-lock.json` for?
    options: ["It stores passwords", "It locks the folder", "It records the exact version of every package"]
    answer: 2
    why: Then everyone on the team gets the same versions.
---

## Your own modules

Put a function in one file and **export** it:

```js
// money.mjs
export function naira(amount) {
  return "₦" + amount.toLocaleString("en");
}
export const VAT = 0.075;
```

Then **import** it in another:

```js
// app.mjs
import { naira, VAT } from "./money.mjs";
console.log(naira(14500));
```

The `./` means "in this folder". You need it, and the file ending, for your own files.

## Modules that come with Node

Their names start with `node:`.

```node run
import os from "node:os";
import path from "node:path";
import { randomInt } from "node:crypto";

console.log(path.join("photos", "2026", "lagos.jpg"));
console.log(path.extname("report.pdf"));
console.log("Dice roll is from 1 to 6:", [1, 2, 3, 4, 5, 6].includes(randomInt(1, 7)));
console.log("This computer has processors:", os.cpus().length > 0);
```

## Start a project

```bash
mkdir shop
cd shop
npm init -y
```

This makes `package.json`, which describes your project:

```json
{
  "name": "shop",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "start": "node app.js",
    "dev": "node --watch app.js"
  },
  "dependencies": {
    "express": "^5.3.0"
  }
}
```

- `"type": "module"` lets you use `import` in `.js` files
- `scripts` are short names: `npm run dev` runs the command beside `dev`
- `--watch` restarts your program each time you save

## Install a package

```bash
npm install express
npm install --save-dev prettier
npm uninstall express
```

`--save-dev` is for tools only **you** need, not the finished program.

Someone else can download your project and run `npm install` to get everything in the list.

## Keep node_modules out of Git

Packages go in a folder called `node_modules`, which can be huge. Make a file called `.gitignore` with this line:

```text
node_modules
```

Do save `package-lock.json`. It records the exact versions.

## Choose packages carefully

A package can do anything your program can do. Before installing one:

- Is the name spelled **exactly** right? Fake packages use names that are nearly the same.
- Do many people use it? Was it updated this year?
- Do you really need it, or are three lines of your own enough?

Run `npm audit` now and then. It lists known security problems.

## Practice

Make a module with two functions, `add` and `average`. Import both into another file and use them.
