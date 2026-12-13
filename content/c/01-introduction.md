---
title: C Introduction
summary: Why people still learn C, how to compile a program, and what each line means.
quiz:
  - q: What does a compiler do?
    options: ["Finds your files", "Turns your C code into a program the computer can run", "Draws the screen"]
    answer: 1
    why: You write text. The compiler turns it into machine instructions.
  - q: Where does every C program start?
    options: ["In `main`", "At the top of the file", "At the first `printf`"]
    answer: 0
    why: The computer calls main first, wherever it is in the file.
  - q: What does `\n` do?
    options: ["Prints the letter n", "Ends the program", "Starts a new line"]
    answer: 2
    why: The backslash gives n a special meaning.
---

**C** was made in 1972 and it is still everywhere: in Windows, Linux, phones, cars, washing machines and the inside of Python itself. Many universities teach it first, because it shows you how a computer really works.

## Your first program

```c run
#include <stdio.h>

int main(void) {
    printf("Hello, world!\n");
    return 0;
}
```

Line by line:

- `#include <stdio.h>` brings in tools for printing and reading (**st**andar**d** **i**nput and **o**utput)
- `int main(void)` is where every program starts
- `printf` prints text, and `\n` starts a new line
- `return 0;` tells the computer that everything went well
- every statement ends with a semicolon `;`

## Compile, then run

Python runs your code directly. C has an extra step: a **compiler** turns your text into a program.

```bash
gcc main.c -o main
./main
```

The first line makes a program called `main`. The second line runs it.

## Get a compiler

| Computer | What to do |
|---|---|
| Linux | `sudo apt install build-essential` |
| Mac | `xcode-select --install` |
| Windows | Install WSL, then follow the Linux line |
| No installation | Search for "online C compiler" |

**Note:** The outputs in this course come from a real compiler, but C cannot run inside these pages. Use one of the options above to try the examples.

## When you make a mistake

Here the semicolon is missing:

```c error
#include <stdio.h>

int main(void) {
    printf("Hello")
    return 0;
}
```

Read the line number first. Sometimes the real mistake is on the line **before**, as with a missing semicolon.

**Tip:** Always compile with warnings on: `gcc -Wall -Wextra main.c -o main`. The compiler then tells you about things that are allowed but probably wrong.

## Comments

```c
// A note on one line
/* A note that can
   cover several lines */
```

## Practice

Print your name, your town and your favourite food on three lines.
