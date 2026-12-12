# square_numbers_1_shorter_loop.py

## Section 1: English explanation

### Code

```python
squares = []
for value in range(1, 11):
    squares.append(value**2)

print(squares)
```

### Explanation

This is the **final, "shorter loop"** version of the `square_numbers` series in the book. It uses a `for` loop with `.append()` to compute the first ten squares.

- **Line 1:** `squares = []` — start with an empty list.
- **Lines 2–3:** Loop over `range(1, 11)` (numbers 1 through 10) and append each `value**2` to `squares`.
- **Line 5:** Print the completed list.

Compare to `squares.py`, which does the same thing using a list comprehension on a single line.

Output:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Methods / Concepts used

- **`for` loop** + **`.append()`**.
- **`range(1, 11)`** and **`**`**.

---

## Раздел 2: Русский перевод

### Код

```python
squares = []
for value in range(1, 11):
    squares.append(value**2)

print(squares)
```

### Объяснение

Это **финальная, «короткий цикл»** версия серии `square_numbers` в книге. Использует цикл `for` с `.append()` для вычисления первых десяти квадратов.

- **Строка 1:** `squares = []` — начинаем с пустого списка.
- **Строки 2–3:** Перебирают `range(1, 11)` (числа от 1 до 10) и добавляют каждое `value**2` в `squares`.
- **Строка 5:** Выводит готовый список.

Сравните с `squares.py`, который делает то же самое в одну строку через списочное включение.

Вывод:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Использованные методы / концепции

- **Цикл `for`** + **`.append()`**.
- **`range(1, 11)`** и **`**`**.
