---
title: Sharing State
summary: When two components need the same information, move it up to their parent.
quiz:
  - q: Two components need the same state. Where should it live?
    options: ["In both of them", "In their closest shared parent", "In a CSS file"]
    answer: 1
    why: The parent owns it and passes it down to both, so they always agree.
  - q: How does a child change state that its parent owns?
    options: ["It calls a function the parent passed as a prop", "It changes the prop", "It reloads the page"]
    answer: 0
    why: For example, the child calls onAdd and the parent updates its state.
  - q: What is context good for?
    options: ["Making the page faster", "Saving data in a database", "Giving a value to many components without passing it through each one"]
    answer: 2
    why: Good examples are the language, the theme or the signed-in user.
---

A shop page has a product list and a basket. Both must know what is in the basket. If each kept its own copy, the two would disagree.

## Move the state up

```jsx run
import { useState } from "react";

function Products({ items, onAdd }) {
  return (
    <ul>
      {items.map((item) => (
        <li key={item.id}>{item.name} ₦{item.price} <button onClick={() => onAdd(item)}>Add</button></li>
      ))}
    </ul>
  );
}

function Basket({ basket }) {
  const total = basket.reduce((sum, item) => sum + item.price, 0);
  return <p>🛒 {basket.length} items, ₦{total}</p>;
}

function App() {
  const [basket, setBasket] = useState([]);
  const items = [
    { id: 1, name: "Pen pack", price: 1200 },
    { id: 2, name: "Lunch box", price: 4200 },
  ];

  return (
    <>
      <Basket basket={basket} />
      <Products items={items} onAdd={(item) => setBasket([...basket, item])} />
    </>
  );
}
```

- `App` **owns** the basket
- `Basket` receives it and shows it
- `Products` receives a function, and calls it to say "someone wants this"

This is called **lifting state up**.

## Where should state live?

Ask these questions in order:

1. Can I work it out from something I already have? Then it is **not** state.
2. Does only one component need it? Keep it there.
3. Do several need it? Put it in their closest shared parent.

## When the parent is far away

Passing a prop through five components that do not use it is tiring. **Context** lets any component below read a value directly:

```jsx run
import { createContext, useContext, useState } from "react";

const Language = createContext("en");
const words = { en: "Welcome!", yo: "Ẹ káàbọ̀!", fr: "Bienvenue !" };

function Greeting() {
  const lang = useContext(Language);
  return <h2>{words[lang]}</h2>;
}

function Page() {
  return <main><Greeting /></main>;          // Page knows nothing about the language
}

function App() {
  const [lang, setLang] = useState("en");
  return (
    <Language value={lang}>
      <select aria-label="Language" value={lang} onChange={(e) => setLang(e.target.value)}>
        <option value="en">English</option>
        <option value="yo">Yorùbá</option>
        <option value="fr">Français</option>
      </select>
      <Page />
    </Language>
  );
}
```

Use context for things the whole page needs, such as the language, the theme or who is signed in. For everything else, props are clearer.

**Note:** Older code writes `<Language.Provider value={lang}>`. It does the same thing.

## Practice

Add a "Remove" button beside each item in the basket. Which component should own the function that removes it?
