# person.py

## Section 1: English explanation

### Code

```python
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)
```

### Explanation

This program demonstrates an **optional parameter** with a default of `None` plus the **truthiness check** trick — a common pattern when an argument might or might not be supplied.

- **Line 1:** `age=None` — the default is `None`, the universal "no value" sentinel in Python. We use `None` (rather than `0`) because `0` could be a valid age.
- **Line 3:** Always include `'first'` and `'last'` in the dictionary.
- **Line 4:** `if age:` — Python's "truthiness" check. `None` is falsy, so this branch is skipped when `age` wasn't passed. **Note**: this also skips when `age` is `0`, which would be wrong if 0 is a valid age. The strictly correct test is `if age is not None:`.
- **Line 5:** Add the `'age'` key only if a real age was provided.
- **Line 6:** Return the assembled dictionary.
- **Lines 8–9:** Call the function with all three values. The third is passed as a **keyword argument** (`age=27`), which is more readable than `27` alone.

Output:

```
{'first': 'jimi', 'last': 'hendrix', 'age': 27}
```

### Methods / Concepts used

- **Default parameter** = `None`.
- **Truthiness** vs `is None` — important when zero could be valid.
- **Returning a dictionary** from a function.

---

## Раздел 2: Русский перевод

### Код

```python
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)
```

### Объяснение

Эта программа демонстрирует **необязательный параметр** со значением по умолчанию `None` и трюк с **проверкой истинности** — частый шаблон, когда аргумент может быть передан или нет.

- **Строка 1:** `age=None` — значение по умолчанию равно `None`, универсальной «отметке отсутствия значения» в Python. Используем `None` (а не `0`), потому что `0` может быть валидным возрастом.
- **Строка 3:** Всегда добавляем `'first'` и `'last'` в словарь.
- **Строка 4:** `if age:` — проверка истинности Python. `None` — ложно, поэтому ветка пропускается, если `age` не было передано. **Замечание**: эта проверка также пропустит случай, когда `age == 0`, что было бы неверно, если 0 — валидный возраст. Строго правильная проверка — `if age is not None:`.
- **Строка 5:** Добавляем ключ `'age'` только если возраст реально передан.
- **Строка 6:** Возвращаем составленный словарь.
- **Строки 8–9:** Вызываем функцию со всеми тремя значениями. Третий аргумент передан как **именованный** (`age=27`) — это читается лучше, чем просто `27`.

Вывод:

```
{'first': 'jimi', 'last': 'hendrix', 'age': 27}
```

### Использованные методы / концепции

- **Параметр по умолчанию** = `None`.
- **Истинность** vs `is None` — важно, когда `0` может быть валидным.
- **Возврат словаря** из функции.
