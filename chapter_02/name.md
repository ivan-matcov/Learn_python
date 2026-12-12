# name.py

## Section 1: English explanation

### Code

```python
name = "ada lovelace"
print(name.title())
```

### Explanation

This program introduces **string methods** — built-in functions that strings know how to perform on themselves.

- **Line 1:** Stores the lowercase string `"ada lovelace"` in the variable `name`.
- **Line 2:** Calls the **`.title()`** method on `name`. `.title()` returns a new string in which the first letter of each word is capitalized: `"Ada Lovelace"`. That returned string is then passed straight to `print()`.

Important detail: `.title()` does **not** modify `name` itself — strings in Python are **immutable** (they cannot be changed in place). The method returns a new string.

Output:

```
Ada Lovelace
```

### Methods / Concepts used

- **`.title()`** — string method that returns a copy with the first letter of each word capitalized.
- **Method-call syntax** — `variable.method()`.
- **Immutability of strings**.

---

## Раздел 2: Русский перевод

### Код

```python
name = "ada lovelace"
print(name.title())
```

### Объяснение

Эта программа знакомит с **методами строк** — встроенными функциями, которые строки умеют выполнять над собой.

- **Строка 1:** Сохраняет строку `"ada lovelace"` (в нижнем регистре) в переменную `name`.
- **Строка 2:** Вызывает метод **`.title()`** у `name`. `.title()` возвращает новую строку, в которой первая буква каждого слова сделана заглавной: `"Ada Lovelace"`. Эта возвращённая строка сразу передаётся в `print()`.

Важная деталь: `.title()` **не** изменяет саму переменную `name` — строки в Python **неизменяемы** (immutable), их нельзя изменить «на месте». Метод возвращает новую строку.

Вывод:

```
Ada Lovelace
```

### Использованные методы / концепции

- **`.title()`** — метод строки, возвращающий копию, в которой первая буква каждого слова заглавная.
- **Синтаксис вызова метода** — `переменная.метод()`.
- **Неизменяемость строк**.
