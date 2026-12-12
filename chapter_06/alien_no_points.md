# alien_no_points.py

## Section 1: English explanation

### Code

```python
alien_0 = {'color': 'green', 'speed': 'slow'}

point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

### Explanation

This program demonstrates the **`.get()`** dictionary method — a safer way to look up a key that may or may not exist.

- **Line 1:** Creates a dictionary with **no** `'points'` key.
- **Line 3:** `alien_0.get('points', 'No point value assigned.')`:
  - First argument: the key to look up.
  - Second argument: the **default value** to return if the key is missing.
  - Since `'points'` doesn't exist, `.get()` returns `'No point value assigned.'`.

Compare with the regular subscript syntax:

```python
alien_0['points']   # raises KeyError if 'points' is missing!
```

So `.get()` is the right tool whenever you can't be 100% sure a key exists.

The default argument is **optional** — if you omit it, `.get()` returns `None` for missing keys:

```python
alien_0.get('points')   # returns None
```

Output:

```
No point value assigned.
```

Common idiom: `count = counts.get(item, 0)` — to read a counter that defaults to 0 for never-seen items.

### Methods / Concepts used

- **`.get(key, default)`** — safe key lookup with a fallback value.
- **`KeyError`** (avoided here, but worth knowing it exists for `dict[missing_key]`).

---

## Раздел 2: Русский перевод

### Код

```python
alien_0 = {'color': 'green', 'speed': 'slow'}

point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

### Объяснение

Эта программа демонстрирует метод словаря **`.get()`** — более безопасный способ получить значение по ключу, который может отсутствовать.

- **Строка 1:** Создаёт словарь, в котором **нет** ключа `'points'`.
- **Строка 3:** `alien_0.get('points', 'No point value assigned.')`:
  - Первый аргумент: ключ для поиска.
  - Второй аргумент: **значение по умолчанию**, возвращаемое, если ключ отсутствует.
  - Поскольку ключа `'points'` нет, `.get()` возвращает `'No point value assigned.'`.

Сравните с обычным синтаксисом доступа:

```python
alien_0['points']   # вызовет KeyError, если 'points' отсутствует!
```

Поэтому `.get()` — правильный инструмент, когда нет 100%-й уверенности, что ключ существует.

Аргумент по умолчанию **необязателен** — если его опустить, `.get()` вернёт `None` для отсутствующих ключей:

```python
alien_0.get('points')   # вернёт None
```

Вывод:

```
No point value assigned.
```

Частая идиома: `count = counts.get(item, 0)` — чтение счётчика, по умолчанию равного 0 для ранее не виденных элементов.

### Использованные методы / концепции

- **`.get(ключ, значение_по_умолчанию)`** — безопасный поиск ключа с резервным значением.
- **`KeyError`** (здесь не возникает, но полезно знать, что он бывает при `dict[отсутствующий_ключ]`).
