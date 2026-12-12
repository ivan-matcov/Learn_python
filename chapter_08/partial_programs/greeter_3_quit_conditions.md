# greeter_3_quit_conditions.py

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

Final step of the book's `greeter` series — identical to the chapter's main `greeter.py`. Demonstrates a **`while True:` loop with multiple `break` exit points**, allowing the user to quit at any prompt.

### Methods / Concepts used

- **`while True:` + `break`**, **`input()`**, **`def`/`return`**.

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

Финальный шаг книжной серии `greeter` — идентичен основному `greeter.py` главы. Демонстрирует **цикл `while True:` с несколькими точками выхода через `break`**, позволяющий пользователю выйти на любом запросе.

### Использованные методы / концепции

- **`while True:` + `break`**, **`input()`**, **`def`/`return`**.
