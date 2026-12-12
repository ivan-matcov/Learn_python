# rollercoaster.py

## Section 1: English explanation

### Code

```python
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")
```

### Explanation

This program introduces two new tools: the **`input()`** function and the **`int()`** type conversion.

- **Line 1:** `input("How tall are you, in inches? ")` displays the prompt in the terminal and **pauses** the program until the user types something and presses Enter. Whatever they type is returned **as a string**, even if it looks like a number. The result is stored in `height`.
- **Line 2:** `height = int(height)` converts the string to an integer. This is mandatory before doing any arithmetic or numeric comparison — `"48" >= 48` would raise a `TypeError`. If the user types something that isn't a valid integer (e.g., `"hello"` or `"5.5"`), `int()` raises `ValueError`.
- **Lines 4–7:** A standard `if`/`else` based on a height threshold of 48 inches.

Output (example with `height = 50`):

```
How tall are you, in inches? 50

You're tall enough to ride!
```

Quick reference for related conversions:

| Function | Use |
|---|---|
| `int("42")` | string → integer |
| `float("3.14")` | string → floating-point number |
| `str(42)` | number → string |

### Methods / Concepts used

- **`input(prompt)`** — read a string from the user.
- **`int(s)`** — convert string to integer.
- **`if`/`else`** with comparison.

---

## Раздел 2: Русский перевод

### Код

```python
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")
```

### Объяснение

Эта программа знакомит с двумя новыми инструментами: функцией **`input()`** и преобразованием типа **`int()`**.

- **Строка 1:** `input("How tall are you, in inches? ")` показывает приглашение в терминале и **приостанавливает** программу, пока пользователь не введёт что-нибудь и не нажмёт Enter. То, что он введёт, возвращается **в виде строки**, даже если выглядит как число. Результат сохраняется в `height`.
- **Строка 2:** `height = int(height)` преобразует строку в целое число. Это обязательно перед арифметикой или числовым сравнением — `"48" >= 48` вызовет `TypeError`. Если пользователь введёт что-то, что не является целым числом (например, `"hello"` или `"5.5"`), `int()` вызовет `ValueError`.
- **Строки 4–7:** Обычная конструкция `if`/`else` с порогом в 48 дюймов.

Вывод (пример при `height = 50`):

```
How tall are you, in inches? 50

You're tall enough to ride!
```

Краткая справка по преобразованиям:

| Функция | Назначение |
|---|---|
| `int("42")` | строка → целое |
| `float("3.14")` | строка → число с плавающей точкой |
| `str(42)` | число → строка |

### Использованные методы / концепции

- **`input(приглашение)`** — прочитать строку от пользователя.
- **`int(s)`** — преобразовать строку в целое число.
- **`if`/`else`** со сравнением.
