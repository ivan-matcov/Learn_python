# even_numbers.py (partial_programs)

## Section 1: English explanation

### Code

```python
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

### Explanation

Identical to the chapter's main `even_numbers.py`. It builds a list of even numbers from 2 to 10 by giving `range()` a **step** argument.

- `range(2, 11, 2)` → start at 2, stop before 11, step by 2 → 2, 4, 6, 8, 10.
- `list(...)` materializes the range into a list.

Output:

```
[2, 4, 6, 8, 10]
```

### Methods / Concepts used

- **`range(start, stop, step)`**.
- **`list()`**.

---

## Раздел 2: Русский перевод

### Код

```python
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

### Объяснение

Идентичен основному `even_numbers.py` главы. Строит список чётных чисел от 2 до 10, используя третий аргумент `range()` — **шаг**.

- `range(2, 11, 2)` → начать с 2, остановиться перед 11, шаг 2 → 2, 4, 6, 8, 10.
- `list(...)` материализует диапазон в список.

Вывод:

```
[2, 4, 6, 8, 10]
```

### Использованные методы / концепции

- **`range(начало, конец, шаг)`**.
- **`list()`**.
