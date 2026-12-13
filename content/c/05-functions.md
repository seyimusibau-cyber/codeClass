---
title: Functions
summary: Give a name to a piece of work, pass it values, and get an answer back.
quiz:
  - q: What does `void` mean in `void greet(void)`?
    options: ["The function is broken", "It returns nothing and takes nothing", "It is private"]
    answer: 1
    why: The first void is the return type, and the second says there are no arguments.
  - q: A function changes its `int` argument. What happens to the caller's variable?
    options: ["Nothing, the function has a copy", "It changes too", "It becomes zero"]
    answer: 0
    why: C passes copies. To change the original, you pass its address.
  - q: What is a function prototype?
    options: ["A test", "A slow function", "A line that tells the compiler about a function before it is used"]
    answer: 2
    why: The compiler reads from top to bottom, so it must hear about a function first.
---

```c run
#include <stdio.h>

double add_vat(double price) {
    return price * 1.075;
}

int main(void) {
    printf("%.2f\n", add_vat(1000));
    printf("%.2f\n", add_vat(4200));
    return 0;
}
```

- `double` at the start is the type of the **answer**
- `(double price)` is the value the function **needs**
- `return` sends the answer back

## Functions that only do something

```c run
#include <stdio.h>

void line(int length) {
    for (int i = 0; i < length; i++) printf("-");
    printf("\n");
}

int main(void) {
    line(12);
    printf("  RECEIPT\n");
    line(12);
    return 0;
}
```

`void` means it gives nothing back.

## Tell the compiler first

The compiler reads from top to bottom. If you want `main` at the top, add a **prototype**: the first line of the function with a semicolon.

```c run
#include <stdio.h>

int largest(int a, int b);      // prototype: "this function exists below"

int main(void) {
    printf("%d\n", largest(12, 30));
    return 0;
}

int largest(int a, int b) {
    return a > b ? a : b;
}
```

In bigger projects, prototypes go in **header files** that end in `.h`. That is what `stdio.h` is.

## C passes copies

```c run
#include <stdio.h>

void try_to_change(int n) {
    n = 999;
    printf("Inside:  %d\n", n);
}

int main(void) {
    int n = 5;
    try_to_change(n);
    printf("Outside: %d\n", n);
    return 0;
}
```

The function got a **copy** of 5, so the original did not change. To change it, you need a pointer. That is two lessons away.

## A function can call itself

```c run
#include <stdio.h>

int factorial(int n) {
    if (n <= 1) return 1;            // the stopping point
    return n * factorial(n - 1);
}

int main(void) {
    printf("%d\n", factorial(5));
    return 0;
}
```

This is **recursion**. Without a stopping point, it would go on until the program ran out of memory.

## Practice

Write a function `is_even` that returns a `bool`, and use it to print the even numbers from 1 to 20.
