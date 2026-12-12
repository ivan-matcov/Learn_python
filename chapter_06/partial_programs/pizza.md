# pizza.py (partial_programs)

## Section 1: English explanation

### Code

```python
# Store information about a pizza being ordered.
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
    }

# Summarize the order.
print(f"You ordered a {pizza['crust']}-crust pizza "
    "with the following toppings:")

for topping in pizza['toppings']:
    print(f"\t{topping}")
```

### Explanation

Identical to the chapter's main `pizza.py`. Demonstrates **a dictionary value that is itself a list**.

- Subscript access (`pizza['crust']`, `pizza['toppings']`) reads dictionary entries.
- The two adjacent string literals on lines 8–9 are joined by **implicit string concatenation** at compile time.
- A `for` loop walks the list of toppings, printing each indented with `\t`.

Output:

```
You ordered a thick-crust pizza with the following toppings:
	mushrooms
	extra cheese
```

### Methods / Concepts used

- **Dictionary** with mixed value types.
- **Subscript access** `dict[key]`.
- **Implicit string concatenation**.
- Escape sequences **`\t`** and **`\n`**.

---

## Раздел 2: Русский перевод

### Код

```python
# Store information about a pizza being ordered.
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
    }

# Summarize the order.
print(f"You ordered a {pizza['crust']}-crust pizza "
    "with the following toppings:")

for topping in pizza['toppings']:
    print(f"\t{topping}")
```

### Объяснение

Идентичен основному `pizza.py` главы. Демонстрирует **значение словаря, которое само является списком**.

- Доступ по индексу (`pizza['crust']`, `pizza['toppings']`) читает записи словаря.
- Два соседних строковых литерала в строках 8–9 объединяются **неявной конкатенацией** во время компиляции.
- Цикл `for` проходит по списку начинок, выводя каждую с отступом `\t`.

Вывод:

```
You ordered a thick-crust pizza with the following toppings:
	mushrooms
	extra cheese
```

### Использованные методы / концепции

- **Словарь** со значениями разных типов.
- **Доступ по ключу** `dict[key]`.
- **Неявная конкатенация строк**.
- Экранированные **`\t`** и **`\n`**.
