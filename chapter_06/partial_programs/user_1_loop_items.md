# user_1_loop_items.py

## Section 1: English explanation

### Code

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

### Explanation

Final step of the book's `user` series — identical to the chapter's main `user.py`. It demonstrates iterating over a dictionary's key/value pairs with **`.items()`**.

- `.items()` returns a sequence of `(key, value)` pairs.
- Python automatically unpacks each pair into the loop variables `key` and `value`.
- Iteration order matches insertion order (guaranteed since Python 3.7).

Output:

```

Key: username
Value: efermi

Key: first
Value: enrico

Key: last
Value: fermi
```

### Methods / Concepts used

- **Dictionary literal**.
- **`.items()`** + tuple unpacking in `for`.

---

## Раздел 2: Русский перевод

### Код

```python
user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

for key, value in user_0.items():
    print(f"\nKey: {key}")
    print(f"Value: {value}")
```

### Объяснение

Финальный шаг книжной серии `user` — идентичен основному `user.py` главы. Демонстрирует перебор пар ключ/значение через **`.items()`**.

- `.items()` возвращает последовательность пар `(ключ, значение)`.
- Python автоматически распаковывает каждую пару в переменные `key` и `value`.
- Порядок перебора — порядок вставки (гарантирован с Python 3.7).

Вывод:

```

Key: username
Value: efermi

Key: first
Value: enrico

Key: last
Value: fermi
```

### Использованные методы / концепции

- **Литерал словаря**.
- **`.items()`** + распаковка кортежа в `for`.
