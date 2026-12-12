# full_name_3.py

## Section 1: English explanation

### Code

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
message = f"Hello, {full_name.title()}!"
print(message)
```

### Explanation

This program is a refactor of `full_name_2.py`. The behavior is identical, but the greeting is built up step by step into a separate variable.

- **Lines 1–2:** Two lowercase variables: `first_name` and `last_name`.
- **Line 3:** Combine them with an f-string into `full_name` → `"ada lovelace"`.
- **Line 4:** Build the greeting in a new variable named `message`. `full_name.title()` becomes `"Ada Lovelace"`, and the surrounding f-string produces `"Hello, Ada Lovelace!"`.
- **Line 5:** Print `message`.

Why split it up like this? Two reasons:
1. **Readability** — each line has a single, clear purpose.
2. **Reusability** — once `message` is built, it can be used multiple times (e.g., printed, written to a file, returned from a function) without rebuilding the f-string each time.

Output:

```
Hello, Ada Lovelace!
```

### Methods / Concepts used

- **f-string**, **`.title()`**, **`print()`** (same as `full_name_2.py`).
- **Refactoring** for readability — storing intermediate results in named variables.

---

## Раздел 2: Русский перевод

### Код

```python
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
message = f"Hello, {full_name.title()}!"
print(message)
```

### Объяснение

Эта программа — рефакторинг `full_name_2.py`. Поведение точно такое же, но приветствие собирается пошагово в отдельную переменную.

- **Строки 1–2:** Две переменные в нижнем регистре: `first_name` и `last_name`.
- **Строка 3:** Объединяет их с помощью f-строки в `full_name` → `"ada lovelace"`.
- **Строка 4:** Строит приветствие в новой переменной `message`. `full_name.title()` превращается в `"Ada Lovelace"`, а окружающая f-строка даёт `"Hello, Ada Lovelace!"`.
- **Строка 5:** Выводит `message`.

Зачем такое разделение? Две причины:
1. **Читаемость** — каждая строка имеет одну ясную цель.
2. **Повторное использование** — после того как `message` создано, его можно использовать многократно (вывести, записать в файл, вернуть из функции), не пересобирая f-строку каждый раз.

Вывод:

```
Hello, Ada Lovelace!
```

### Использованные методы / концепции

- **f-строка**, **`.title()`**, **`print()`** (как в `full_name_2.py`).
- **Рефакторинг** для читаемости — сохранение промежуточных результатов в именованных переменных.
