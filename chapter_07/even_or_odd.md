# even_or_odd.py

## Section 1: English explanation

### Code

```python
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")
```

### Explanation

This program demonstrates the **modulo operator (`%`)** — the standard way in Python to check divisibility.

- **Line 1:** `input(...)` reads what the user types as a string.
- **Line 2:** `int(number)` converts that string to an integer so we can do math on it.
- **Line 4:** `number % 2` computes the **remainder** when `number` is divided by `2`.
  - If `number` is **even**, the remainder is `0` → condition is `True` → "is even" branch runs.
  - If `number` is **odd**, the remainder is `1` → condition is `False` → "is odd" branch runs.

Quick reference: `a % b` means "the leftover after dividing `a` by `b`."

| Expression | Result |
|---|---|
| `10 % 2` | `0` |
| `7 % 2` | `1` |
| `15 % 5` | `0` |
| `15 % 4` | `3` |

The "is even?" check `n % 2 == 0` is one of the most common idioms in any programming language.

Example session:

```
Enter a number, and I'll tell you if it's even or odd: 42

The number 42 is even.
```

### Methods / Concepts used

- **`%`** modulo (remainder) operator.
- **`input()`** + **`int()`** for numeric input.
- **`if`/`else`** with arithmetic comparison.

---

## Раздел 2: Русский перевод

### Код

```python
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")
```

### Объяснение

Эта программа демонстрирует **оператор остатка от деления (`%`)** — стандартный способ в Python проверять делимость.

- **Строка 1:** `input(...)` читает то, что вводит пользователь, как строку.
- **Строка 2:** `int(number)` преобразует строку в целое, чтобы можно было вычислять.
- **Строка 4:** `number % 2` вычисляет **остаток** от деления `number` на `2`.
  - Если число **чётное**, остаток `0` → условие `True` → выполняется ветка «is even».
  - Если число **нечётное**, остаток `1` → условие `False` → выполняется ветка «is odd».

Краткая справка: `a % b` означает «остаток после деления `a` на `b`».

| Выражение | Результат |
|---|---|
| `10 % 2` | `0` |
| `7 % 2` | `1` |
| `15 % 5` | `0` |
| `15 % 4` | `3` |

Проверка чётности `n % 2 == 0` — одна из самых распространённых идиом в любом языке программирования.

Пример сессии:

```
Enter a number, and I'll tell you if it's even or odd: 42

The number 42 is even.
```

### Использованные методы / концепции

- **`%`** — оператор остатка от деления.
- **`input()`** + **`int()`** для числового ввода.
- **`if`/`else`** с арифметическим сравнением.
