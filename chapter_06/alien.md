# alien.py

## Section 1: English explanation

### Code

```python
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)

del alien_0['points']
print(alien_0)
```

### Explanation

This program shows two things:
1. **Inline (one-line) dictionary literals**.
2. The **`del` statement** for removing a key/value pair from a dictionary.

- **Line 1:** Creates a dictionary with two key/value pairs on a single line. This compact form is fine when the dict is small.
- **Line 2:** Print the whole dictionary. Python's default representation uses `{ }` and `key: value` notation.
- **Line 4:** `del alien_0['points']` — the **`del` statement** removes the entry whose key is `'points'`. After this line, the dictionary has only `'color'` left. `del` modifies the dictionary in place; if the key doesn't exist, you'll get a `KeyError`.
- **Line 5:** Print again to confirm the change.

Output:

```
{'color': 'green', 'points': 5}
{'color': 'green'}
```

Other ways to remove a key:

| Method | Behavior |
|---|---|
| `del d[key]` | Remove. Raises `KeyError` if missing. |
| `d.pop(key)` | Remove **and** return the value. Raises `KeyError` if missing. |
| `d.pop(key, default)` | Remove if present; otherwise return `default` (no error). |

`del` can also remove variables (`del x`), list items (`del lst[0]`), entire lists, etc. — it's a general "remove this binding" statement.

### Methods / Concepts used

- **Inline dictionary literal**.
- **`del` statement** for removing a key from a dictionary.
- Default `repr` of a dictionary in `print()`.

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

Эта программа показывает две вещи:
1. **Однострочные литералы словарей**.
2. **Инструкция `del`** для удаления пары ключ/значение из словаря.

- **Строка 1:** Создаёт словарь с двумя парами на одной строке. Эта компактная форма удобна, когда словарь небольшой.
- **Строка 2:** Выводит весь словарь. Стандартное представление Python использует `{ }` и нотацию `ключ: значение`.
- **Строка 4:** `del alien_0['points']` — инструкция **`del`** удаляет запись с ключом `'points'`. После этой строки в словаре остаётся только `'color'`. `del` изменяет словарь на месте; если ключа нет, возникнет `KeyError`.
- **Строка 5:** Снова выводит, чтобы подтвердить изменение.

Вывод:

```
{'color': 'green', 'points': 5}
{'color': 'green'}
```

Другие способы удалить ключ:

| Метод | Поведение |
|---|---|
| `del d[key]` | Удалить. `KeyError`, если ключа нет. |
| `d.pop(key)` | Удалить **и** вернуть значение. `KeyError`, если ключа нет. |
| `d.pop(key, default)` | Удалить, если есть; иначе вернуть `default` (без ошибки). |

`del` также умеет удалять переменные (`del x`), элементы списков (`del lst[0]`), целые списки и т.д. — это общая инструкция «удали эту привязку».

### Использованные методы / концепции

- **Однострочный литерал словаря**.
- **Инструкция `del`** для удаления ключа из словаря.
- Стандартное `repr` словаря в `print()`.
