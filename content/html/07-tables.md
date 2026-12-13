---
title: Tables
summary: Show rows and columns of information, such as a timetable or exam results.
quiz:
  - q: What does `<tr>` make?
    options: ["A column", "A row", "A heading"]
    answer: 1
    why: tr means table row. The cells go inside it.
  - q: What is the difference between `<th>` and `<td>`?
    options: ["`<th>` is a heading cell and `<td>` is a normal cell", "`<th>` is wider", "There is no difference"]
    answer: 0
    why: th tells the browser the cell is a heading for its row or column.
  - q: When should you use a table?
    options: ["To place a menu beside the text", "To add space around a picture", "To show information that belongs in rows and columns"]
    answer: 2
    why: Tables are for data. Use CSS for layout.
---

## A simple table

```html run
<table>
  <tr>
    <th>Student</th>
    <th>Score</th>
  </tr>
  <tr>
    <td>Ada</td>
    <td>82</td>
  </tr>
  <tr>
    <td>Bayo</td>
    <td>47</td>
  </tr>
</table>
```

- `<tr>` is a table **row**
- `<th>` is a **heading** cell
- `<td>` is a **data** cell

## Add lines with a little CSS

Tables have no lines until you ask for them. You will learn CSS in the next course, but here is a taste:

```html run
<style>
  table { border-collapse: collapse; font-family: sans-serif; }
  th, td { border: 1px solid #999; padding: 8px 12px; text-align: left; }
  th { background: #f2f4f8; }
</style>
<table>
  <caption>Test results, January 2026</caption>
  <thead>
    <tr><th scope="col">Student</th><th scope="col">Maths</th><th scope="col">English</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Ada</th><td>82</td><td>75</td></tr>
    <tr><th scope="row">Bayo</th><td>47</td><td>68</td></tr>
  </tbody>
</table>
```

This one is more complete:

- `<caption>` gives the table a title
- `<thead>` and `<tbody>` separate the headings from the data
- `scope` says whether a heading belongs to a column (`col`) or a row (`row`), which helps screen readers

## Cells that stretch

```html run
<style>
  table { border-collapse: collapse; font-family: sans-serif; }
  th, td { border: 1px solid #999; padding: 8px 12px; text-align: center; }
</style>
<table>
  <tr><th>Day</th><th>Morning</th><th>Afternoon</th></tr>
  <tr><th>Monday</th><td>Maths</td><td>English</td></tr>
  <tr><th>Tuesday</th><td colspan="2">School trip</td></tr>
</table>
```

`colspan="2"` makes a cell as wide as two columns. `rowspan` does the same downwards.

**Watch out:** Do not use tables to arrange a whole page. People did that in the 1990s. It is hard to read on phones and confusing for screen readers. CSS does it better.

## Practice

Build your class timetable for two days, with at least one cell that stretches over two columns.
