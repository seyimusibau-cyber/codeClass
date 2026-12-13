---
title: "Project: Student Records"
summary: Build a program that stores students, works out results and saves them to a file.
quiz:
  - q: Why check the result of `fopen`?
    options: ["To see the size of the file", "The file may not exist or may be protected", "To make it faster"]
    answer: 1
    why: It returns NULL if it fails, and using NULL crashes the program.
  - q: What does `qsort` need from you?
    options: ["A function that compares two items", "A sorted list", "A pointer to a file"]
    answer: 0
    why: It knows how to sort, but only you know what bigger means for your type.
  - q: Why does `add_student` return a `bool`?
    options: ["All functions must", "To print a message", "To tell the caller whether it worked"]
    answer: 2
    why: The list might be full or the score might be wrong.
---

This project uses structs, arrays, pointers, strings and something new: files.

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

#define MAX_STUDENTS 50

typedef struct {
    char name[30];
    int score;
} Student;

typedef struct {
    Student students[MAX_STUDENTS];
    int count;
} School;

bool add_student(School *school, const char *name, int score) {
    if (school->count == MAX_STUDENTS) return false;
    if (score < 0 || score > 100 || name[0] == '\0') return false;
    Student *s = &school->students[school->count];
    snprintf(s->name, sizeof(s->name), "%s", name);
    s->score = score;
    school->count++;
    return true;
}

double average(const School *school) {
    if (school->count == 0) return 0;
    int total = 0;
    for (int i = 0; i < school->count; i++) total += school->students[i].score;
    return (double) total / school->count;
}

int best_first(const void *a, const void *b) {
    const Student *x = a, *y = b;
    return (y->score > x->score) - (y->score < x->score);
}

bool save(const School *school, const char *path) {
    FILE *file = fopen(path, "w");
    if (file == NULL) return false;
    for (int i = 0; i < school->count; i++) {
        fprintf(file, "%d %s\n", school->students[i].score, school->students[i].name);
    }
    return fclose(file) == 0;
}

bool load(School *school, const char *path) {
    FILE *file = fopen(path, "r");
    if (file == NULL) return false;
    school->count = 0;
    char name[30];
    int score;
    while (fscanf(file, "%d %29[^\n]", &score, name) == 2) {
        add_student(school, name, score);
    }
    fclose(file);
    return true;
}

int main(void) {
    School school = {.count = 0};
    add_student(&school, "Ada Obi", 82);
    add_student(&school, "Bayo Ade", 47);
    add_student(&school, "Chika Eze", 91);
    if (!add_student(&school, "Dayo", 140)) printf("Dayo: that score is not possible\n");

    qsort(school.students, school.count, sizeof(Student), best_first);
    if (!save(&school, "school.txt")) return 1;

    School again = {.count = 0};
    if (!load(&again, "school.txt")) return 1;
    for (int i = 0; i < again.count; i++) {
        const Student *s = &again.students[i];
        printf("%d. %-12s %3d  %s\n", i + 1, s->name, s->score, s->score >= 50 ? "Pass" : "Try again");
    }
    printf("Average: %.1f\n", average(&again));
    return 0;
}
```

## Read it in pieces

1. **The types.** A `School` holds up to 50 students and how many there are.
2. **`add_student`** checks everything first. Bad data never gets in.
3. **`best_first`** tells `qsort` which of two students comes first.
4. **`save` and `load`** write and read a text file.
5. **`main`** is short, because the functions do the work.

## Files in C

| Code | Meaning |
|---|---|
| `fopen(path, "w")` | open for writing (this empties the file) |
| `fopen(path, "r")` | open for reading |
| `fopen(path, "a")` | open to add to the end |
| `fprintf`, `fscanf` | like `printf` and `scanf`, but with a file |
| `fclose(file)` | finish, and make sure everything is saved |

`%29[^\n]` reads up to 29 characters until the end of the line. The limit keeps us inside `name[30]`.

## Make it your own

1. Add a menu: add a student, list them, save, quit.
2. Add a function to find a student by name.
3. Replace the fixed 50 places with a list that grows, using `realloc`.

## Where to go next

- **C++** adds classes and safer tools on top of C
- **Arduino** boards use a kind of C++, so you can control lights and motors
- **Rust** does similar work, and its compiler prevents most memory mistakes
- The [Linux course](../linux/index.html), because C and Linux grew up together

Well done for finishing the course!
