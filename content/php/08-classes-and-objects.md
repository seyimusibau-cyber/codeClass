---
title: Classes and Objects
summary: Model real things with classes, constructor promotion, readonly properties, methods and enums.
quiz:
  - q: How do you call a method on an object?
    options: ["$obj.method()", "$obj->method()", "$obj::method()"]
    answer: 1
    why: PHP uses the arrow -> for properties and methods of an object.
  - q: What does `private` mean on a property?
    options: ["Only code inside the class can use it", "It can never change", "It is deleted"]
    answer: 0
    why: Private properties are hidden from code outside the class.
  - q: What does `$this` refer to?
    options: ["The current object", "The class name", "The last variable"]
    answer: 0
    why: Inside a method, $this is the object the method was called on.
---

A **class** is a blueprint; an **object** is one thing made from it. Laravel, WordPress plugins and almost all modern PHP are built from classes.

## A first class

```php run
<?php
class Student
{
    private array $scores = [];

    public function __construct(
        public readonly string $name,
        public string $className,
    ) {}

    public function addScore(int $score): void
    {
        $this->scores[] = $score;
    }

    public function average(): float
    {
        return $this->scores ? array_sum($this->scores) / count($this->scores) : 0;
    }

    public function summary(): string
    {
        return sprintf("%s (%s): average %.1f", $this->name, $this->className, $this->average());
    }
}

$ada = new Student("Ada", "SS2");
$ada->addScore(82);
$ada->addScore(74);
echo $ada->summary(), "\n";
echo $ada->name, "\n";
```

- `__construct` runs when you write `new Student(...)`. Putting `public` in front of a parameter creates the property for you (**constructor promotion**).
- `readonly` means the name can be set once and never changed.
- `$this->scores` means "this object's scores".
- `->` reaches into an object.

## Protecting data

```php run
<?php
class Wallet
{
    private float $balance = 0;

    public function deposit(float $amount): void
    {
        if ($amount <= 0) {
            throw new InvalidArgumentException("Deposit must be positive");
        }
        $this->balance += $amount;
    }

    public function withdraw(float $amount): string
    {
        if ($amount > $this->balance) {
            return "Insufficient funds";
        }
        $this->balance -= $amount;
        return "Withdrew $amount";
    }

    public function balance(): float
    {
        return $this->balance;
    }
}

$w = new Wallet();
$w->deposit(5000);
echo $w->withdraw(7000), "\n";
echo $w->withdraw(2000), "\n";
echo "Balance: ", $w->balance(), "\n";

try {
    $w->deposit(-50);
} catch (InvalidArgumentException $e) {
    echo "Error: ", $e->getMessage(), "\n";
}
```

## Inheritance

A class can **extend** another and reuse its code:

```php run
<?php
class Person
{
    public function __construct(public string $name) {}

    public function introduce(): string
    {
        return "I am {$this->name}";
    }
}

class Teacher extends Person
{
    public function __construct(string $name, public string $subject)
    {
        parent::__construct($name);
    }

    public function introduce(): string
    {
        return parent::introduce() . " and I teach {$this->subject}";
    }
}

echo (new Person("Tobi"))->introduce(), "\n";
echo (new Teacher("Mrs Okafor", "Chemistry"))->introduce(), "\n";
```

## Enums

An **enum** lists a fixed set of allowed values:

```php run
<?php
enum Subject: string
{
    case Maths = "Mathematics";
    case Bio = "Biology";
    case Phy = "Physics";
}

$s = Subject::Phy;
echo $s->value, "\n";
echo Subject::from("Biology")->name, "\n";
var_dump(Subject::tryFrom("Physic"));   // a typo gives null, not a wrong subject
```

## Practice

Write a `BankAccount` class with a readonly owner, a private balance, and `deposit` and `withdraw` methods that refuse negative amounts.
