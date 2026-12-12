# formatted_name.py

## Section 1: English explanation

### Code

```python
def get_formatted_name(first_name, last_name, middle_name=''):
    """Return a full name, neatly formatted."""
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name('jimi', 'hendrix')
print(musician)

musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)
```

### Explanation

This program demonstrates an **optional parameter using an empty-string default** plus the truthiness shortcut.

- **Line 1:** `middle_name=''` — default to an empty string. Empty strings are **falsy** in Python (just like `None`, `0`, `[]`, `{}`).
- **Line 3:** `if middle_name:` — true only if a non-empty middle name was passed. This branches to a 3-name f-string.
- **Lines 5–6:** Otherwise, the 2-name f-string runs.
- **Line 7:** Whichever branch ran, return the result with `.title()`.

The first call (`'jimi', 'hendrix'`) uses the default empty middle name. The second (`'john', 'hooker', 'lee'`) supplies a middle name.

Output:

```
Jimi Hendrix
John Lee Hooker
```

This default-empty-string-plus-truthiness pattern is common when you have an "optional extra piece of text." Compare with the related pattern using `None` in `person.py`. Both work; choose based on what the absent value should look like.

### Methods / Concepts used

- **Default parameter** = `''` (empty string).
- **Truthiness** of strings.
- **Multiple `return` paths** via `if`/`else`.

---

## Раздел 2: Русский перевод

### Код

```python
def get_formatted_name(first_name, last_name, middle_name=''):
    """Return a full name, neatly formatted."""
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name('jimi', 'hendrix')
print(musician)

musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)
```

### Объяснение

Эта программа демонстрирует **необязательный параметр со значением по умолчанию — пустой строкой** и сокращение через истинность.

- **Строка 1:** `middle_name=''` — по умолчанию пустая строка. Пустые строки в Python **ложны** (как и `None`, `0`, `[]`, `{}`).
- **Строка 3:** `if middle_name:` — истинно только если передано непустое отчество. Эта ветка использует f-строку из трёх имён.
- **Строки 5–6:** Иначе работает f-строка из двух имён.
- **Строка 7:** Какая бы ветка ни сработала, возвращаем результат через `.title()`.

Первый вызов (`'jimi', 'hendrix'`) использует значение по умолчанию (пустое отчество). Второй (`'john', 'hooker', 'lee'`) передаёт отчество.

Вывод:

```
Jimi Hendrix
John Lee Hooker
```

Этот шаблон «пустая строка по умолчанию + проверка истинности» часто используют, когда есть «необязательный дополнительный текст». Сравните с шаблоном через `None` в `person.py`. Работают оба; выбирайте, ориентируясь на то, как должно выглядеть «отсутствующее» значение.

### Использованные методы / концепции

- **Значение по умолчанию** = `''` (пустая строка).
- **Истинность** строк.
- **Несколько путей `return`** через `if`/`else`.
