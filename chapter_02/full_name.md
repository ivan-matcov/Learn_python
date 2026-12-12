# full_name.py

## Section 1: English explanation

### Code

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)
```

### Explanation

This program introduces **f-strings (formatted string literals)** — a clean way to insert variable values directly into a string.

- **Lines 1–2:** Create two string variables, `first_name` and `last_name`.
- **Line 3:** `f"{first_name} {last_name}"` is an **f-string**. The `f` prefix tells Python: "evaluate any `{expression}` inside this string and replace it with the value." Here the expressions are just variable names. The result is the string `"ada lovelace"`, which is stored in `full_name`.
- **Line 4:** Prints `full_name`.

F-strings were introduced in **Python 3.6** and are the modern, preferred way to combine strings with variables. They replace older techniques like concatenation (`first_name + " " + last_name`) and `.format()`.

Output:

```
ada lovelace
```

### Methods / Concepts used

- **f-string** (`f"..."`) — embeds expressions inside `{ }` directly into a string.
- **Variable assignment**.
- **`print()`**.

---

## Раздел 2: Русский перевод

### Код

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)
```

### Объяснение

Эта программа знакомит с **f-строками (форматированными строковыми литералами)** — удобным способом подставлять значения переменных прямо внутрь строки.

- **Строки 1–2:** Создают две строковые переменные, `first_name` и `last_name`.
- **Строка 3:** `f"{first_name} {last_name}"` — это **f-строка**. Префикс `f` говорит Python: «вычисли каждое `{выражение}` внутри строки и подставь его значение». Здесь выражения — это просто имена переменных. Результат — строка `"ada lovelace"`, которая сохраняется в `full_name`.
- **Строка 4:** Выводит `full_name`.

F-строки появились в **Python 3.6** и являются современным, рекомендуемым способом объединения строк с переменными. Они заменяют более старые приёмы — конкатенацию (`first_name + " " + last_name`) и метод `.format()`.

Вывод:

```
ada lovelace
```

### Использованные методы / концепции

- **f-строка** (`f"..."`) — подставляет выражения внутри `{ }` прямо в строку.
- **Присваивание переменных**.
- **`print()`**.
