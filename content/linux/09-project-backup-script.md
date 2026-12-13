---
title: "Project: A Backup Script"
summary: Write a script that backs up a folder, checks itself and deletes old copies.
quiz:
  - q: Why does the script list the archive after making it?
    options: ["To make it smaller", "To prove that the backup can be read", "To slow it down"]
    answer: 1
    why: A backup you cannot open is not a backup.
  - q: Why does the script keep only the newest three?
    options: ["So the disk does not fill up", "Three is the limit in Linux", "Old files are dangerous"]
    answer: 0
    why: Without this, a daily backup slowly fills the disk.
  - q: The laptop is stolen. Are backups on the same laptop enough?
    options: ["Yes", "Yes, if they are compressed", "No, keep a copy somewhere else"]
    answer: 2
    why: A good rule is three copies, on two kinds of storage, with one in another place.
---

Let's put it all together. The script must:

1. Check that it was given a real folder
2. Pack the folder into one file with the date in its name
3. Make sure the backup can be read
4. Keep the three newest backups and delete the rest

## The script

```bash session
mkdir -p school/notes; echo "Maths" > school/timetable.txt; echo "Fractions" > school/notes/week1.txt; date() { echo "2026-01-15_1830"; }; export -f date
%%
cat > backup.sh << 'END'
#!/bin/bash
set -euo pipefail

folder="${1:-}"
store="$HOME/backups"
keep=3

if [ ! -d "$folder" ]; then
  echo "Usage: backup.sh FOLDER" >&2
  exit 1
fi

mkdir -p "$store"
name="$(basename "$folder")"
file="$store/$name-$(date +%Y-%m-%d_%H%M).tar.gz"

tar -czf "$file" "$folder"

if tar -tzf "$file" > /dev/null; then
  echo "Saved $(basename "$file")"
else
  echo "The backup is damaged!" >&2
  exit 1
fi

# The names contain the date, so sorting by name puts the newest first
ls "$store/$name"-*.tar.gz | sort -r | tail -n +$((keep + 1)) | while read -r old; do
  rm -- "$old"
  echo "Deleted $(basename "$old")"
done
END
bash backup.sh
bash backup.sh school
ls backups
```

## Does the tidy-up work?

Let's pretend we already have some older backups:

```bash session
mkdir -p school backups; echo "Maths" > school/timetable.txt; touch backups/school-2026-01-{11,12,13,14}_1830.tar.gz; date() { echo "2026-01-15_1830"; }; export -f date; printf '%s\n' 'set -euo pipefail' 'folder="$1"; store="$HOME/backups"; keep=3; name="$(basename "$folder")"' 'file="$store/$name-$(date +%Y-%m-%d_%H%M).tar.gz"; tar -czf "$file" "$folder"; echo "Saved $(basename "$file")"' 'ls "$store/$name"-*.tar.gz | sort -r | tail -n +$((keep + 1)) | while read -r old; do rm -- "$old"; echo "Deleted $(basename "$old")"; done' > backup.sh
%%
ls backups
bash backup.sh school
ls backups
```

The two oldest have gone and the newest three stay.

## New things in this script

| Code | Meaning |
|---|---|
| `${1:-}` | The first word, or nothing if it is missing |
| `basename` | Only the last part of an address |
| `>&2` | Send this message to the error output |
| `date +%Y-%m-%d_%H%M` | Today's date and time, such as `2026-01-15_1830` |
| `tail -n +4` | Everything from line 4 onwards |
| `rm -- "$old"` | `--` means "no more options", which is safer with odd names |

## Restore it

A backup only matters if you can get your files back. Practise this before you need it:

```bash
mkdir restored
tar -xzf backups/school-2026-01-15_1830.tar.gz -C restored
```

## Run it every evening

First allow it to run with `chmod +x backup.sh`. Then type `crontab -e` and add this line for 6:30 pm every day:

```text
30 18 * * *  /home/ada/backup.sh /home/ada/school >> /home/ada/backup.log 2>&1
```

## Make it your own

1. Let the person choose how many backups to keep.
2. Stop with a clear message if the disk is nearly full.
3. Copy the newest backup to another computer with `rsync`.

**Remember:** Follow the 3-2-1 rule. Keep **three** copies, on **two** kinds of storage, with **one** somewhere else.

## Where to go next

- [Git and GitHub](../git/index.html), which you use in the same terminal
- **Docker**, to pack a program with everything it needs
- A small cloud server, to practise on for real

Well done for finishing the course!
