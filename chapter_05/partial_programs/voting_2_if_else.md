# voting_2_if_else.py

## Section 1: English explanation

### Code

```python
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
```

### Explanation

Final step of the book's `voting` series — identical to the chapter's main `voting.py`.

It demonstrates **`if`/`else`**:
- The condition `age >= 18` evaluates to `True` or `False`.
- The `if` block runs when the condition is `True`.
- The `else` block runs when the condition is `False`.

With `age = 17`, the test is `False`, so the `else` block runs.

Output:

```
Sorry, you are too young to vote.
Please register to vote as soon as you turn 18!
```

### Methods / Concepts used

- **`if`/`else`** statement.
- **Comparison operator** `>=`.

---

## Раздел 2: Русский перевод

### Код

```python
age = 17
if age >= 18:
    print("You are old enough to vote!")
    print("Have you registered to vote yet?")
else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18!")
```

### Объяснение

Финальный шаг книжной серии `voting` — идентичен основному `voting.py` главы.

Демонстрирует **`if`/`else`**:
- Условие `age >= 18` вычисляется в `True` или `False`.
- Блок `if` выполняется, если условие `True`.
- Блок `else` выполняется, если условие `False`.

При `age = 17` проверка — `False`, поэтому выполняется блок `else`.

Вывод:

```
Sorry, you are too young to vote.
Please register to vote as soon as you turn 18!
```

### Использованные методы / концепции

- Оператор **`if`/`else`**.
- Оператор сравнения `>=`.
