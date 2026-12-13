---
title: Networks and Servers
summary: Download from the web, and control another computer from yours.
quiz:
  - q: What is SSH for?
    options: ["Sending emails", "Safely controlling another computer from your terminal", "Making websites faster"]
    answer: 1
    why: Everything you type and see is encrypted.
  - q: Which SSH key file can you share?
    options: ["The one ending in `.pub`", "The one without `.pub`", "Both"]
    answer: 0
    why: The public key is safe to share. The private key must never leave your computer.
  - q: What does `curl -I https://example.com` show?
    options: ["The whole page", "Your internet speed", "Only the headers, such as the status code"]
    answer: 2
    why: It is a quick way to check if a site is up.
---

These commands talk to other computers, so your results will be different. Try them in your own terminal.

## Is the network working?

```bash
ping -c 3 example.com      # can I reach it? (3 tries)
curl -I https://example.com  # what does the website answer?
ip addr                    # my own address (on Linux)
```

A good answer from `curl -I` starts with something like `HTTP/2 200`. The 200 means OK.

## Download things

```bash
curl -O https://example.com/file.zip        # keep the same name
curl -o data.json https://example.com/api   # choose a name
curl -s https://example.com/api | less      # look at it without saving
```

## SSH: be there without being there

Most servers are in a building you will never visit. You control them with **SSH** (Secure Shell):

```bash
ssh ada@203.0.113.10
```

That means: sign in as `ada` on the computer at that address. Now everything you type happens **there**. Type `exit` to come back.

**Watch out:** Look at the start of the line before you type anything risky. It shows which computer you are on. Many disasters began with a command typed in the wrong window.

## Keys are better than passwords

```bash
ssh-keygen -t ed25519
ssh-copy-id ada@203.0.113.10
```

The first command makes two files:

| File | What it is | Share it? |
|---|---|---|
| `id_ed25519.pub` | The public key, like a padlock | Yes |
| `id_ed25519` | The private key, which opens it | **Never** |

The second one puts your padlock on the server. After that, your key lets you in. GitHub uses the same kind of keys.

## Copy files between computers

```bash
scp report.pdf ada@203.0.113.10:/home/ada/
rsync -av --dry-run website/ ada@203.0.113.10:/var/www/site/
rsync -av website/ ada@203.0.113.10:/var/www/site/
```

`rsync` only sends what has changed, so it is fast. `--dry-run` shows what **would** happen. Use it first.

## Pack files together

```bash session
mkdir photos; echo "one" > photos/a.txt; echo "two" > photos/b.txt
%%
tar -czf photos.tar.gz photos
tar -tzf photos.tar.gz | sort
mkdir restored
tar -xzf photos.tar.gz -C restored
ls restored/photos
```

- `c` creates, `t` lists and `x` extracts
- `z` makes it smaller, and `f` says the file name comes next

## Look after a server

1. Sign in with keys, and switch off passwords.
2. Install updates often.
3. Use a firewall that only opens the ports you need.
4. Do not work as `root`. Use `sudo` when you need it.
5. Back up, and test that you can restore.

## Practice

Check the status code of three websites with `curl -I`. Then pack a folder, list what is inside, and unpack it somewhere else.
