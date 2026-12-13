---
title: Settings and Secrets
summary: Keep passwords out of your code, and protect your server from common attacks.
quiz:
  - q: Where should a database password go?
    options: ["In app.js", "In an environment variable", "In a comment"]
    answer: 1
    why: Your code may be shared or published. Environment variables stay on the machine that runs it.
  - q: You pushed a secret key to GitHub by mistake. What first?
    options: ["Cancel that key and make a new one", "Delete the file and push again", "Make the project private"]
    answer: 0
    why: The old version stays in the history, and robots find keys within minutes. Only a new key is safe.
  - q: How should you store a password someone chose?
    options: ["As they typed it", "Reversed", "As a salted hash made by a slow function such as scrypt"]
    answer: 2
    why: You can check a password against the hash, but you cannot turn the hash back into the password.
---

## Environment variables

Settings that change between your laptop and the real server, and anything secret, belong **outside** the code.

```node run
const port = Number(process.env.PORT ?? 3000);
console.log("Port:", port);

if (!process.env.SHOP_API_KEY) {
  console.log("SHOP_API_KEY is missing, so I will not start");
}
```

On your computer, put them in a file called `.env`:

```text
PORT=4000
SHOP_API_KEY=your-key-goes-here
```

Then start your program with:

```bash
node --env-file=.env app.js
```

**Watch out:** Add `.env` to your `.gitignore` **before** your first commit. If a secret ever gets onto GitHub, deleting the file is not enough, because the history still has it. Cancel the key and make a new one.

## Store passwords safely

Never save a password as it was typed. Save a **hash**: a scrambled version that cannot be turned back.

```node run
import { scryptSync, randomBytes, timingSafeEqual } from "node:crypto";

function hash(password) {
  const salt = randomBytes(16).toString("hex");          // different for every person
  return salt + ":" + scryptSync(password, salt, 64).toString("hex");
}

function check(password, saved) {
  const [salt, key] = saved.split(":");
  return timingSafeEqual(Buffer.from(key, "hex"), scryptSync(password, salt, 64));
}

const saved = hash("purple-rice-engine-42");
console.log("Saved text is", saved.length, "characters long");
console.log("Right password:", check("purple-rice-engine-42", saved));
console.log("Wrong password:", check("password123", saved));
```

The **salt** means two people with the same password get different hashes.

**Tip:** For a real website, use a well-tested sign-in service or library. There are many small details, and mistakes are serious.

## Do not trust file names

```node run
import path from "node:path";

const folder = path.resolve("uploads");

function safePath(name) {
  const full = path.resolve(folder, name);
  if (!full.startsWith(folder + path.sep)) throw new Error("Not allowed");
  return path.relative(".", full);
}

console.log(safePath("photo.jpg"));
try {
  console.log(safePath("../../etc/passwd"));
} catch (error) {
  console.log(error.message);
}
```

Without that check, a visitor could ask for `../../` and read files outside the folder.

## A short safety list

- Check every value from a visitor: type, length and range
- Use [placeholders in SQL](../sql/safe-sql.html), never joined text
- Limit how often one person can try to sign in
- Run `npm audit`, and keep Node and your packages up to date
- Use HTTPS. Most hosts switch it on for you
- Show visitors simple errors, and keep the details in your logs

## Practice

Write a program that reads `SCHOOL_NAME` from the environment and stops with a clear message if it is missing.
