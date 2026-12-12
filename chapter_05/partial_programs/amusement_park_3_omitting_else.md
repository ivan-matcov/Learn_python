# amusement_park_3_omitting_else.py

## Section 1: English explanation

### Code

```python
age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f"Your admission cost is ${price}.")
```

### Explanation

Final step of the book's `amusement_park` series — identical to the chapter's main `amusement_park.py`. Demonstrates an **`if`/`elif` chain** without an `else`.

- Python checks each condition top to bottom.
- The first `True` branch runs; the rest are skipped.
- For `age = 12`: `age < 4` is False, `age < 18` is True → `price = 25`.

Output:

```
Your admission cost is $25.
```

The book's title — "omitting else" — refers to the fact that the last branch could be simplified to a plain `else:` (since by that point we already know nothing else matched). Either style is valid; using `else:` is slightly cleaner because it guarantees `price` is always assigned, even if the boundary conditions are tweaked later.

### Methods / Concepts used

- **`if`/`elif`** chain (no `else`).
- **First-match-wins** evaluation.
- **f-string** with a literal `$`.

---

## Раздел 2: Русский перевод

### Код

```python
age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f"Your admission cost is ${price}.")
```

### Объяснение

Финальный шаг книжной серии `amusement_park` — идентичен основному `amusement_park.py` главы. Демонстрирует цепочку **`if`/`elif`** без `else`.

- Python проверяет условия сверху вниз.
- Первая `True`-ветка выполняется; остальные пропускаются.
- Для `age = 12`: `age < 4` — False, `age < 18` — True → `price = 25`.

Вывод:

```
Your admission cost is $25.
```

Название из книги — «omitting else» («опуская else») — намекает на то, что последнюю ветку можно упростить до простого `else:` (ведь к тому моменту мы уже знаем, что ничего другого не подошло). Оба стиля корректны; вариант с `else:` чуть аккуратнее, потому что гарантирует, что `price` всегда будет присвоено, даже если позже изменят граничные условия.

### Использованные методы / концепции

- Цепочка **`if`/`elif`** (без `else`).
- Вычисление **«первое совпадение побеждает»**.
- **f-строка** с литеральным знаком `$`.
