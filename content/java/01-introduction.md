---
title: Java Introduction
summary: What Java is used for, how to run your first program, and what each word means.
quiz:
  - q: What must the file be called if it contains `public class Main`?
    options: ["main.txt", "Main.java", "Any name"]
    answer: 1
    why: The file name must match the public class, with the same capital letters.
  - q: Where does a Java program start?
    options: ["In the `main` method", "At the first class", "At the bottom of the file"]
    answer: 0
    why: Java looks for a method called main.
  - q: What is the JDK?
    options: ["A website", "A type of variable", "The tools you need to write and run Java"]
    answer: 2
    why: JDK stands for Java Development Kit. It includes the compiler.
---

**Java** is used in banks, Android phones, big company systems and games such as Minecraft. It came out in 1995 with a promise: write your program once and run it on any computer.

## Your first program

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, world!");
    }
}
```

That is a lot of words for one line of output! Here is what they mean:

- `public class Main` is a box that holds your code. The file must be called `Main.java`
- `public static void main(String[] args)` is where every program starts. Copy it for now; each word will make sense by the end of the course
- `System.out.println(...)` prints a line
- every statement ends with a semicolon `;`

## A shorter way

In Java 25 and later, beginners can leave most of that out:

```java run
void main() {
    IO.println("Hello, world!");
}
```

We use the longer form in this course, because it works in every version and you will see it at school and at work.

## Install Java

Download the **JDK** (Java Development Kit) from [adoptium.net](https://adoptium.net). Choose the newest LTS version. Then, in a terminal:

```bash
java --version
java Main.java
```

Many people use a free editor such as IntelliJ IDEA Community or VS Code.

**Note:** Java cannot run inside these pages. The outputs are real, but to try the examples you need Java on your computer or a website such as [dev.java/playground](https://dev.java/playground/).

## When you make a mistake

```java error
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello")
    }
}
```

Java checks your whole program **before** it runs, and tells you the line. Here the semicolon is missing.

**Watch out:** Capital letters matter. `System` is right and `system` is an error.

## Comments

```java
// A note on one line
/* A note that can
   cover several lines */
```

## Practice

Print your name, your town and your favourite food on three lines.
