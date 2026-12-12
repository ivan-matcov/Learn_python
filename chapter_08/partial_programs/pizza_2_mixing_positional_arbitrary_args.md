# pizza_2_mixing_positional_arbitrary_args.py

## Section 1: English explanation

### Code

```python
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

Final step of the book's `pizza` series — identical to the chapter's main `pizza.py`. Demonstrates **mixing a regular positional parameter (`size`) with `*args` (`*toppings`)**.

- The first argument always becomes `size`.
- Everything after gets bundled into the `toppings` tuple.
- The function loops over `toppings` so it works for one topping or many.

### Methods / Concepts used

- **`*args`** combined with regular positional parameters.

---

## Раздел 2: Русский перевод

### Код

```python
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Финальный шаг книжной серии `pizza` — идентичен основному `pizza.py` главы. Демонстрирует **смешивание обычного позиционного параметра (`size`) с `*args` (`*toppings`)**.

- Первый аргумент всегда становится `size`.
- Всё, что идёт после, упаковывается в кортеж `toppings`.
- Функция перебирает `toppings`, так что работает и с одной начинкой, и со многими.

### Использованные методы / концепции

- **`*args`** в сочетании с обычными позиционными параметрами.
