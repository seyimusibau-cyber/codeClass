---
title: Installing and Managing Programs
summary: Install software, see what is running, and stop a program that is stuck.
quiz:
  - q: What does `apt update` do?
    options: ["Upgrades every program", "Refreshes the list of available software", "Restarts the computer"]
    answer: 1
    why: "It only updates the list. `apt upgrade` installs the new versions."
  - q: What should you try first to stop a stuck program?
    options: ["`kill` with its process number", "`kill -9`", "Pulling out the plug"]
    answer: 0
    why: A normal kill lets the program save its work and close. Use -9 only if that fails.
  - q: What does `&` at the end of a command do?
    options: ["Runs it twice", "Saves the output", "Runs it in the background so you can keep typing"]
    answer: 2
    why: The job carries on while you use the terminal.
---

Some commands on this page need a real Linux computer and administrator rights, so we show them without output.

## Install software

On Ubuntu and Debian, the tool is `apt`:

```bash
sudo apt update              # refresh the list of software
sudo apt install git         # install a program
sudo apt upgrade             # install newer versions of everything
sudo apt remove git          # take it off
apt search music player      # look for something
```

| System | Tool |
|---|---|
| Ubuntu, Debian, WSL | `apt` |
| Fedora, Red Hat | `dnf` |
| Arch | `pacman` |
| Mac | `brew` (you install it yourself) |

Software from these tools has been checked and is easy to update. Be careful with instructions that tell you to download a script and run it at once, such as `curl ... | sudo bash`. Read the script first.

## What is running?

A running program is called a **process**, and each one has a number, the **PID**.

```bash
ps aux                # every process
ps aux | grep python  # only the ones about python
top                   # live view, busiest first. Press q to leave
```

## Stop a program

```bash
sleep 300 &           # wait for 300 seconds, in the background
jobs                  # what did I start?
kill %1               # stop job number 1
```

`sleep 300` does nothing for five minutes, so it is safe to practise on. For any other program, find its PID and use `kill 4821`.

`kill` asks politely, so the program can save and close. If it ignores you, `kill -9 4821` forces it. Use that last, because unsaved work is lost.

## Work in the background

| Type | What it does |
|---|---|
| `command &` | Starts it in the background |
| `Ctrl + C` | Stops the one in front |
| `Ctrl + Z` | Pauses the one in front |
| `bg`, `fg` | Continues it in the background, or brings it to the front |

## Did it work?

Every command leaves a number behind. `0` means success, and anything else means a problem:

```bash session
echo "hello" > file.txt
%%
grep hello file.txt
echo $?
grep goodbye file.txt
echo $?
mkdir new && echo "Made it"
mkdir new 2> /dev/null || echo "It is already there"
```

- `&&` runs the next command only if the first **worked**
- `||` runs it only if the first **failed**
- `/dev/null` is a black hole. Anything you send there disappears

## Space and services

```bash
df -h                        # free space on each disk
du -sh photos                # the size of one folder
free -h                      # memory
sudo systemctl status nginx  # is the web server running?
sudo systemctl restart nginx
journalctl -u nginx -n 50    # its last 50 log lines
```

When a server misbehaves, look at three things first: is the disk full, is the service running, and what do the logs say?

## Practice

Start `sleep 200 &`, find its PID with `ps`, stop it, and check that it has gone.
