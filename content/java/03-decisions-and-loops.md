---
title: Decisions and Loops
summary: Choose what to do with if and switch, and repeat work with for and while.
quiz:
  - q: How many times does `for (int i = 0; i < 5; i++)` run?
    options: ["4", "5", "6"]
    answer: 1
    why: i takes the values 0, 1, 2, 3 and 4.
  - q: What does `&&` mean?
    options: ["and", "or", "not"]
    answer: 0
    why: Both sides must be true. Two bars mean or.
  - q: What is special about the arrow form of `switch`?
    options: ["It only works with numbers", "It is slower", "It does not need `break` and can give back a value"]
    answer: 2
    why: The older form with colons needs break after each case.
---

## if, else if, else

```java run
public class Main {
    public static void main(String[] args) {
        int score = 64;

        if (score >= 70) {
            System.out.println("Distinction");
        } else if (score >= 50) {
            System.out.println("Pass");
        } else {
            System.out.println("Try again");
        }

        boolean hasTicket = true;
        int age = 20;
        if (hasTicket && age >= 18) {
            System.out.println("Come in");
        }
        String result = score >= 50 ? "passed" : "did not pass";
        System.out.println("Ada " + result);
    }
}
```

## switch

```java run
public class Main {
    public static void main(String[] args) {
        String day = "Saturday";

        String plan = switch (day) {
            case "Saturday", "Sunday" -> "Rest";
            case "Friday" -> "Finish homework";
            default -> "Go to school";
        };
        System.out.println(plan);
    }
}
```

Older code uses `case "Friday":` with a `break;` after each one.

## for: when you know how many times

```java run
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) {
            System.out.println(i + " x 7 = " + i * 7);
        }
    }
}
```

## while: when you do not know

```java run
public class Main {
    public static void main(String[] args) {
        int savings = 0;
        int weeks = 0;
        while (savings < 10000) {
            savings += 1500;
            weeks++;
        }
        System.out.println(weeks + " weeks");
    }
}
```

## Skip and stop

```java run
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) continue;     // skip even numbers
            if (i > 7) break;             // stop completely
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
```

## Read what someone types

```java run
// input: 12
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Pick a number: ");
        if (in.hasNextInt()) {
            int n = in.nextInt();
            System.out.println("\nDouble is " + n * 2);
        } else {
            System.out.println("\nThat is not a whole number");
        }
    }
}
```

The first line, `// input: 12`, is only a note showing what we typed. `hasNextInt` checks before reading, so a word does not crash the program.

## Practice

Print the numbers from 1 to 20. For multiples of 3 print "Fizz", for multiples of 5 print "Buzz", and for both print "FizzBuzz".
