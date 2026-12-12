# pizza.py (importing_0_entire_module)

## Section 1: English explanation

### Code

```python
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")
```

### Explanation

This file is the **module** — a Python file that defines `make_pizza` and is meant to be **imported** by another file in the same folder.

- This module has no top-level code that runs on its own (no `make_pizza(...)` calls outside the function). It just *defines* the function.
- The companion file `making_pizzas.py` imports this module to use the function.

The same `pizza.py` is used identically across all five `importing_*` sub-folders — what differs is **how `making_pizzas.py` imports it**.

### Methods / Concepts used

- **Module** — a `.py` file that defines functions/classes for other files to use.
- **`*args`** in `make_pizza`.

---

## Раздел 2: Русский перевод

### Код

```python
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")
```

### Объяснение

Это **модуль** — файл Python, определяющий `make_pizza` и предназначенный для **импорта** другим файлом в той же папке.

- На верхнем уровне модуля никакого кода нет (нет вызовов `make_pizza(...)` вне функции). Он просто *определяет* функцию.
- Файл-спутник `making_pizzas.py` импортирует этот модуль для использования функции.

Один и тот же `pizza.py` используется одинаково во всех пяти папках `importing_*` — отличается только то, **как `making_pizzas.py` импортирует его**.

### Использованные методы / концепции

- **Модуль** — файл `.py`, определяющий функции/классы для использования другими файлами.
- **`*args`** в `make_pizza`.
