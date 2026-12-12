# full_name_2.py

## Section 1: English explanation

### Code

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")
```

### Explanation

This program builds on `full_name.py` by combining f-strings with a string method call.

- **Lines 1–2:** Two lowercase strings are stored in `first_name` and `last_name`. They're stored in lowercase intentionally so the `.title()` method can demonstrate its effect later.
- **Line 3:** An f-string concatenates the two names with a space between them, producing `"ada lovelace"`, which is stored in `full_name`.
- **Line 4:** Two things happen here:
  1. `full_name.title()` returns a new string `"Ada Lovelace"` — the original `full_name` is **not** changed because strings are immutable.
  2. That returned string is embedded inside another f-string: `f"Hello, {full_name.title()}!"`, which evaluates to `"Hello, Ada Lovelace!"` and is sent to `print()`.

You can place **any expression** inside the `{ }` of an f-string — variable names, arithmetic, function calls, method calls, etc. Python evaluates the expression first, then inserts the result.

Output:

```
Hello, Ada Lovelace!
```

### Methods / Concepts used

- **f-string** with embedded method call.
- **`.title()`** — first-letter-of-each-word capitalization.
- **`print()`**.

---

## Раздел 2: Русский перевод

### Код

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")
```

### Объяснение

Эта программа развивает `full_name.py`, объединяя f-строки с вызовом строкового метода.

- **Строки 1–2:** В `first_name` и `last_name` сохраняются две строки в нижнем регистре. Они намеренно записаны в нижнем регистре, чтобы потом можно было продемонстрировать действие метода `.title()`.
- **Строка 3:** F-строка соединяет два имени через пробел и получает `"ada lovelace"`, которое сохраняется в `full_name`.
- **Строка 4:** Здесь происходят две вещи:
  1. `full_name.title()` возвращает новую строку `"Ada Lovelace"` — исходная переменная `full_name` **не** изменяется, потому что строки неизменяемы.
  2. Эта возвращённая строка встраивается в другую f-строку: `f"Hello, {full_name.title()}!"`, которая превращается в `"Hello, Ada Lovelace!"` и передаётся в `print()`.

Внутри `{ }` f-строки можно ставить **любое выражение** — имена переменных, арифметику, вызовы функций, вызовы методов и т.д. Python сначала вычислит выражение, а затем подставит результат.

Вывод:

```
Hello, Ada Lovelace!
```

### Использованные методы / концепции

- **f-строка** со встроенным вызовом метода.
- **`.title()`** — заглавная первая буква каждого слова.
- **`print()`**.
