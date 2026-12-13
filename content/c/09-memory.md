---
title: Memory
summary: Ask for memory while the program runs, and give it back when you finish.
quiz:
  - q: What must follow every successful `malloc`, sooner or later?
    options: ["`printf`", "`free`", "`return`"]
    answer: 1
    why: Otherwise the memory stays in use. That is called a memory leak.
  - q: What does `malloc` return if there is no memory?
    options: ["`NULL`", "0 items", "An error message"]
    answer: 0
    why: Always check before you use the result.
  - q: What is "use after free"?
    options: ["A free program", "Calling free early to save time", "Using memory you already gave back"]
    answer: 2
    why: Something else may now be using that memory. It is a serious bug and a common security hole.
---

So far the size of everything was fixed when you wrote the code. But what if you do not know how many students there will be?

## Ask for memory

```c run
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int count = 5;
    int *squares = malloc(count * sizeof(int));
    if (squares == NULL) {
        printf("Not enough memory\n");
        return 1;
    }

    for (int i = 0; i < count; i++) {
        squares[i] = (i + 1) * (i + 1);
    }
    for (int i = 0; i < count; i++) {
        printf("%d ", squares[i]);
    }
    printf("\n");

    free(squares);
    return 0;
}
```

1. `malloc` asks for a number of **bytes**, and gives you an address
2. Check that it is not `NULL`
3. Use it like an array
4. `free` gives it back

Think of borrowing a library book: ask, use it, return it.

## Two kinds of memory

| | Stack | Heap |
|---|---|---|
| Used for | Normal variables | What you get from `malloc` |
| Size | Small | Large |
| Cleaned up | When the function ends | Only when you call `free` |

## Grow a list

`realloc` changes the size and keeps what was there:

```c run
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int size = 2, used = 0;
    int *list = malloc(size * sizeof(int));
    if (list == NULL) return 1;

    for (int n = 10; n <= 50; n += 10) {
        if (used == size) {
            int *bigger = realloc(list, 2 * size * sizeof(int));
            if (bigger == NULL) { free(list); return 1; }
            list = bigger;
            size *= 2;
            printf("Grew to %d places\n", size);
        }
        list[used++] = n;
    }
    printf("Holding %d numbers, and the last is %d\n", used, list[used - 1]);
    free(list);
    return 0;
}
```

Python's lists do this for you. Now you know how!

**Note:** We keep the result of `realloc` in `bigger` first. If it fails, it returns `NULL`, and we still have the old list.

## Four mistakes to avoid

| Mistake | What happens |
|---|---|
| Forgetting `free` | **Memory leak**: the program uses more and more |
| Using memory after `free` | Wrong values, crashes or security holes |
| Calling `free` twice | Usually a crash |
| Asking for too few bytes | You write over something else |

**Tip:** Let tools find these for you. Compile with `gcc -g -fsanitize=address main.c`, or run your program with `valgrind ./main` on Linux. They give you the exact line.

## Who frees it?

If a function returns memory from `malloc`, whoever calls it must free it. Say so in a comment:

```c run
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Returns new memory. The caller must free it.
char *shout(const char *text) {
    size_t length = strlen(text);
    char *result = malloc(length + 2);       // one for '!' and one for '\0'
    if (result == NULL) return NULL;
    snprintf(result, length + 2, "%s!", text);
    return result;
}

int main(void) {
    char *message = shout("Goal");
    if (message == NULL) return 1;
    printf("%s\n", message);
    free(message);
    return 0;
}
```

## Practice

Ask the user how many scores they have, use `malloc` to make room, read them, and print the average. Do not forget `free`.
