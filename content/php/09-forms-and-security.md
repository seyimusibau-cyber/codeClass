---
title: Forms, Input and Security
summary: Read form data with $_GET and $_POST, validate it, and protect pages from XSS and SQL injection.
quiz:
  - q: Where does data from a form sent with method="post" appear?
    options: ["$_GET", "$_POST", "$_FORM"]
    answer: 1
    why: POST form fields arrive in the $_POST array.
  - q: Why use htmlspecialchars() when showing user input?
    options: ["To make text bold", "To stop the input being run as HTML or JavaScript (XSS)", "To save it to a database"]
    answer: 1
    why: It turns < and > into harmless text so injected scripts cannot run.
  - q: What is the safe way to put user input in a SQL query?
    options: ["Join it into the SQL string", "Use a prepared statement with placeholders", "Remove the quotes first"]
    answer: 1
    why: Prepared statements keep data separate from the SQL, which prevents SQL injection.
---

Websites take input from users: sign-up forms, search boxes, comments. Handling that input safely is the most important skill a PHP developer has.

## A form and the page that receives it

```php
<!-- form.html -->
<form action="register.php" method="post">
  <input name="name" placeholder="Your name">
  <input name="email" type="email" placeholder="Email">
  <button>Register</button>
</form>
```

```php
<?php
// register.php
$name = trim($_POST["name"] ?? "");
$email = trim($_POST["email"] ?? "");
```

`$_POST` holds fields from a `method="post"` form; `$_GET` holds values from the address bar, like `search.php?q=physics`.

## Validating input

Never trust input. Check every field:

```php run
<?php
function validate(array $input): array
{
    $errors = [];
    $name = trim($input["name"] ?? "");
    $email = trim($input["email"] ?? "");
    $age = filter_var($input["age"] ?? "", FILTER_VALIDATE_INT, ["options" => ["min_range" => 10, "max_range" => 100]]);

    if ($name === "") $errors[] = "Name is required";
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $errors[] = "Email is not valid";
    if ($age === false) $errors[] = "Age must be a whole number from 10 to 100";
    return $errors;
}

// pretend these arrays came from $_POST
print_r(validate(["name" => "Ada", "email" => "ada@example.com", "age" => "16"]));
print_r(validate(["name" => " ", "email" => "ada@", "age" => "sixteen"]));
```

## Danger 1: Cross-site scripting (XSS)

If you print user input straight into a page, an attacker can type HTML or JavaScript and it will run in other visitors' browsers:

```php run
<?php
$comment = '<script>steal(document.cookie)</script>Nice post!';

echo "Unsafe: ", $comment, "\n";
echo "Safe:   ", htmlspecialchars($comment), "\n";
```

The safe version turns `<` into `&lt;`, so the browser shows the text instead of running it.

**Remember:** Every time you echo something that came from a user, wrap it in `htmlspecialchars()`. Frameworks like Laravel do this for you automatically in their templates.

## Danger 2: SQL injection

Building a SQL query by joining strings lets attackers rewrite your query:

```php run
<?php
$typed = "' OR '1'='1";
$sql = "SELECT * FROM users WHERE email = '$typed'";
echo $sql, "\n";
```

That query now matches **every user**. The fix is a **prepared statement**, where the data travels separately from the SQL:

```php
<?php
$pdo = new PDO("mysql:host=localhost;dbname=school", "user", "password");

$stmt = $pdo->prepare("SELECT * FROM users WHERE email = ?");
$stmt->execute([$email]);          // the email can never change the query
$user = $stmt->fetch();
```

## Passwords

Never store passwords as plain text. PHP has the right tools built in:

```php run
<?php
$hash = password_hash("my-secret-pass", PASSWORD_DEFAULT);
echo strlen($hash) > 50 ? "Stored a hash, not the password\n" : "";
var_dump(password_verify("my-secret-pass", $hash));
var_dump(password_verify("wrong-guess", $hash));
```

## Practice

Write a `validateScore(array $input)` function that checks `$input["score"]` is a whole number from 0 to 100 and returns a list of error messages.
