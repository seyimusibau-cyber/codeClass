---
title: "Project: Exam Practice Quiz"
summary: Combine classes, enums, arrays, functions and match into a quiz that marks answers and scores each subject.
quiz:
  - q: Why is Subject an enum?
    options: ["Enums are faster", "A typo in a subject name cannot create a new, wrong subject", "PHP needs enums for arrays"]
    answer: 1
    why: Only the listed cases exist, so every question belongs to a real subject.
  - q: Which function pairs each question with the student's choice by position?
    options: ["array_map with two arrays", "array_filter", "sort"]
    answer: 0
    why: array_map can walk two arrays side by side.
---

Time to bring the course together: a quiz that marks a student's answers for exam practice (WAEC, JAMB or university exams), shows corrections, gives a grade and scores each subject. The same logic could sit behind a real website form.

## The complete program

```php run
<?php
declare(strict_types=1);

enum Subject: string
{
    case Maths = "Mathematics";
    case English = "English";
    case Biology = "Biology";
    case Physics = "Physics";
}

final class Question
{
    public function __construct(
        public readonly Subject $subject,
        public readonly string $text,
        public readonly array $options,
        public readonly int $answer,
    ) {}

    public function isCorrect(int $choice): bool
    {
        return $choice === $this->answer;
    }
}

function getGrade(int $percent): string
{
    return match (true) {
        $percent >= 75 => "A",
        $percent >= 60 => "B",
        $percent >= 50 => "C",
        default => "F",
    };
}

$questions = [
    new Question(Subject::Maths, "Simplify 2^3 x 2^2", ["2^5", "2^6", "4^5", "2^1"], 0),
    new Question(Subject::Biology, "Which organelle is the powerhouse of the cell?", ["Nucleus", "Ribosome", "Mitochondrion", "Vacuole"], 2),
    new Question(Subject::Physics, "What is the SI unit of force?", ["Joule", "Newton", "Watt", "Pascal"], 1),
    new Question(Subject::Maths, "What is 15% of 200?", ["15", "20", "30", "45"], 2),
    new Question(Subject::English, "Choose the correctly spelt word.", ["Accomodate", "Accommodate", "Acommodate", "Acomodate"], 1),
];

$choices = [0, 2, 3, 2, 0];   // on a website, these would come from $_POST

$results = array_map(
    fn(Question $q, int $c) => ["q" => $q, "choice" => $c, "correct" => $q->isCorrect($c)],
    $questions,
    $choices,
);

foreach ($results as $r) {
    if (!$r["correct"]) {
        echo "Wrong: {$r['q']->text}\n";
        echo "  You chose \"{$r['q']->options[$r['choice']]}\", the answer is \"{$r['q']->options[$r['q']->answer]}\"\n";
    }
}

$score = count(array_filter($results, fn($r) => $r["correct"]));
$percent = (int) round($score / count($results) * 100);
echo "\nScore: $score/" . count($results) . " ($percent%), Grade " . getGrade($percent) . "\n";

$bySubject = [];
foreach ($results as $r) {
    $name = $r["q"]->subject->value;
    $bySubject[$name] ??= ["right" => 0, "total" => 0];
    $bySubject[$name]["total"]++;
    $bySubject[$name]["right"] += (int) $r["correct"];
}

echo "\nBy subject:\n";
foreach ($bySubject as $name => $s) {
    printf("  %-12s %d/%d\n", $name, $s["right"], $s["total"]);
}
```

## How it works

1. **`enum Subject`** fixes the list of subjects, so a typo cannot invent a new one.
2. **`Question`** uses constructor promotion and `readonly` properties: once a question is created, nobody can change its answer.
3. **`array_map`** walks the questions and choices side by side and builds one result per question.
4. **`array_filter`** keeps the correct results, and `count` turns them into a score.
5. **`??=`** creates a subject's counter the first time we see it.

## Make it a web page

Put the questions in a form with radio buttons named `answer[0]`, `answer[1]` and so on, post it back to the same page, and read the choices with:

```php
$choices = array_map("intval", $_POST["answer"] ?? []);
```

Remember to wrap anything you echo in `htmlspecialchars()`.

## You finished the PHP course!

You can now write modern, strictly typed PHP with arrays, functions, classes and enums, handle forms safely, and speak JSON. That is the foundation for WordPress development, Laravel applications and the back ends of countless websites.

**Where next?** Install **Composer** (PHP's package manager) and try **Laravel**, the most popular PHP framework.
