---
title: Pointers
summary: The idea that makes C special, explained slowly with street addresses.
quiz:
  - q: What does a pointer hold?
    options: ["A copy of a value", "The address of a value in memory", "The name of a variable"]
    answer: 1
    why: With the address you can read or change the value that lives there.
  - q: "`int *p = &age;` What is `*p`?"
    options: ["The value of age", "The address of age", "p times something"]
    answer: 0
    why: The star follows the address to the value.
  - q: What should you do before using a pointer that may be NULL?
    options: ["Add one to it", "Print it", "Check that it is not NULL"]
    answer: 2
    why: NULL points to nothing, and following it crashes the program.
---

Every variable lives somewhere in memory, and each place has an **address**, like a house on a street.

- A normal variable is a **house** with something inside
- A **pointer** is a piece of paper with a house's address on it

```c run
#include <stdio.h>

int main(void) {
    int age = 17;
    int *p = &age;            // p holds the address of age

    printf("age is %d\n", age);
    printf("*p is %d\n", *p);

    *p = 18;                  // go to that address and change what is there
    printf("age is now %d\n", age);
    return 0;
}
```

| Code | Say it like this |
|---|---|
| `&age` | the address of age |
| `int *p` | p is a pointer to an int |
| `*p` | the value at the address in p |

We changed `age` without using its name!

## Why is this useful?

Remember that functions get **copies**. If you give a function the **address**, it can change the original:

```c run
#include <stdio.h>

void swap(int *a, int *b) {
    int keep = *a;
    *a = *b;
    *b = keep;
}

int main(void) {
    int x = 1, y = 2;
    swap(&x, &y);
    printf("x = %d, y = %d\n", x, y);
    return 0;
}
```

This is why `scanf` needs `&age`. It must put a value into **your** variable.

## Give back two answers

A function can only `return` one thing, but it can fill in several addresses:

```c run
#include <stdio.h>
#include <stdbool.h>

bool divide(int a, int b, int *answer, int *rest) {
    if (b == 0) return false;
    *answer = a / b;
    *rest = a % b;
    return true;
}

int main(void) {
    int answer, rest;
    if (divide(17, 5, &answer, &rest)) {
        printf("17 / 5 = %d, remainder %d\n", answer, rest);
    }
    if (!divide(1, 0, &answer, &rest)) {
        printf("You cannot divide by zero\n");
    }
    return 0;
}
```

## Pointers and arrays

The name of an array acts like the address of its first item:

```c run
#include <stdio.h>

int main(void) {
    int scores[] = {82, 47, 91};
    int *p = scores;

    printf("%d\n", *p);         // the first
    printf("%d\n", *(p + 1));   // one step along
    printf("%d\n", p[2]);       // the same idea, easier to read
    return 0;
}
```

That is why a function can change an array you pass to it: it gets the address, not a copy.

## Pointing at nothing

`NULL` means "this pointer points nowhere". Following it crashes your program, so check first:

```c run
#include <stdio.h>
#include <string.h>

int main(void) {
    const char *email = "ada@example.com";
    const char *at = strchr(email, '@');    // NULL if there is no @

    if (at == NULL) {
        printf("That is not an email address\n");
    } else {
        printf("The site is %s\n", at + 1);
    }
    return 0;
}
```

**Remember:** Three rules prevent most pointer bugs. Give every pointer a value. Check for `NULL`. Never use the address of something that no longer exists, such as a local variable of a function that has ended.

## Practice

Write a function `void add_bonus(int *score, int bonus)` that adds the bonus but never goes above 100.
