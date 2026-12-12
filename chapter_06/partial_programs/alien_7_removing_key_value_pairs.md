# alien_7_removing_key_value_pairs.py

## Section 1: English explanation

### Code

```python
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)

del alien_0['points']
print(alien_0)
```

### Explanation

Final step of the book's `alien` series — identical to the chapter's main `alien.py`. Demonstrates the **`del`** statement for removing a key from a dictionary.

- `del alien_0['points']` removes the entry whose key is `'points'`. The dict is modified in place.
- If the key didn't exist, Python would raise `KeyError`.

Output:

```
{'color': 'green', 'points': 5}
{'color': 'green'}
```

Alternatives:
- `alien_0.pop('points')` — remove and return the value.
- `alien_0.pop('points', None)` — same, but returns `None` if missing instead of raising.

### Methods / Concepts used

- **`del`** statement on a dictionary key.

---

## Раздел 2: Русский перевод

### Код

```python
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)

del alien_0['points']
print(alien_0)
```

### Объяснение

Финальный шаг книжной серии `alien` — идентичен основному `alien.py` главы. Демонстрирует инструкцию **`del`** для удаления ключа из словаря.

- `del alien_0['points']` удаляет запись с ключом `'points'`. Словарь изменяется на месте.
- Если ключа нет, Python выбросит `KeyError`.

Вывод:

```
{'color': 'green', 'points': 5}
{'color': 'green'}
```

Альтернативы:
- `alien_0.pop('points')` — удалить и вернуть значение.
- `alien_0.pop('points', None)` — то же самое, но вернуть `None` при отсутствии ключа вместо ошибки.

### Использованные методы / концепции

- Инструкция **`del`** по ключу словаря.
