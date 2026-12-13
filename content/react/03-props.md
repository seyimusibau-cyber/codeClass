---
title: Props
summary: Give each component its own information, so one component can be used everywhere.
quiz:
  - q: What are props?
    options: ["A component's private memory", "Values passed into a component", "CSS styles"]
    answer: 1
    why: They work like the arguments of a function.
  - q: How do you pass the number 5?
    options: ["`count={5}`", "`count=\"{5}\"`", "`count=5`"]
    answer: 0
    why: Curly brackets pass a JavaScript value. Quotes always pass text.
  - q: Can a component change its own props?
    options: ["Yes, any time", "Only numbers", "No, props are read-only"]
    answer: 2
    why: The parent owns them. For something that changes, use state.
---

## Pass values in

```jsx run
function Card({ name, price }) {
  return (
    <p><strong>{name}</strong>: ₦{price.toLocaleString("en")}</p>
  );
}

function App() {
  return (
    <div>
      <Card name="Backpack" price={14500} />
      <Card name="Calculator" price={8500} />
      <Card name="Pen pack" price={1200} />
    </div>
  );
}
```

`name` and `price` are **props**, short for properties. They look like HTML attributes, and the component receives them as one object. `{ name, price }` takes them out of that object.

- Text can go in quotes: `name="Backpack"`
- Everything else goes in curly brackets: `price={14500}`, `isNew={true}`

## A value to use when nothing is given

```jsx run
function Hello({ name = "student" }) {
  return <p>Welcome, {name}!</p>;
}

function App() {
  return (
    <>
      <Hello name="Bayo" />
      <Hello />
    </>
  );
}
```

## Pass a whole object

```jsx run
function Profile({ person }) {
  return <p>{person.name} lives in {person.city}.</p>;
}

function App() {
  const ada = { name: "Ada", city: "Lagos" };
  return <Profile person={ada} />;
}
```

## Put things inside a component

Whatever you write between the opening and closing tags arrives as a special prop called `children`:

```jsx run
function Box({ title, children }) {
  return (
    <section style={{ border: "1px solid #ccc", borderRadius: 10, padding: 14, marginBottom: 10 }}>
      <h3 style={{ margin: 0 }}>{title}</h3>
      {children}
    </section>
  );
}

function App() {
  return (
    <>
      <Box title="News"><p>Term starts on Monday.</p></Box>
      <Box title="Links"><ul><li>Timetable</li><li>Fees</li></ul></Box>
    </>
  );
}
```

`Box` does not need to know what is inside it. That makes it useful everywhere.

## Pass a function

Props can be functions. This is how a child tells its parent that something happened:

```jsx run
function BuyButton({ item, onBuy }) {
  return <button onClick={() => onBuy(item)}>Buy {item}</button>;
}

function App() {
  return <BuyButton item="Pen pack" onBuy={(name) => console.log("Sold:", name)} />;
}
```

Press **Try it yourself** and click the button. The message appears under the result.

**Remember:** Data goes **down** through props, and messages come **up** through functions. A component must never change its own props.

## Practice

Make a `Student` component with `name`, `course` and `score` props. Show three students.
