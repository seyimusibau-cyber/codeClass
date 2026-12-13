---
title: Reading and Writing Files
summary: Look inside files, and send output into them.
quiz:
  - q: What is the difference between `>` and `>>`?
    options: ["There is none", "`>` replaces the file and `>>` adds to the end", "`>>` is faster"]
    answer: 1
    why: One arrow empties the file first, so be careful with it.
  - q: Which command is best for watching a log grow?
    options: ["`tail -f app.log`", "`cat app.log`", "`head app.log`"]
    answer: 0
    why: f means follow. New lines appear as they are written.
  - q: How do you leave `less`?
    options: ["Ctrl + S", "Esc", "`q`"]
    answer: 2
    why: The same key works in man pages.
---

## Look inside

```bash session
printf 'Ada,82\nBayo,47\nChika,91\nDayo,63\nEfe,55\nFemi,39\n' > scores.csv
%%
cat scores.csv
head -n 2 scores.csv
tail -n 1 scores.csv
wc -l scores.csv
```

| Command | What it does |
|---|---|
| `cat` | Shows the whole file |
| `head -n 2` | Shows the first 2 lines |
| `tail -n 1` | Shows the last line |
| `wc -l` | Counts the lines |
| `less` | Opens a long file so you can scroll. Press `q` to leave |

To watch a log file while a program writes to it, use `tail -f app.log`. Press Ctrl + C to stop.

## Put output in a file

```bash session
echo "Buy pens" > list.txt
echo "Call Bayo" >> list.txt
cat list.txt
echo "Start again" > list.txt
cat list.txt
```

- `>` writes to a file, and **replaces** what was there
- `>>` **adds** to the end

**Watch out:** One `>` empties the file before anything is written. `sort names.txt > names.txt` leaves you with nothing!

## Write several lines

```bash session
cat > welcome.txt << END
Welcome to class.
Please sit down.
END
cat welcome.txt
```

Everything up to the word `END` goes into the file.

## Change a file

```bash
nano notes.txt
```

`nano` is a simple editor. Type as normal, press **Ctrl + O** then Enter to save, and **Ctrl + X** to leave.

Sooner or later you will land in another editor called `vim` by accident. To get out, press **Esc**, then type `:q!` and press Enter.

## Errors are separate

```bash session
echo "I exist" > real.txt
%%
cat real.txt missing.txt 2> errors.txt
wc -l errors.txt
```

Programs have two outputs: one for results and one for errors. `2>` sends only the **errors** to a file. To put both in one file, use `> all.txt 2>&1`.

## Compare two files

```bash session
printf 'rice\nbeans\nyam\n' > monday.txt; printf 'rice\nplantain\nyam\n' > tuesday.txt
%%
diff monday.txt tuesday.txt
```

`<` lines are only in the first file, and `>` lines are only in the second.

## Practice

Make a file with five names, one on each line. Show the first two, add a sixth name, and count the lines.
