# rollercoaster.py (partial_programs)

## Section 1: English explanation

### Code

```python
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")
```

### Explanation

Identical to the chapter's main `rollercoaster.py`. Demonstrates **`input()`** + **`int()`** + a height-based `if`/`else`.

- `input(...)` returns whatever the user types as a **string**.
- `int(...)` converts that string to an integer so we can compare it with `48`.

### Methods / Concepts used

- **`input(prompt)`**, **`int()`**, **`if`/`else`**.

---

## Раздел 2: Русский перевод

### Код

```python
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")
```

### Объяснение

Идентичен основному `rollercoaster.py` главы. Демонстрирует **`input()`** + **`int()`** + `if`/`else` по росту.

- `input(...)` возвращает то, что ввёл пользователь, **в виде строки**.
- `int(...)` преобразует эту строку в целое число, чтобы можно было сравнить с `48`.

### Использованные методы / концепции

- **`input(приглашение)`**, **`int()`**, **`if`/`else`**.
