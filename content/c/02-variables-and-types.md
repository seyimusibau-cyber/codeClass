---
title: Variables and Types
summary: Store numbers and letters, print them properly, and avoid the division surprise.
quiz:
  - q: What is `7 / 2` in C?
    options: ["3.5", "3", "4"]
    answer: 1
    why: Both are whole numbers, so the answer is a whole number and the rest is thrown away.
  - q: Which code prints a `double`?
    options: ["`%f`", "`%d`", "`%s`"]
    answer: 0
    why: d is for int, f is for decimals and s is for text.
  - q: What is in a local variable you never gave a value?
    options: ["Always 0", "An empty string", "Anything at all, so you must not use it"]
    answer: 2
    why: C does not clean the memory for you. Always give a starting value.
---

In C you must say what **type** each variable is.

```c run
#include <stdio.h>

int main(void) {
    int age = 17;
    double price = 1250.50;
    char grade = 'A';

    printf("Age: %d\n", age);
    printf("Price: %.2f\n", price);
    printf("Grade: %c\n", grade);
    return 0;
}
```

| Type | Holds | Print with |
|---|---|---|
| `int` | whole numbers, up to about 2 billion | `%d` |
| `long long` | very large whole numbers | `%lld` |
| `double` | decimals | `%f`, or `%.2f` for 2 places |
| `char` | one character, in single quotes | `%c` |
| `char[]` | text, in double quotes | `%s` |

`printf` replaces each `%` code with the next value. If the code and the type do not match, you get rubbish, so keep warnings on.

## Sums

```c run
#include <stdio.h>

int main(void) {
    printf("%d\n", 7 + 2);
    printf("%d\n", 7 / 2);      // whole numbers: the rest is thrown away
    printf("%d\n", 7 % 2);      // the remainder
    printf("%.1f\n", 7 / 2.0);  // one decimal is enough to get a decimal answer
    return 0;
}
```

**Watch out:** `7 / 2` is `3`, not `3.5`. This causes many bugs, especially in averages. Turn one side into a `double` first:

```c run
#include <stdio.h>

int main(void) {
    int total = 250, students = 4;
    printf("Wrong: %d\n", total / students);
    printf("Right: %.2f\n", (double) total / students);
    return 0;
}
```

`(double) total` is a **cast**. It treats the value as another type.

## Change a variable

```c run
#include <stdio.h>

int main(void) {
    int score = 10;
    score = score + 5;
    score += 5;         // the same thing, shorter
    score++;            // add one
    printf("%d\n", score);

    const double VAT = 0.075;   // const means it can never change
    printf("%.2f\n", 1000 * (1 + VAT));
    return 0;
}
```

## Give it a value first

```c error
#include <stdio.h>

int main(void) {
    int total;
    printf("%d\n", total);
    return 0;
}
```

C does not set variables to zero for you. An unset variable holds whatever was in that piece of memory before. With warnings on, the compiler catches many of these.

## How big is a type?

```c run
#include <stdio.h>
#include <limits.h>

int main(void) {
    printf("int uses %zu bytes\n", sizeof(int));
    printf("The largest int is %d\n", INT_MAX);
    return 0;
}
```

Going past the largest value is called **overflow**, and C does not promise what happens next. For big numbers, use `long long`.

## Practice

Store the prices of three items. Print the total and the average with two decimal places.
