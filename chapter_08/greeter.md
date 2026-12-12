# greeter.py

## Section 1: English explanation

### Code

```python
def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

# This is an infinite loop!
while True:
    print("\nPlease tell me your name:")
    print("(enter 'q' at any time to quit)")

    f_name = input("First name: ")
    if f_name == 'q':
        break

    l_name = input("Last name: ")
    if l_name == 'q':
        break

    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")
```

### Explanation

This program ties together **functions**, **`while True` loops**, **`input()`**, and **multiple exit points** with `break`.

- **Lines 1–4:** The function `get_formatted_name` takes two strings, joins them with a space, and returns the title-cased result.
- **Lines 7–21:** A `while True:` loop that runs until the user types `'q'`.
  - On each iteration, prompt for first name. If it's `'q'`, `break` out.
  - Prompt for last name. If it's `'q'`, `break` out.
  - Otherwise, call the function and greet the user.

The two `if ... == 'q': break` checks let the user quit at any prompt, not just one specific moment. This is a common, very forgiving UX pattern.

Example session:

```

Please tell me your name:
(enter 'q' at any time to quit)
First name: jimi
Last name: hendrix

Hello, Jimi Hendrix!

Please tell me your name:
(enter 'q' at any time to quit)
First name: q
```

### Methods / Concepts used

- **Function definition** (`def`) returning a value.
- **`while True:` + `break`** loop.
- **`input()`** with multiple checks.
- **f-strings** + **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

# This is an infinite loop!
while True:
    print("\nPlease tell me your name:")
    print("(enter 'q' at any time to quit)")

    f_name = input("First name: ")
    if f_name == 'q':
        break

    l_name = input("Last name: ")
    if l_name == 'q':
        break

    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")
```

### Объяснение

Эта программа объединяет **функции**, **цикл `while True`**, **`input()`** и **несколько точек выхода** через `break`.

- **Строки 1–4:** Функция `get_formatted_name` принимает две строки, объединяет их через пробел и возвращает результат в title-case.
- **Строки 7–21:** Цикл `while True:`, выполняющийся, пока пользователь не введёт `'q'`.
  - На каждой итерации запрашиваем имя. Если введено `'q'` — `break`.
  - Запрашиваем фамилию. Если `'q'` — `break`.
  - Иначе вызываем функцию и приветствуем пользователя.

Две проверки `if ... == 'q': break` позволяют выйти на любом запросе, а не только в одном конкретном месте. Это распространённый, удобный шаблон.

Пример сессии:

```

Please tell me your name:
(enter 'q' at any time to quit)
First name: jimi
Last name: hendrix

Hello, Jimi Hendrix!

Please tell me your name:
(enter 'q' at any time to quit)
First name: q
```

### Использованные методы / концепции

- **Определение функции** (`def`), возвращающей значение.
- Цикл **`while True:` + `break`**.
- **`input()`** с несколькими проверками.
- **f-строки** + **`.title()`**.
