# formatted_name_2_argument_optional.py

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

Final step of the book's `formatted_name` series — identical to the chapter's main `formatted_name.py`. Demonstrates an **optional middle-name parameter** defaulting to an empty string, plus the **truthiness** of strings.

Output:

```
Jimi Hendrix
John Lee Hooker
```

### Methods / Concepts used

- **Default parameter** = `''`.
- **Truthiness** of strings.
- Multiple `return` paths via `if`/`else`.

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

Финальный шаг книжной серии `formatted_name` — идентичен основному `formatted_name.py` главы. Демонстрирует **необязательный параметр отчества** со значением по умолчанию — пустой строкой, и **истинность** строк.

Вывод:

```
Jimi Hendrix
John Lee Hooker
```

### Использованные методы / концепции

- **Параметр по умолчанию** = `''`.
- **Истинность** строк.
- Несколько путей `return` через `if`/`else`.
