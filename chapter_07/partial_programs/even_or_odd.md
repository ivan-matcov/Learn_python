# even_or_odd.py (partial_programs)

## Section 1: English explanation

### Code

```python
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")
```

### Explanation

Identical to the chapter's main `even_or_odd.py`. Demonstrates the **modulo operator (`%`)** to test divisibility.

- `number % 2 == 0` is the standard "is this even?" check.
- For odd numbers, `number % 2` is `1`, so the test is `False` and the `else` branch runs.

### Methods / Concepts used

- **`%`** modulo operator.
- **`input()`** + **`int()`**.
- **`if`/`else`**.

---

## Раздел 2: Русский перевод

### Код

```python
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")
```

### Объяснение

Идентичен основному `even_or_odd.py` главы. Демонстрирует **оператор остатка (`%`)** для проверки делимости.

- `number % 2 == 0` — стандартная проверка «чётное ли число?».
- Для нечётных чисел `number % 2` — это `1`, проверка даёт `False`, выполняется ветка `else`.

### Использованные методы / концепции

- **`%`** — оператор остатка.
- **`input()`** + **`int()`**.
- **`if`/`else`**.
