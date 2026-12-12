# aliens_2_change_colors.py

## Section 1: English explanation

### Code

```python
# Make an empty list for storing aliens.
aliens = []

# Make 30 green aliens.
for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10

# Show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")

# Show how many aliens have been created.
print(f"Total number of aliens: {len(aliens)}")
```

### Explanation

Final step of the book's `aliens` series — identical to the chapter's main `aliens.py`. Demonstrates a **list of dictionaries** plus **mutating dict values in place**.

- Build 30 green aliens (each a fresh dictionary) and append to a list.
- Loop through the first 3 aliens; if green, "upgrade" them to yellow with medium speed and 10 points.
- Print the first 5 aliens (3 upgraded + 2 still green) followed by `"..."`.
- Use `len()` to report the total count.

Output (abridged):

```
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
...
Total number of aliens: 30
```

### Methods / Concepts used

- **List of dictionaries**.
- **Mutating dict values** via `dict[key] = ...`.
- **Slicing** + **`len()`**.

---

## Раздел 2: Русский перевод

### Код

```python
# Make an empty list for storing aliens.
aliens = []

# Make 30 green aliens.
for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10

# Show the first 5 aliens.
for alien in aliens[:5]:
    print(alien)
print("...")

# Show how many aliens have been created.
print(f"Total number of aliens: {len(aliens)}")
```

### Объяснение

Финальный шаг книжной серии `aliens` — идентичен основному `aliens.py` главы. Демонстрирует **список словарей** и **изменение значений словаря на месте**.

- Создаются 30 зелёных пришельцев (каждый — отдельный словарь) и добавляются в список.
- Цикл по первым 3 пришельцам; если они зелёные, «улучшаем» их до жёлтых со средней скоростью и 10 очками.
- Выводим первых 5 пришельцев (3 улучшенных + 2 ещё зелёных), затем `"..."`.
- `len()` сообщает общее количество.

Вывод (сокращённо):

```
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'yellow', 'points': 10, 'speed': 'medium'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
{'color': 'green', 'points': 5, 'speed': 'slow'}
...
Total number of aliens: 30
```

### Использованные методы / концепции

- **Список словарей**.
- **Изменение значений словаря** через `dict[key] = ...`.
- **Срезы** + **`len()`**.
