# even_numbers.py

## Section 1: English explanation

### Code

```python
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

### Explanation

This program builds a list of **even numbers from 2 to 10** using `range()` with a **step**.

- **`range(start, stop, step)`** has three arguments:
  - `start = 2` — begin at 2.
  - `stop = 11` — go up to but **not including** 11.
  - `step = 2` — increment by 2 each time.
- The range therefore produces: 2, 4, 6, 8, 10.
- **`list(...)`** turns the range into the actual list `[2, 4, 6, 8, 10]`.
- **`print()`** displays it.

Other useful step examples:
- `range(0, 11, 5)` → 0, 5, 10
- `range(10, 0, -1)` → 10, 9, 8, …, 1 (a *negative* step counts down)

Output:

```
[2, 4, 6, 8, 10]
```

### Methods / Concepts used

- **`range(start, stop, step)`** with a step value.
- **`list()`** to materialize a range.

---

## Раздел 2: Русский перевод

### Код

```python
even_numbers = list(range(2, 11, 2))
print(even_numbers)
```

### Объяснение

Эта программа строит список **чётных чисел от 2 до 10** с помощью `range()` с **шагом**.

- **`range(начало, конец, шаг)`** принимает три аргумента:
  - `начало = 2` — начинать с 2.
  - `конец = 11` — идти до, но **не включая** 11.
  - `шаг = 2` — прибавлять 2 на каждой итерации.
- Диапазон выдаёт: 2, 4, 6, 8, 10.
- **`list(...)`** превращает диапазон в реальный список `[2, 4, 6, 8, 10]`.
- **`print()`** выводит его.

Другие полезные примеры с шагом:
- `range(0, 11, 5)` → 0, 5, 10
- `range(10, 0, -1)` → 10, 9, 8, …, 1 (*отрицательный* шаг ведёт обратный счёт)

Вывод:

```
[2, 4, 6, 8, 10]
```

### Использованные методы / концепции

- **`range(начало, конец, шаг)`** со значением шага.
- **`list()`** для материализации диапазона.
