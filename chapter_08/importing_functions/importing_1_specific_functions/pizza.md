# pizza.py (importing_1_specific_functions)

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

This is the same module as in `importing_0_entire_module`. It defines `make_pizza` so the companion `making_pizzas.py` can import it.

The pizza.py file is identical across all five `importing_*` sub-folders. Only the corresponding `making_pizzas.py` changes — to demonstrate a different import style.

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

Тот же модуль, что и в `importing_0_entire_module`. Определяет `make_pizza`, чтобы файл-спутник `making_pizzas.py` мог его импортировать.

Файл pizza.py идентичен во всех пяти папках `importing_*`. Меняется только соответствующий `making_pizzas.py` — для демонстрации другого стиля импорта.

### Использованные методы / концепции

- Определение **модуля**.
- **`*args`** в `make_pizza`.
