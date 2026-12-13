---
title: Structs
summary: Group facts that belong together into your own type.
quiz:
  - q: What is a struct good for?
    options: ["Repeating code", "Keeping related values together", "Making programs faster"]
    answer: 1
    why: A student's name, age and score belong together.
  - q: "`s` is a pointer to a struct. How do you read its age?"
    options: ["`s->age`", "`s.age`", "`s:age`"]
    answer: 0
    why: The arrow follows the pointer and then picks the field.
  - q: Why pass `const Student *s` to a function?
    options: ["It is the only way", "To let the function change it", "It avoids copying the struct, and promises not to change it"]
    answer: 2
    why: Only an address is copied, and const protects the original.
---

A student has a name, an age and a score. Three separate arrays would be hard to keep in step. A **struct** keeps the facts together:

```c run
#include <stdio.h>

typedef struct {
    char name[30];
    int age;
    double score;
} Student;

int main(void) {
    Student ada = {"Ada", 17, 82.5};
    ada.age = 18;
    printf("%s is %d and scored %.1f\n", ada.name, ada.age, ada.score);
    return 0;
}
```

`typedef struct { ... } Student;` makes a new type called `Student`. Use a dot to reach each **field**.

## Name the fields

```c run
#include <stdio.h>

typedef struct {
    int width;
    int height;
} Box;

int main(void) {
    Box b = {.height = 20, .width = 30};
    printf("Area: %d\n", b.width * b.height);
    return 0;
}
```

This is easier to read, and the order does not matter.

## A list of structs

```c run
#include <stdio.h>

typedef struct {
    char name[30];
    int price;
    int in_stock;
} Product;

int main(void) {
    Product shop[] = {
        {"Backpack", 14500, 3},
        {"Calculator", 8500, 0},
        {"Pen pack", 1200, 40},
    };
    int count = sizeof(shop) / sizeof(shop[0]);
    int value = 0;

    for (int i = 0; i < count; i++) {
        value += shop[i].price * shop[i].in_stock;
        printf("%-12s %6d %s\n", shop[i].name, shop[i].price,
               shop[i].in_stock ? "" : "(sold out)");
    }
    printf("Stock is worth N%d\n", value);
    return 0;
}
```

`%-12s` uses 12 spaces and starts on the left. `%6d` uses 6 and ends on the right. That makes neat columns.

## Structs and functions

Passing a struct copies the whole thing. Passing a **pointer** copies only an address, and lets the function change the original:

```c run
#include <stdio.h>

typedef struct {
    char name[30];
    int points;
} Player;

void add_points(Player *p, int points) {
    p->points += points;
}

void show(const Player *p) {
    printf("%s: %d\n", p->name, p->points);
}

int main(void) {
    Player ada = {"Ada", 10};
    add_points(&ada, 5);
    show(&ada);
    return 0;
}
```

`p->points` is a short way to write `(*p).points`.

## A list of choices: enum

```c run
#include <stdio.h>

typedef enum { WAITING, PAID, SENT } Status;

int main(void) {
    Status order = PAID;
    const char *names[] = {"Waiting", "Paid", "Sent"};
    printf("%s\n", names[order]);
    if (order != SENT) printf("Please send this order\n");
    return 0;
}
```

`PAID` is much clearer than a mysterious `1`.

## Practice

Make a `Book` struct with a title, an author and a number of pages. Store three books and print the longest one.
