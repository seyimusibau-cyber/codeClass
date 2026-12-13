---
title: Shell Scripts
summary: Save your commands in a file and let the computer repeat them for you.
quiz:
  - q: What is `#!/bin/bash` on the first line?
    options: ["A comment that does nothing", "It says which program should run the file", "The author's name"]
    answer: 1
    why: The computer reads it to know that this is a Bash script.
  - q: Which is right?
    options: ["`name=\"Ada\"`", "`name = \"Ada\"`", "`$name = \"Ada\"`"]
    answer: 0
    why: Bash does not allow spaces around the equals sign.
  - q: Why write `"$file"` with quotes?
    options: ["It looks better", "It makes it faster", "Without them, a name with a space is split in two"]
    answer: 2
    why: Always quote your variables unless you have a good reason not to.
---

If you type the same commands every day, put them in a **script**.

```bash session
touch notes.txt timetable.txt
%%
cat > hello.sh << 'END'
#!/bin/bash
# My first script
name="Ada"
echo "Hello, $name"
echo "There are $(ls | wc -l) things in this folder"
END
chmod +x hello.sh
./hello.sh
```

- `#!/bin/bash` says which program runs the file
- `name="Ada"` makes a variable. **No spaces** around the `=`
- `$name` uses it
- `$(...)` runs a command and puts its answer there

## Give it information

```bash session
cat > greet.sh << 'END'
#!/bin/bash
if [ $# -eq 0 ]; then
  echo "Please give me a name"
  exit 1
fi
echo "Hello, $1. You gave me $# word(s)."
END
bash greet.sh
bash greet.sh Bayo
```

`$1` is the first word after the script's name, `$2` is the second, and `$#` is how many there are.

## Decide

```bash session
cat > check.sh << 'END'
#!/bin/bash
file="$1"
if [ -f "$file" ]; then
  echo "$file has $(wc -l < "$file") lines"
elif [ -d "$file" ]; then
  echo "$file is a folder"
else
  echo "I cannot find $file"
fi
END
bash check.sh check.sh
bash check.sh nothing.txt
```

| Test | True if |
|---|---|
| `[ -f "$x" ]` | it is a file |
| `[ -d "$x" ]` | it is a folder |
| `[ "$a" = "$b" ]` | the text is the same |
| `[ "$n" -gt 5 ]` | the number is greater than 5 |

The spaces inside the square brackets are needed.

## Repeat

```bash session
touch "class photo.jpg" trip.jpg notes.txt
%%
for photo in *.jpg; do echo "Found: $photo"; done
for n in 1 2 3; do echo "Copy $n"; done
```

Always put quotes around variables: `"$photo"`. Without them, `class photo.jpg` would become two words, `class` and `photo.jpg`.

## Make scripts safer

Put this line near the top:

```bash
set -euo pipefail
```

- `-e` stops at the first command that fails
- `-u` stops if you use a variable that does not exist
- `-o pipefail` notices a failure in the middle of a pipe

Without it, a script carries on after an error, which can do real damage.

**Tip:** Paste your script into [shellcheck.net](https://www.shellcheck.net). It finds common mistakes and explains them.

## Run it every day

`cron` runs commands on a timetable. Type `crontab -e` and add a line:

```text
30 18 * * 1-5  /home/ada/backup.sh
```

The five parts are minute, hour, day of the month, month and day of the week. This one means 6:30 pm, Monday to Friday.

## Practice

Write a script that takes a folder name and prints how many `.txt` files are in it.
