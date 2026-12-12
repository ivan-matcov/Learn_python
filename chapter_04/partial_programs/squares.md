# squares.py (partial_programs)

## Section 1: English explanation

### Code

```python
squares = [value**2 for value in range(1, 11)]
print(squares)
```

### Explanation

This is a step in the book's `squares` series, showing the same code as the chapter's main `squares.py`. It demonstrates a **list comprehension**.

- `range(1, 11)` produces 1 through 10.
- `value**2` squares each value (`**` is the exponent operator).
- `[value**2 for value in range(1, 11)]` builds a list by applying the squaring expression to every value in the range.

It's equivalent to writing a `for` loop with `.append()`, but more compact.

Output:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Methods / Concepts used

- **List comprehension**.
- **`range()`** and **`**`** (exponent).

---

## Раздел 2: Русский перевод

### Код

```python
squares = [value**2 for value in range(1, 11)]
print(squares)
```

### Объяснение

Это шаг книжной серии `squares`, идентичный основному `squares.py` главы. Демонстрирует **списочное включение**.

- `range(1, 11)` выдаёт числа от 1 до 10.
- `value**2` возводит каждое значение в квадрат (`**` — оператор возведения в степень).
- `[value**2 for value in range(1, 11)]` строит список, применяя выражение возведения в квадрат к каждому значению из диапазона.

Эквивалентно циклу `for` с `.append()`, но более компактно.

Вывод:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

### Использованные методы / концепции

- **Списочное включение**.
- **`range()`** и **`**`** (возведение в степень).
