---
title: Arrays and Strings
summary: Keep many values together, and learn how C really stores text.
quiz:
  - q: An array has 5 items. What is the last position?
    options: ["5", "4", "6"]
    answer: 1
    why: Positions start at 0, so they go from 0 to 4.
  - q: What ends every C string?
    options: ["A hidden `\\0` character", "A full stop", "A new line"]
    answer: 0
    why: Functions such as strlen and printf stop when they reach it.
  - q: How do you compare two strings?
    options: ["`a == b`", "`a = b`", "`strcmp(a, b) == 0`"]
    answer: 2
    why: Two equals signs compare the addresses, not the letters.
---

## Arrays

```c run
#include <stdio.h>

int main(void) {
    int scores[] = {82, 47, 91, 63};
    int count = sizeof(scores) / sizeof(scores[0]);

    int total = 0;
    for (int i = 0; i < count; i++) {
        total += scores[i];
    }
    printf("First: %d\n", scores[0]);
    printf("Last: %d\n", scores[count - 1]);
    printf("Average: %.2f\n", (double) total / count);
    return 0;
}
```

Positions start at **0**. An array does not know its own length, so we divide its whole size by the size of one item.

## Past the end: C's most famous danger

```c
int scores[4] = {82, 47, 91, 63};
scores[10] = 5;      // there is no scores[10]!
```

Python would stop with an error. C may not. It can write over some **other** part of your program's memory, and the program may crash, give wrong answers, or seem fine until next month. Many security holes in real software come from this mistake. Always keep `i < count`.

**Tip:** While learning, compile with `-fsanitize=address`. Then your program stops and tells you exactly where it went past the end.

## Pass an array to a function

The length does not travel with the array, so pass it too:

```c run
#include <stdio.h>

int highest(const int values[], int count) {
    int best = values[0];
    for (int i = 1; i < count; i++) {
        if (values[i] > best) best = values[i];
    }
    return best;
}

int main(void) {
    int scores[] = {82, 47, 91, 63};
    printf("%d\n", highest(scores, 4));
    return 0;
}
```

`const` promises that the function will not change the array.

## Strings are arrays of characters

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[] = "Ada";

    printf("%s has %zu letters\n", name, strlen(name));
    printf("It uses %zu bytes\n", sizeof(name));
    for (int i = 0; name[i] != '\0'; i++) {
        printf("%d: %c\n", i, name[i]);
    }
    return 0;
}
```

Three letters, four bytes! C adds a hidden `'\0'` to mark the end. Always leave room for it.

## Work with strings

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    char city[] = "Lagos";
    char message[50];

    if (strcmp(city, "Lagos") == 0) {          // 0 means "the same"
        snprintf(message, sizeof(message), "Welcome to %s!", city);
        printf("%s\n", message);
    }
    return 0;
}
```

| To do this | Use |
|---|---|
| Get the length | `strlen(a)` |
| Compare | `strcmp(a, b) == 0` |
| Build or join text | `snprintf(out, sizeof(out), "...", ...)` |

`snprintf` never writes past the size you give it. Avoid the old `strcpy`, `strcat` and `sprintf`, which do not check.

## Read a line of text

```c run
// input: Ada Obi
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[40];
    if (fgets(name, sizeof(name), stdin) == NULL) return 1;
    name[strcspn(name, "\n")] = '\0';          // remove the Enter at the end
    printf("Hello, %s!\n", name);
    return 0;
}
```

`fgets` is safe because you tell it how much room there is.

## Practice

Read a word and print it backwards.
