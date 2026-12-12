# first_numbers_2_list_of_numbers.py

## Section 1: English explanation

### Code

```python
numbers = list(range(1, 6))
print(numbers)
```

### Explanation

Final step of the book's `first_numbers` series. It converts a `range` into a real list.

- `range(1, 6)` is a lazy sequence producing 1, 2, 3, 4, 5 (the upper bound 6 is excluded).
- `list(...)` consumes the range and returns the actual list `[1, 2, 3, 4, 5]`.
- `print(numbers)` displays it.

Use a list when you need to store, slice, or modify the numbers; otherwise iterate over the range directly.

Output:

```
[1, 2, 3, 4, 5]
```

### Methods / Concepts used

- **`range(start, stop)`**.
- **`list()`** constructor.

---

## Раздел 2: Русский перевод

### Код

```python
numbers = list(range(1, 6))
print(numbers)
```

### Объяснение

Финальный шаг книжной серии `first_numbers`. Преобразует `range` в полноценный список.

- `range(1, 6)` — ленивая последовательность, выдающая 1, 2, 3, 4, 5 (верхняя граница 6 не включается).
- `list(...)` «потребляет» диапазон и возвращает реальный список `[1, 2, 3, 4, 5]`.
- `print(numbers)` его выводит.

Используйте список, если нужно хранить, делать срезы или изменять числа; иначе просто перебирайте диапазон напрямую.

Вывод:

```
[1, 2, 3, 4, 5]
```

### Использованные методы / концепции

- **`range(начало, конец)`**.
- Конструктор **`list()`**.
