---
title: Arrays, Lists and Maps
summary: Keep many values together, and look things up by name.
quiz:
  - q: What can an `ArrayList` do that an array cannot?
    options: ["Hold text", "Grow and shrink", "Be used in a loop"]
    answer: 1
    why: An array's length is fixed when you make it.
  - q: Which is right?
    options: ["`List<Integer>`", "`List<int>`", "`List(int)`"]
    answer: 0
    why: Lists hold objects, so use Integer, the object version of int.
  - q: What does `map.getOrDefault("Ada", 0)` return if Ada is missing?
    options: ["An error", "null", "0"]
    answer: 2
    why: The second value is used when the key is not there.
---

## Arrays: a fixed number of things

```java run
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] scores = {82, 47, 91, 63};

        System.out.println(scores[0]);
        System.out.println(scores.length);

        int total = 0;
        for (int score : scores) {
            total += score;
        }
        System.out.println("Average: " + (double) total / scores.length);

        Arrays.sort(scores);
        System.out.println(Arrays.toString(scores));
    }
}
```

Positions start at **0**. Read `for (int score : scores)` as "for each score in scores".

## Past the end

```java error
public class Main {
    public static void main(String[] args) {
        int[] scores = {82, 47, 91};
        System.out.println(scores[3]);
    }
}
```

There are three items, at positions 0, 1 and 2. Java stops the program and tells you the line.

## Lists: they can grow

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>();
        names.add("Chika");
        names.add("Ada");
        names.add("Bayo");
        names.remove("Chika");
        names.sort(null);              // null means the normal order

        System.out.println(names);
        System.out.println(names.size());
        System.out.println(names.get(0));
        System.out.println(names.contains("Efe"));
    }
}
```

`List<String>` means "a list of Strings". For numbers, write `List<Integer>`, because lists hold objects and not simple types such as `int`.

`List.of("a", "b")` makes a list that can never change. That is useful for fixed choices.

## Maps: look it up by name

```java run
import java.util.Map;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> prices = new TreeMap<>();
        prices.put("Backpack", 14500);
        prices.put("Pen pack", 1200);
        prices.put("Pen pack", 1300);          // replaces the old price

        System.out.println(prices.get("Pen pack"));
        System.out.println(prices.getOrDefault("Desk", 0));

        for (var entry : prices.entrySet()) {
            System.out.println(entry.getKey() + " = " + entry.getValue());
        }
    }
}
```

A `TreeMap` keeps the keys in order. A `HashMap` is faster but has no order.

## Count things

```java run
import java.util.Map;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        String text = "rice beans rice yam rice beans";
        Map<String, Integer> counts = new TreeMap<>();
        for (String word : text.split(" ")) {
            counts.merge(word, 1, Integer::sum);    // add 1, or start at 1
        }
        System.out.println(counts);
    }
}
```

## Which one?

| You need | Use |
|---|---|
| A fixed number of values | array |
| A list that changes | `ArrayList` |
| No repeats | `HashSet` |
| Find a value by its name or id | `HashMap` |

## Practice

Store five students and their scores in a map. Print everyone who scored 50 or more.
