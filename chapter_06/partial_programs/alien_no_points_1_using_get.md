# alien_no_points_1_using_get.py

## Section 1: English explanation

### Code

```python
alien_0 = {'color': 'green', 'speed': 'slow'}

point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

### Explanation

Final step of the book's `alien_no_points` series — identical to the chapter's main `alien_no_points.py`. Demonstrates the **`.get()`** dictionary method with a default value.

- `alien_0` has no `'points'` key.
- `alien_0.get('points', 'No point value assigned.')` returns the default string instead of raising a `KeyError`.

`.get()` is the standard "safe lookup" tool when a key may or may not exist.

Output:

```
No point value assigned.
```

### Methods / Concepts used

- **`.get(key, default)`** — safe key lookup.

---

## Раздел 2: Русский перевод

### Код

```python
alien_0 = {'color': 'green', 'speed': 'slow'}

point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

### Объяснение

Финальный шаг книжной серии `alien_no_points` — идентичен основному `alien_no_points.py` главы. Демонстрирует метод словаря **`.get()`** со значением по умолчанию.

- В `alien_0` нет ключа `'points'`.
- `alien_0.get('points', 'No point value assigned.')` возвращает строку по умолчанию вместо `KeyError`.

`.get()` — стандартный «безопасный» способ получить значение, когда ключ может отсутствовать.

Вывод:

```
No point value assigned.
```

### Использованные методы / концепции

- **`.get(ключ, значение_по_умолчанию)`** — безопасный поиск ключа.
