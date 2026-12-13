---
title: Input and Decisions
summary: Read what someone types, check it, and choose what to do.
quiz:
  - q: Why is there an `&` in `scanf("%d", &age)`?
    options: ["It means and", "It gives scanf the address of age, so it can change it", "It makes the number positive"]
    answer: 1
    why: Without the address, scanf cannot put anything into your variable.
  - q: What is wrong with `if (x = 5)`?
    options: ["It sets x to 5 and does not compare", "Nothing", "It needs a semicolon"]
    answer: 0
    why: One equals sign stores a value. Two compare.
  - q: What happens in a `switch` if you forget `break`?
    options: ["The program stops", "Nothing at all", "It carries on into the next case"]
    answer: 2
    why: This is called falling through, and it is usually a mistake.
---

## Read a number

```c run
// input: 17
#include <stdio.h>

int main(void) {
    int age = 0;
    printf("How old are you? ");
    if (scanf("%d", &age) != 1) {
        printf("That is not a number.\n");
        return 1;
    }
    printf("\nNext year you will be %d.\n", age + 1);
    return 0;
}
```

The first line, `// input: 17`, is only a note showing what we typed for this example.

`&age` means "the **address** of age": the place in memory where `scanf` should put the number. You will learn more about addresses in the lesson on pointers.

`scanf` returns how many values it managed to read. Always check it, because people type all sorts of things.

## if, else if, else

```c run
// input: 64
#include <stdio.h>

int main(void) {
    int score = 0;
    if (scanf("%d", &score) != 1 || score < 0 || score > 100) {
        printf("Please type a score from 0 to 100.\n");
        return 1;
    }

    if (score >= 70) {
        printf("Distinction\n");
    } else if (score >= 50) {
        printf("Pass\n");
    } else {
        printf("Try again\n");
    }
    return 0;
}
```

| Symbol | Meaning |
|---|---|
| `==` `!=` | equal, not equal |
| `<` `<=` `>` `>=` | less, at most, more, at least |
| `&&` | and |
| `\|\|` | or |
| `!` | not |

## One equals sign or two?

```c error
#include <stdio.h>

int main(void) {
    int pin = 1111;
    if (pin = 1234) {
        printf("Welcome!\n");
    }
    return 0;
}
```

One `=` **stores** 1234 in `pin`. The result is not zero, so C treats it as true and lets everybody in! With warnings on, the compiler stops you. For comparing, use `==`.

In C, `0` means false and every other number means true. For clearer code, use `bool`:

```c run
#include <stdio.h>
#include <stdbool.h>

int main(void) {
    int age = 20;
    bool has_ticket = true;
    bool can_enter = age >= 18 && has_ticket;

    printf("%s\n", can_enter ? "Come in" : "Sorry");
    return 0;
}
```

`condition ? a : b` gives `a` if the condition is true, and `b` if it is not.

## switch

```c run
#include <stdio.h>

int main(void) {
    int day = 6;
    switch (day) {
        case 6:
        case 7:
            printf("Weekend\n");
            break;
        case 1:
            printf("Back to school\n");
            break;
        default:
            printf("Weekday\n");
    }
    return 0;
}
```

Do not forget `break`, or C carries on into the next case.

## Practice

Ask for two numbers and print the larger one. What should it say when they are equal?
