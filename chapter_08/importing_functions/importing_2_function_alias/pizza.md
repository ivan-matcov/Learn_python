# pizza.py (importing_2_function_alias)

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

Same `pizza.py` module as in the other `importing_*` folders. Only the corresponding `making_pizzas.py` changes its import style.

### Methods / Concepts used

- **Module** definition.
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

Тот же модуль `pizza.py`, что и в других папках `importing_*`. Меняется только стиль импорта в соответствующем `making_pizzas.py`.

### Использованные методы / концепции

- Определение **модуля**.
- **`*args`** в `make_pizza`.
