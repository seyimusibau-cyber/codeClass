---
title: Variables and Types
summary: Store numbers and text, do sums, and join words together.
quiz:
  - q: What is `7 / 2` in Java?
    options: ["3.5", "3", "4"]
    answer: 1
    why: Both are whole numbers, so Java throws away the rest. Use 7 / 2.0 to get 3.5.
  - q: Which type holds text?
    options: ["`String`", "`char`", "`text`"]
    answer: 0
    why: String has a capital S. A char holds only one character.
  - q: How do you compare two Strings?
    options: ["`a == b`", "`a = b`", "`a.equals(b)`"]
    answer: 2
    why: Two equals signs ask if they are the same object, not the same letters.
---

```java run
public class Main {
    public static void main(String[] args) {
        String name = "Ada";
        int age = 17;
        double price = 1250.50;
        boolean isStudent = true;

        System.out.println(name + " is " + age);
        System.out.println("Price: " + price);
        System.out.println("Student? " + isStudent);
    }
}
```

| Type | Holds | Example |
|---|---|---|
| `int` | whole numbers, up to about 2 billion | `17` |
| `long` | bigger whole numbers | `8_000_000_000L` |
| `double` | decimals | `3.14` |
| `boolean` | true or false | `true` |
| `char` | one character | `'A'` |
| `String` | text | `"Ada"` |

## Types protect you

```java error
public class Main {
    public static void main(String[] args) {
        int age = "seventeen";
    }
}
```

Java found the mistake before the program even started.

## Sums

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println(7 + 2);
        System.out.println(7 / 2);        // whole numbers: the rest is thrown away
        System.out.println(7 % 2);        // the remainder
        System.out.println(7 / 2.0);      // now it is a decimal
        System.out.println(Math.pow(2, 10));
        System.out.println(Math.round(4.6));
    }
}
```

**Watch out:** `"Total: " + 2 + 3` gives `Total: 23`, because Java joins from left to right. Use brackets: `"Total: " + (2 + 3)`.

## Neat output

```java run
public class Main {
    public static void main(String[] args) {
        String item = "Backpack";
        double price = 14500;
        System.out.printf("%s costs N%,.2f%n", item, price);

        String line = String.format("%-10s|%5d", item, 3);
        System.out.println(line);
    }
}
```

`%s` is text, `%d` is a whole number, `%.2f` is a decimal with two places, and `%n` is a new line.

## Work with text

```java run
public class Main {
    public static void main(String[] args) {
        String city = "  Port Harcourt ";
        String clean = city.trim();

        System.out.println(clean.length());
        System.out.println(clean.toUpperCase());
        System.out.println(clean.contains("Port"));
        System.out.println(clean.substring(0, 4));
        System.out.println(clean.charAt(0));
        System.out.println("ada".equals("ADA"));
        System.out.println("ada".equalsIgnoreCase("ADA"));
    }
}
```

Always compare text with `.equals()`, never with `==`.

## var and final

```java run
public class Main {
    public static void main(String[] args) {
        var town = "Ibadan";           // Java works out that this is a String
        final double VAT = 0.075;      // final means it can never change
        System.out.println(town);
        System.out.println(1000 * (1 + VAT));
    }
}
```

**Remember:** For real money, use `BigDecimal` or whole kobo, not `double`. Decimals can have tiny errors: `0.1 + 0.2` is `0.30000000000000004`.

## Practice

Store the prices of three items. Print the total and the average with two decimal places.
