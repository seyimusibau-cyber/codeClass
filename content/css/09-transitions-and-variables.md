---
title: Variables and Movement
summary: Keep your colours in one place, and add small movements that help people.
quiz:
  - q: How do you use a CSS variable called `--brand`?
    options: ["`color: --brand;`", "`color: var(--brand);`", "`color: $brand;`"]
    answer: 1
    why: var() reads the value.
  - q: Where do you write `transition`?
    options: ["On the normal state, so it is smooth both ways", "Only inside :hover", "In the HTML"]
    answer: 0
    why: If it is only in :hover, the movement back is sudden.
  - q: What does `prefers-reduced-motion` tell you?
    options: ["The computer is slow", "The battery is low", "The person asked for less movement"]
    answer: 2
    why: Movement can make some people feel dizzy or sick.
---

## Variables

Do you use the same green in twenty places? Give it a name and change it once.

```html run
<style>
  :root { --brand: #0f7f82; --space: 16px; --round: 10px; }
  body { font-family: sans-serif; }
  h2 { color: var(--brand); }
  .btn { background: var(--brand); color: white; border: 0; padding: var(--space); border-radius: var(--round); }
</style>
<h2>Join the class</h2>
<button class="btn">Sign up</button>
```

`:root` means the whole page, so every rule can use them. Change `--brand` to `#7a3fd1` and everything follows.

## Smooth changes

```html run
<style>
  .btn { background: #14213d; color: white; border: 0; padding: 14px 22px; border-radius: 10px; font-size: 16px;
         transition: background 0.2s, transform 0.2s; }
  .btn:hover { background: #0f7f82; transform: translateY(-3px); }
</style>
<p><button class="btn">Move over me</button></p>
```

`transition: background 0.2s` means: when the background changes, take 0.2 seconds. Between 0.15 and 0.3 seconds feels quick but smooth.

**Tip:** Animate `transform` and `opacity` when you can. They are the easiest for the browser, so they stay smooth on cheap phones.

| Transform | Effect |
|---|---|
| `translateY(-3px)` | Moves up 3px |
| `scale(1.05)` | Grows by 5% |
| `rotate(10deg)` | Turns 10 degrees |

## Keyframes: movement on its own

```html run
<style>
  .loader { width: 34px; height: 34px; border: 5px solid #e3e7ef; border-top-color: #0f7f82; border-radius: 50%; animation: spin 1s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .loader { animation-duration: 4s; } }
</style>
<div class="loader"></div>
<p>Loading…</p>
```

## Be kind

Movement makes some people feel ill, and they can ask for less in their phone or computer settings. Respect that:

```css
@media (prefers-reduced-motion: reduce) {
  * { animation: none; transition: none; }
}
```

Use movement to **explain** something: this button can be pressed, this is loading, this card just opened. If it explains nothing, leave it out.

## Practice

Make a card that rises a little and gets a deeper shadow when the mouse is over it. Keep all its colours in variables.
