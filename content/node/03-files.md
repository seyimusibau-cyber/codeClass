---
title: Working with Files
summary: Read, write and list files, and store data as JSON.
quiz:
  - q: Why use `node:fs/promises` with `await`?
    options: ["It makes files smaller", "The program can do other work while the disk is busy", "It is the only way to read files"]
    answer: 1
    why: This matters on a server, where many people are waiting.
  - q: What does `writeFile` do if the file already exists?
    options: ["Replaces what was in it", "Adds to the end", "Always gives an error"]
    answer: 0
    why: To add to the end, use appendFile.
  - q: What does `JSON.parse` do?
    options: ["Saves a file", "Turns an object into text", "Turns JSON text into an object"]
    answer: 2
    why: JSON.stringify goes the other way.
---

## Write, then read

```node run
import { writeFile, readFile, appendFile } from "node:fs/promises";

await writeFile("notes.txt", "Buy pens\n");
await appendFile("notes.txt", "Call Bayo\n");

const text = await readFile("notes.txt", "utf8");
console.log(text);
console.log("Lines:", text.trim().split("\n").length);
```

- `"utf8"` says you want text. Without it, you get raw bytes.
- `await` waits for the disk. Disks are slow, and while one request waits, Node can help somebody else.

**Watch out:** `writeFile` replaces the whole file without asking. Use `appendFile` to add to the end.

## When things go wrong

A missing file is normal, so be ready for it:

```node run
import { readFile } from "node:fs/promises";

try {
  const text = await readFile("missing.txt", "utf8");
  console.log(text);
} catch (error) {
  if (error.code === "ENOENT") console.log("That file does not exist yet.");
  else throw error;                       // something we did not expect
}
```

`ENOENT` means "no such file". Only handle the errors you understand, and let the others show themselves.

## Save data as JSON

```node run
import { readFile, writeFile } from "node:fs/promises";

const students = [
  { name: "Ada", score: 82 },
  { name: "Bayo", score: 47 },
];
await writeFile("students.json", JSON.stringify(students, null, 2));

const loaded = JSON.parse(await readFile("students.json", "utf8"));
loaded.push({ name: "Chika", score: 91 });
await writeFile("students.json", JSON.stringify(loaded, null, 2));

console.log(loaded.length, "students saved");
console.log("Best:", loaded.toSorted((a, b) => b.score - a.score)[0].name);
```

`null, 2` makes the file easy for people to read, with two spaces of indentation.

## Folders

```node run
import { mkdir, writeFile, readdir, stat } from "node:fs/promises";
import path from "node:path";

await mkdir("reports/2026", { recursive: true });
await writeFile("reports/2026/jan.txt", "Good month");
await writeFile("reports/2026/feb.txt", "Quiet month, but fine");

for (const name of (await readdir("reports/2026")).sort()) {
  const info = await stat(path.join("reports/2026", name));
  console.log(name, info.size, "bytes");
}
```

`path.join` uses the right slash for Windows, Mac and Linux.

**Remember:** A JSON file is fine for a small tool. When several people change the data at the same time, use a database. See the [SQL course](../sql/index.html).

## Practice

Write a diary program. Each time you run it with some words, it adds them to `diary.txt` with today's date.
