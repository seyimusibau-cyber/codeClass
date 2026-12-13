---
title: Exceptions and Files
summary: Handle problems without crashing, and save your data to a file.
quiz:
  - q: What does `catch` do?
    options: ["Stops errors from ever happening", "Runs when the matching problem happens in the try block", "Closes the file"]
    answer: 1
    why: The program carries on from the catch block and does not crash.
  - q: What is good about `try (var in = Files.newBufferedReader(path))`?
    options: ["The file is closed for you, even after an error", "It reads faster", "It creates the file"]
    answer: 0
    why: This is called try-with-resources.
  - q: What is wrong with `catch (Exception e) { }`?
    options: ["It does not compile", "It is too slow", "It hides every problem, so you never find out what went wrong"]
    answer: 2
    why: Catch only what you can handle, and never leave it empty.
---

When something goes wrong, Java throws an **exception**. If nobody catches it, the program stops:

```java error
public class Main {
    public static void main(String[] args) {
        int age = Integer.parseInt("seventeen");
        System.out.println(age);
    }
}
```

## Catch it

```java run
public class Main {
    static int readAge(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            System.out.println("\"" + text + "\" is not a number, so I will use 0");
            return 0;
        }
    }

    public static void main(String[] args) {
        System.out.println(readAge("17"));
        System.out.println(readAge("seventeen"));
    }
}
```

**Watch out:** Never write an empty `catch`. It hides the problem, and you will spend hours looking for it.

## Throw your own

```java run
public class Main {
    static void enrol(String name, int age) {
        if (age < 5) {
            throw new IllegalArgumentException(name + " is too young");
        }
        System.out.println(name + " is enrolled");
    }

    public static void main(String[] args) {
        try {
            enrol("Ada", 17);
            enrol("Tobi", 3);
            enrol("Bayo", 19);
        } catch (IllegalArgumentException e) {
            System.out.println("Problem: " + e.getMessage());
        } finally {
            System.out.println("Finished");
        }
    }
}
```

Bayo was never enrolled. When an exception is thrown, Java jumps straight to the `catch`. `finally` runs either way.

## Write and read a file

```java run
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Path path = Path.of("names.txt");
        try {
            Files.write(path, List.of("Ada", "Bayo", "Chika"));
            for (String name : Files.readAllLines(path)) {
                System.out.println("Hello, " + name);
            }
        } catch (IOException e) {
            System.out.println("Could not use the file: " + e.getMessage());
        }
    }
}
```

Anything can go wrong with a file: it may be missing, protected, or the disk may be full. So Java **makes** you deal with `IOException`:

```java error
import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) {
        String text = Files.readString(Path.of("notes.txt"));
        System.out.println(text);
    }
}
```

This is a **checked** exception. Either catch it, or add `throws IOException` to the method to pass it on.

## Big files, line by line

```java run
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) throws IOException {
        Path path = Path.of("scores.txt");
        Files.writeString(path, "82\n47\nabsent\n91\n");

        int total = 0, count = 0;
        try (var reader = Files.newBufferedReader(path)) {
            String line;
            while ((line = reader.readLine()) != null) {
                if (line.matches("\\d+")) {
                    total += Integer.parseInt(line);
                    count++;
                }
            }
        }
        System.out.println(count + " scores, total " + total);
    }
}
```

`try (...)` with brackets is called **try-with-resources**. It closes the file for you, even if something goes wrong.

## Practice

Write a program that reads numbers from a file, skips the lines that are not numbers, and prints how many it skipped.
