---
title: Loops
summary: Repeat work with for, while and do-while.
quiz:
  - q: How many times does `for (int i = 0; i < 5; i++)` run?
    options: ["4", "5", "6"]
    answer: 1
    why: i takes the values 0, 1, 2, 3 and 4.
  - q: Which loop always runs at least once?
    options: ["`do ... while`", "`while`", "`for`"]
    answer: 0
    why: It checks the condition at the end.
  - q: What does `continue` do?
    options: ["Ends the program", "Leaves the loop", "Skips to the next turn of the loop"]
    answer: 2
    why: break leaves the loop, and continue goes to the next turn.
---

## for: when you know how many times

```c run
#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 5; i++) {
        printf("%d x 7 = %d\n", i, i * 7);
    }
    return 0;
}
```

The three parts in the brackets are: **start**, **keep going while**, and **after each turn**.

## while: when you do not know

```c run
#include <stdio.h>

int main(void) {
    int savings = 0, weeks = 0;
    while (savings < 10000) {
        savings += 1500;
        weeks++;
    }
    printf("%d weeks, with N%d saved\n", weeks, savings);
    return 0;
}
```

**Watch out:** If the condition never becomes false, the loop never ends. Press `Ctrl + C` to stop the program.

## do while: at least once

```c run
// input: 0 15 7
#include <stdio.h>

int main(void) {
    int n = 0;
    do {
        printf("Type a number from 1 to 10: ");
        if (scanf("%d", &n) != 1) return 1;
        printf("%d\n", n);
    } while (n < 1 || n > 10);
    printf("Thank you, you chose %d\n", n);
    return 0;
}
```

This is good for asking again until the answer makes sense.

## break and continue

```c run
#include <stdio.h>

int main(void) {
    for (int i = 1; i <= 10; i++) {
        if (i % 2 == 0) continue;   // skip even numbers
        if (i > 7) break;           // stop completely
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
```

## A loop inside a loop

```c run
#include <stdio.h>

int main(void) {
    for (int row = 1; row <= 4; row++) {
        for (int star = 1; star <= row; star++) {
            printf("*");
        }
        printf("\n");
    }
    return 0;
}
```

For each row, the inner loop runs from the beginning again.

## Practice

Print the numbers from 1 to 20. For multiples of 3 print "Fizz", for multiples of 5 print "Buzz", and for multiples of both print "FizzBuzz".
