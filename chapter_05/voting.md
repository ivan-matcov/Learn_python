# voting.py

## Section 1: English explanation

### Code

```python
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
```

### Explanation

This program introduces the **`if`/`else`** construct — the simplest form of decision-making in Python.

- **Line 1:** Stores the integer `17` in `age`.
- **Line 2:** `if age >= 18:` — a **conditional test**. The expression `age >= 18` evaluates to either `True` or `False` (a **boolean**). If `True`, Python runs the indented block beneath the `if`. The colon `:` is mandatory.
- **Lines 3–4:** Two indented `print()` calls — the body of the `if`. They run only when the test is `True`.
- **Line 5:** `else:` — runs when the `if` test is `False`. It does not take a condition; it's the catch-all for "everything else."
- **Lines 6–7:** The body of the `else`. They run only when the test is `False`.

Because `age = 17` is less than 18, the `if` test is `False`, so Python skips the `if` body and executes the `else` body.

Output:

```
Sorry, you are too young to vote.
Please register to vote as soon as you turn 18!
```

Common comparison operators you'll see in conditional tests:

| Operator | Meaning |
|---|---|
| `==` | equal to |
| `!=` | not equal to |
| `<`, `<=` | less than, less than or equal |
| `>`, `>=` | greater than, greater than or equal |

### Methods / Concepts used

- **`if`/`else`** statement.
- **Comparison operators** (`>=`).
- **Indentation** to define which lines belong to each branch.

---

## Раздел 2: Русский перевод

### Код

```python
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
```

### Объяснение

Эта программа знакомит с конструкцией **`if`/`else`** — простейшей формой принятия решений в Python.

- **Строка 1:** Сохраняет целое число `17` в `age`.
- **Строка 2:** `if age >= 18:` — **условная проверка**. Выражение `age >= 18` вычисляется в `True` или `False` (**булево** значение). Если `True`, Python выполняет блок с отступом под `if`. Двоеточие `:` обязательно.
- **Строки 3–4:** Два вызова `print()` с отступом — тело `if`. Выполняются, только если проверка `True`.
- **Строка 5:** `else:` — выполняется, когда проверка `if` — `False`. Условия не принимает; это вариант «во всех остальных случаях».
- **Строки 6–7:** Тело `else`. Выполняются, только если проверка `False`.

Поскольку `age = 17` меньше 18, проверка `if` — `False`, поэтому Python пропускает тело `if` и выполняет тело `else`.

Вывод:

```
Sorry, you are too young to vote.
Please register to vote as soon as you turn 18!
```

Распространённые операторы сравнения, которые встречаются в условиях:

| Оператор | Значение |
|---|---|
| `==` | равно |
| `!=` | не равно |
| `<`, `<=` | меньше, меньше или равно |
| `>`, `>=` | больше, больше или равно |

### Использованные методы / концепции

- Оператор **`if`/`else`**.
- **Операторы сравнения** (`>=`).
- **Отступы** для определения, какие строки относятся к каждой ветке.
