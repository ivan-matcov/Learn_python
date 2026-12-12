# squares.py

## Section 1: English explanation

### Code

```python
squares = [value**2 for value in range(1, 11)]
print(squares)
```

### Explanation

This program builds a list of the first ten squares using a **list comprehension** — a compact, one-line way to create a list.

- **`range(1, 11)`** generates the integers 1, 2, 3, …, 10 (the upper bound `11` is exclusive).
- **`value**2`** squares each `value`. The `**` operator is exponentiation — `value**2` means `value` to the power of 2.
- **`[value**2 for value in range(1, 11)]`** is a list comprehension. It can be read as: "for each `value` in the range, take `value**2` and put it into a new list." The result is `[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]`.
- **`print(squares)`** displays the list.

A list comprehension is equivalent to writing a `for` loop with `.append()` (see `square_numbers.py`), but it's shorter and often more readable for simple transformations.

Output:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Methods / Concepts used

- **List comprehension** `[expr for var in iterable]`.
- **`range(start, stop)`** — sequence of integers from `start` up to (but not including) `stop`.
- **`**`** — exponentiation operator.

---

## Раздел 2: Русский перевод

### Код

```python
squares = [value**2 for value in range(1, 11)]
print(squares)
```

### Объяснение

Эта программа строит список первых десяти квадратов с помощью **списочного включения (list comprehension)** — компактного однострочного способа создать список.

- **`range(1, 11)`** генерирует целые числа 1, 2, 3, …, 10 (верхняя граница `11` не включается).
- **`value**2`** возводит каждое `value` в квадрат. Оператор `**` — возведение в степень.
- **`[value**2 for value in range(1, 11)]`** — это списочное включение. Читается так: «для каждого `value` из диапазона возьми `value**2` и помести в новый список». Результат — `[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]`.
- **`print(squares)`** выводит список.

Списочное включение эквивалентно циклу `for` с `.append()` (см. `square_numbers.py`), но короче и часто читается лучше для простых преобразований.

Вывод:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Использованные методы / концепции

- **Списочное включение** `[выражение for переменная in последовательность]`.
- **`range(начало, конец)`** — последовательность целых чисел от `начало` до (не включая) `конец`.
- **`**`** — оператор возведения в степень.
