---
title: Working Together
summary: Pull requests, reviews and forks, the way real teams build software.
quiz:
  - q: What is a pull request?
    options: ["A way to download a project", "A request to merge your branch, where others can review it first", "A complaint about a bug"]
    answer: 1
    why: The team can discuss the change before it goes into main.
  - q: You want to improve a project you do not own. What do you do first?
    options: ["Fork it", "Push to its main branch", "Email the code"]
    answer: 0
    why: A fork is your own copy on GitHub. You change it, then open a pull request.
  - q: Which review comment is most helpful?
    options: ["This is bad", "Why?", "This crashes when the list is empty. Could we check for that first?"]
    answer: 2
    why: It says what is wrong, when it happens, and suggests what to do.
---

In a team, nobody changes `main` directly. They make a branch and open a **pull request** (PR). It says: "Here is my work. Please look at it, then bring it in."

## The cycle

```bash
git switch main
git pull                              # 1. start from the newest version
git switch -c add-opening-hours       # 2. make a branch
# ... work, then add and commit ...
git push -u origin add-opening-hours  # 3. send the branch to GitHub
```

4. Open the project on GitHub and click **Compare & pull request**.
5. Explain what you changed and why.
6. Others read it, ask questions and suggest changes.
7. You push more commits to the same branch. The PR updates by itself.
8. When it is approved, click **Merge**.

Then clean up on your computer:

```bash
git switch main
git pull
git branch -d add-opening-hours
```

## A good pull request

```text
Add opening hours to the contact page

Why: customers keep calling to ask when we open.
What: a small table under the phone number.
How to check: open contact.html on a phone and on a laptop.
```

- **Keep it small.** People read 100 lines carefully. Nobody reads 3,000
- **Do one thing.** A bug fix and a new design should be two PRs
- **Read your own diff first.** You will often find the mistake yourself

## Review kindly

- Talk about the **code**, not the person: "this function", not "you"
- Ask: "What happens if the name is empty?"
- Say what is good as well
- Make it clear which comments are important and which are only ideas

## Help a project you do not own

You cannot push to someone else's repo, so:

1. Click **Fork**. You get your own copy on GitHub.
2. Clone your fork, make a branch, commit and push.
3. Open a pull request from your fork to the original.

Start small: fix a spelling mistake in the instructions. Read the `CONTRIBUTING.md` file first, if there is one.

## Issues

The **Issues** tab is a list of bugs and ideas. A good bug report says:

1. What I did
2. What I expected
3. What happened instead, with the exact error

If your PR description says `Closes #12`, issue 12 is closed when the PR is merged.

## Let a robot check

**GitHub Actions** can run your tests on every pull request. Save this as `.github/workflows/test.yml` in a Node project:

```yaml
name: Tests
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: npm ci
      - run: npm test
```

A green tick means the tests passed. Newer versions of these actions may be out, so check their pages.

## Practice

Ask a friend to make a pull request on one of your projects. Review it, ask for one change, then merge it.
