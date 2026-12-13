---
title: Lambdas and Streams
summary: Filter, change and summarise lists in a few clear lines.
quiz:
  - q: What is `s -> s.length()`?
    options: ["A comment", "A small function that takes s and gives its length", "A type of loop"]
    answer: 1
    why: The value goes in on the left of the arrow, and the answer comes out on the right.
  - q: What does `filter` do?
    options: ["Keeps the items that pass a test", "Changes every item", "Sorts the list"]
    answer: 0
    why: map changes items, and filter chooses them.
  - q: Why does `Optional` exist?
    options: ["To make code longer", "To store many values", "To show clearly that there may be no answer"]
    answer: 2
    why: An empty list has no largest item. Optional makes you think about that.
---

A **lambda** is a tiny function with no name. Put it where a method needs to know **what to do**.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(List.of("Chika", "Ada", "Bayo"));

        names.forEach(name -> System.out.println("Hello, " + name));
        names.sort((a, b) -> a.length() - b.length());
        System.out.println(names);
    }
}
```

`name -> ...` means: take a name, and do this with it.

## Streams

A **stream** passes a list through a line of steps, like a factory:

```java run
import java.util.List;

public class Main {
    record Student(String name, String city, int score) {}

    public static void main(String[] args) {
        var students = List.of(
            new Student("Ada", "Lagos", 82),
            new Student("Bayo", "Abuja", 47),
            new Student("Chika", "Enugu", 91),
            new Student("Dayo", "Lagos", 63));

        List<String> passed = students.stream()
            .filter(s -> s.score() >= 50)      // keep some
            .map(Student::name)                // change each one
            .sorted()
            .toList();                         // collect the result

        System.out.println(passed);
    }
}
```

Read it from top to bottom: keep those with 50 or more, take the names, sort them, make a list. `Student::name` is a short way to write `s -> s.name()`.

| Step | What it does |
|---|---|
| `filter` | keeps items that pass a test |
| `map` | changes each item into something else |
| `sorted` | puts them in order |
| `limit(3)` | keeps the first three |
| `toList` | gives you a list |

The original list never changes.

## Work out numbers

```java run
import java.util.List;

public class Main {
    public static void main(String[] args) {
        var scores = List.of(82, 47, 91, 63);

        int total = scores.stream().mapToInt(Integer::intValue).sum();
        double average = scores.stream().mapToInt(Integer::intValue).average().orElse(0);
        long passed = scores.stream().filter(s -> s >= 50).count();

        System.out.println(total + " " + average + " " + passed);
    }
}
```

## There may be no answer

What is the largest number in an empty list? There isn't one. Java uses `Optional` to say so:

```java run
import java.util.Comparator;
import java.util.List;
import java.util.Optional;

public class Main {
    static void showBest(List<Integer> scores) {
        Optional<Integer> best = scores.stream().max(Comparator.naturalOrder());
        System.out.println(best.map(b -> "Best: " + b).orElse("No scores yet"));
    }

    public static void main(String[] args) {
        showBest(List.of(82, 91, 63));
        showBest(List.of());
    }
}
```

## Put into groups

```java run
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.stream.Collectors;

public class Main {
    record Student(String name, String city) {}

    public static void main(String[] args) {
        var students = List.of(new Student("Ada", "Lagos"), new Student("Bayo", "Abuja"),
                               new Student("Dayo", "Lagos"));

        Map<String, List<String>> byCity = students.stream()
            .collect(Collectors.groupingBy(Student::city, TreeMap::new,
                     Collectors.mapping(Student::name, Collectors.toList())));
        System.out.println(byCity);
    }
}
```

This is like `GROUP BY` in [SQL](../sql/counting-and-grouping.html).

**Tip:** A stream is not always better. If a simple `for` loop is easier to read, use the loop.

## Practice

From a list of words, make a new list of the words longer than four letters, in capitals and in alphabetical order.
