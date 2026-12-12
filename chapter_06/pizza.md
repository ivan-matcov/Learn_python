# pizza.py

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

This program shows that **a dictionary value can be a list** — letting you store a structured order in a single object.

- **Lines 2–5:** A dictionary `pizza` with two keys:
  - `'crust'` → a string (`'thick'`).
  - `'toppings'` → a **list** of two strings.
- **Lines 8–9:** Print a header. Two notable things:
  - `pizza['crust']` accesses the value at key `'crust'` — the syntax `dict[key]` is the standard way to look up a value.
  - The two adjacent string literals `f"... pizza " "with..."` are joined by Python's **implicit string concatenation**: when two string literals sit next to each other (with whitespace in between), Python concatenates them at compile time. This is convenient for splitting long strings across lines.
- **Lines 11–12:** A `for` loop over `pizza['toppings']`. Inside the loop, `\t` is a **tab character**, which indents the output for readability.

Output:

```
You ordered a thick-crust pizza with the following toppings:
	mushrooms
	extra cheese
```

### Methods / Concepts used

- **Dictionary** with mixed value types (string, list).
- **Subscript access** `dict[key]`.
- **Implicit string concatenation** of adjacent literals.
- **`\t`** (tab) and **`\n`** (newline) escape sequences.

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

Эта программа показывает, что **значением словаря может быть список** — это позволяет хранить структурированный заказ в одном объекте.

- **Строки 2–5:** Словарь `pizza` с двумя ключами:
  - `'crust'` → строка (`'thick'`).
  - `'toppings'` → **список** из двух строк.
- **Строки 8–9:** Выводят заголовок. Два важных момента:
  - `pizza['crust']` обращается к значению по ключу `'crust'` — синтаксис `dict[key]` — стандартный способ получить значение.
  - Два соседних строковых литерала `f"... pizza " "with..."` объединяются через **неявную конкатенацию строк** в Python: когда два строковых литерала стоят рядом (с пробелами между ними), Python объединяет их во время компиляции. Это удобно для разбиения длинных строк на несколько строк кода.
- **Строки 11–12:** Цикл `for` по `pizza['toppings']`. Внутри цикла `\t` — символ **табуляции**, добавляющий отступ для читаемости.

Вывод:

```
You ordered a thick-crust pizza with the following toppings:
	mushrooms
	extra cheese
```

### Использованные методы / концепции

- **Словарь** со значениями разных типов (строка, список).
- **Доступ по индексу** `dict[key]`.
- **Неявная конкатенация** соседних строковых литералов.
- Экранированные символы **`\t`** (табуляция) и **`\n`** (перевод строки).
