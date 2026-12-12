# pizza.py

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

This program demonstrates **`*args`** — a function parameter that collects an arbitrary number of **positional** arguments into a tuple.

- **Line 1:** `def make_pizza(size, *toppings):`
  - `size` is a normal positional parameter (must be passed once).
  - `*toppings` (note the single `*`) collects **all remaining positional arguments** into a tuple named `toppings`.
- **Line 3:** Print the size.
- **Lines 4–5:** Loop over the tuple of toppings.
- **Lines 7–8:** Two function calls. The first passes one topping; the second passes three. The function handles both cases identically because `*toppings` always becomes a tuple.

Output:

```

Making a 16-inch pizza with the following toppings:
- pepperoni

Making a 12-inch pizza with the following toppings:
- mushrooms
- green peppers
- extra cheese
```

Notes on rules:
- A function can have at most one `*args`-style parameter, and it must come after all normal positional parameters.
- Inside the function, `toppings` is always a tuple — even if zero arguments were passed (it would be an empty tuple `()`).
- The asterisk is the magic — the name (`toppings`, `args`, `extras`, etc.) doesn't matter.

### Methods / Concepts used

- **`*args`** — collect arbitrary positional arguments into a tuple.
- **Function parameters** ordering rules.
- Looping over a tuple in a function body.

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

Эта программа демонстрирует **`*args`** — параметр функции, собирающий произвольное число **позиционных** аргументов в кортеж.

- **Строка 1:** `def make_pizza(size, *toppings):`
  - `size` — обычный позиционный параметр (должен быть передан один раз).
  - `*toppings` (одна звёздочка) собирает **все остальные позиционные аргументы** в кортеж с именем `toppings`.
- **Строка 3:** Выводит размер.
- **Строки 4–5:** Цикл по кортежу начинок.
- **Строки 7–8:** Два вызова функции. Первый передаёт одну начинку; второй — три. Функция обрабатывает оба случая одинаково, потому что `*toppings` всегда становится кортежем.

Вывод:

```

Making a 16-inch pizza with the following toppings:
- pepperoni

Making a 12-inch pizza with the following toppings:
- mushrooms
- green peppers
- extra cheese
```

Правила:
- В функции может быть не более одного параметра вида `*args`, и он должен идти после всех обычных позиционных.
- Внутри функции `toppings` всегда кортеж — даже если аргументов не было передано вовсе (тогда `()`).
- Магия в звёздочке — имя (`toppings`, `args`, `extras` и т.д.) роли не играет.

### Использованные методы / концепции

- **`*args`** — сбор произвольных позиционных аргументов в кортеж.
- Правила порядка **параметров функции**.
- Цикл по кортежу в теле функции.
