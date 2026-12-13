---
title: Forms
summary: Ask people for information with text boxes, choices and buttons.
quiz:
  - q: How do you connect a label to its box?
    options: ["They only need to be near each other", "The label's `for` matches the box's `id`", "They need the same `name`"]
    answer: 1
    why: Then clicking the label puts the cursor in the box, and screen readers read the label aloud.
  - q: What does `name` do on an input?
    options: ["It names the answer when the form is sent", "It shows text in the box", "It makes the box required"]
    answer: 0
    why: The server receives pairs such as email=ada@example.com.
  - q: Can a server trust data because the form checked it?
    options: ["Yes, always", "Yes, if every box is required", "No, the server must check it again"]
    answer: 2
    why: Anyone can send data without using your form.
---

## Labels and boxes

```html run
<form>
  <p>
    <label for="name">Your name</label><br>
    <input id="name" name="name" autocomplete="name">
  </p>
  <p>
    <label for="email">Email</label><br>
    <input id="email" name="email" type="email" autocomplete="email">
  </p>
  <button>Send</button>
</form>
```

The `for` on the label matches the `id` on the box. Try clicking the words "Your name": the cursor jumps into the box.

**Remember:** Every box needs a label. A `placeholder` is not enough, because it disappears when you start typing.

## The type matters

```html run
<form>
  <p><label>Age <input type="number" name="age" min="5" max="100"></label></p>
  <p><label>Date of birth <input type="date" name="dob"></label></p>
  <p><label>Phone <input type="tel" name="phone"></label></p>
  <p><label>Password <input type="password" name="pw"></label></p>
</form>
```

On a phone, the right type brings up the right keyboard. Here the box is **inside** the label, which is another way to connect them.

## Choices

```html run
<form>
  <fieldset>
    <legend>Which class? (choose one)</legend>
    <label><input type="radio" name="class" value="morning"> Morning</label>
    <label><input type="radio" name="class" value="evening"> Evening</label>
  </fieldset>
  <p><label><input type="checkbox" name="news" value="yes"> Send me news</label></p>
  <p>
    <label for="course">Course</label>
    <select id="course" name="course">
      <option value="">Choose one</option>
      <option value="py">Python</option>
      <option value="web">Web design</option>
    </select>
  </p>
  <p><label for="msg">Message</label><br><textarea id="msg" name="msg" rows="3"></textarea></p>
</form>
```

Radio buttons with the **same `name`** are one group, so only one can be chosen.

## Let the browser check

```html run
<form>
  <p><label>Name (required) <input name="name" required minlength="2"></label></p>
  <p><label>Email (required) <input name="email" type="email" required></label></p>
  <button>Join</button>
</form>
```

Press **Join** with empty boxes and the browser explains what is missing.

## Where does it go?

```html
<form action="/join" method="post">
```

- `action` is the address that receives the answers
- `method="post"` sends them in the body of the request. `get` puts them in the address, so never use it for private information

HTML can only **send** the answers. A server, written in something like [Node.js](../node/index.html) or [PHP](../php/index.html), has to receive them.

**Watch out:** The browser's checks help honest people. They do not stop anyone who means harm, so the server must check everything again.

## Practice

Make a form to join a football team: name, age, position (choose one) and a message.
