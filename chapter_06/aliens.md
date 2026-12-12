# aliens.py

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

This program demonstrates a **list of dictionaries** — the typical structure for storing many objects of the same type. It also shows how to **modify dictionary values in place**.

- **Lines 1–2:** Start with an empty list to hold all aliens.
- **Lines 4–7:** Loop 30 times. Each iteration creates a fresh dictionary representing a green alien and appends it to the list. After the loop, `aliens` is a list of 30 dictionaries.
- **Lines 9–13:** Loop over the **first three** aliens (slice `aliens[:3]`). For each, check if its color is green; if so, "upgrade" it to yellow with medium speed and 10 points. The expression `alien['color'] = 'yellow'` reassigns a key inside the dictionary — this is **mutating** the dictionary in place. Because the list contains references to those same dictionaries, the changes show up when we print the list.
- **Lines 16–18:** Print the first 5 aliens, then a literal `"..."` to indicate there are more. The first 3 should be yellow (upgraded), the next 2 still green.
- **Line 21:** `len(aliens)` returns the number of items in the list — `30`.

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

Important subtlety: each iteration of the first loop creates a **new** dictionary, so all 30 entries are independent objects. If we'd written `new_alien = some_existing_dict` and re-appended, all 30 list entries would point to the same dict — modifying one would modify all of them (an aliasing trap).

### Methods / Concepts used

- **List of dictionaries** pattern.
- **Repeated object creation** in a `for` loop.
- **Mutating a dict in place** via `dict[key] = new_value`.
- **Slicing** (`aliens[:3]`, `aliens[:5]`) to operate on a subset.
- **`len()`** built-in to count items.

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

Эта программа демонстрирует **список словарей** — типичную структуру для хранения множества объектов одного типа. Также показано, как **изменять значения словаря на месте**.

- **Строки 1–2:** Начинаем с пустого списка, в котором будут храниться все пришельцы.
- **Строки 4–7:** Цикл 30 раз. Каждая итерация создаёт новый словарь, описывающий зелёного пришельца, и добавляет его в список. После цикла `aliens` — список из 30 словарей.
- **Строки 9–13:** Перебор **первых трёх** пришельцев (срез `aliens[:3]`). У каждого проверяем, зелёный ли цвет; если да, «улучшаем» до жёлтого со средней скоростью и 10 очками. Выражение `alien['color'] = 'yellow'` переназначает значение по ключу — это **изменение словаря на месте**. Поскольку список содержит ссылки на эти же словари, изменения видны при печати списка.
- **Строки 16–18:** Выводят первые 5 пришельцев, затем литерал `"..."`, обозначающий, что есть ещё. Первые 3 должны быть жёлтыми (улучшены), следующие 2 — всё ещё зелёные.
- **Строка 21:** `len(aliens)` возвращает количество элементов в списке — `30`.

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

Важный нюанс: каждая итерация первого цикла создаёт **новый** словарь, поэтому все 30 элементов — независимые объекты. Если бы было написано `new_alien = some_existing_dict` и затем добавление в список, все 30 элементов указывали бы на один и тот же словарь — изменение одного изменяло бы их все (ловушка алиасинга).

### Использованные методы / концепции

- Шаблон **«список словарей»**.
- **Повторное создание объектов** в цикле `for`.
- **Изменение словаря на месте** через `dict[key] = новое_значение`.
- **Срезы** (`aliens[:3]`, `aliens[:5]`) для работы с подмножеством.
- Встроенная **`len()`** для подсчёта элементов.
