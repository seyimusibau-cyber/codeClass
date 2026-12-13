---
title: Searching and Pipes
summary: Find words and files, and join small commands into powerful ones.
quiz:
  - q: What does the pipe `|` do?
    options: ["Runs two commands at random", "Sends the output of one command into the next", "Saves to a file"]
    answer: 1
    why: Each command does one small job, and the pipe connects them.
  - q: What does `grep -i lagos people.csv` do?
    options: ["Finds lines with lagos, in capitals or not", "Deletes lines with lagos", "Counts every line"]
    answer: 0
    why: i means ignore the difference between capital and small letters.
  - q: Why use `sort` before `uniq`?
    options: ["It looks nicer", "uniq needs numbers", "uniq only removes repeats that are next to each other"]
    answer: 2
    why: Sorting puts the same lines together first.
---

## Find words in files

```bash session
printf 'Ada,Lagos,82\nBayo,Abuja,47\nChika,Enugu,91\nDayo,Lagos,63\n' > people.csv
%%
grep Lagos people.csv
grep -i lagos people.csv | wc -l
grep -v Lagos people.csv
grep -n Chika people.csv
```

| Option | Meaning |
|---|---|
| `-i` | Ignore capital letters |
| `-v` | Show lines that do **not** match |
| `-n` | Show line numbers |
| `-r` | Search every file in a folder |
| `-c` | Count the matching lines |

`grep -rn "password" .` searches everything in this folder. It is a good check before you share a project.

## Pipes: the best idea in Linux

The `|` sends the output of one command into the next:

```bash session
printf 'Ada,Lagos,82\nBayo,Abuja,47\nChika,Enugu,91\nDayo,Lagos,63\nEfe,Ibadan,55\n' > people.csv
%%
cut -d, -f2 people.csv
cut -d, -f2 people.csv | sort | uniq -c
sort -t, -k3 -nr people.csv | head -n 2
```

Read the second one like a factory line:

1. `cut -d, -f2` takes the second column (the columns are separated by commas)
2. `sort` puts the same cities next to each other
3. `uniq -c` joins repeats and counts them

The third one sorts by column 3, as **n**umbers, in **r**everse, and keeps the top two.

## Answer a real question

Which address visited our website most?

```bash session
printf '10.0.0.5 GET /home 200\n10.0.0.9 GET /login 401\n10.0.0.9 GET /login 401\n10.0.0.5 GET /about 200\n10.0.0.9 GET /login 401\n10.0.0.7 GET /hom 404\n' > access.log
%%
cut -d' ' -f1 access.log | sort | uniq -c | sort -nr
grep 401 access.log | wc -l
```

Someone at `10.0.0.9` failed to sign in three times. Security teams do this every day.

## Find files

```bash session
mkdir -p site/css site/img; touch site/index.html site/about.html site/css/style.css site/img/logo.png
%%
find site -name "*.html" | sort
find site -type d | sort
```

`grep` looks **inside** files, and `find` looks for the files themselves. You can also search by size or age: `find . -size +100M` finds files over 100 MB, and `find . -mtime -1` finds those changed in the last day.

## Change text as it passes

```bash session
echo "I like tea and tea" | sed 's/tea/coffee/'
echo "I like tea and tea" | sed 's/tea/coffee/g'
echo "lagos" | tr a-z A-Z
```

`s/old/new/` means substitute. The `g` at the end means every match on the line, not only the first.

## Practice

From `people.csv`, show only the names of the people from Lagos, in alphabetical order.
