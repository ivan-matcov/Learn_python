# name_function.py

## Section 1: English explanation

### Code

```python
def get_formatted_name(first, last, middle=''):
    """Generate a neatly formatted full name."""
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()
```

### Explanation

This is the **function under test** for the rest of the chapter. It's deliberately small so the focus stays on testing.

- **Two required parameters:** `first` and `last`.
- **One optional parameter:** `middle`, with a default of an empty string `''`.
- **Truthiness check:** `if middle:` — an empty string is falsy, so the `if` branch runs only when a real middle name was passed in.
- **Two output formats:**
  - With middle name: `"First Middle Last"`.
  - Without: `"First Last"`.
- **`.title()`** capitalizes each word so the function is forgiving about input case (`'janis'` → `'Janis'`).

This module **does not run any code at import time** — it only defines the function. That's important: a test file can `import` it without side effects.

#### Examples

```python
get_formatted_name('janis', 'joplin')                   # 'Janis Joplin'
get_formatted_name('wolfgang', 'mozart', 'amadeus')     # 'Wolfgang Amadeus Mozart'
```

### Methods / Concepts used

- **Function with optional parameter** (default `=''`).
- **Truthiness of strings** for branching.
- **f-strings**, **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
def get_formatted_name(first, last, middle=''):
    """Generate a neatly formatted full name."""
    if middle:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()
```

### Объяснение

Это **тестируемая функция** для остальной части главы. Она специально маленькая, чтобы внимание было на тестировании.

- **Два обязательных параметра:** `first` и `last`.
- **Один необязательный параметр:** `middle`, со значением по умолчанию — пустой строкой `''`.
- **Проверка истинности:** `if middle:` — пустая строка ложна, поэтому ветка `if` выполняется только если реально передали отчество.
- **Два формата вывода:**
  - С отчеством: `"First Middle Last"`.
  - Без: `"First Last"`.
- **`.title()`** делает первую букву каждого слова заглавной, поэтому функция терпима к регистру ввода (`'janis'` → `'Janis'`).

Этот модуль **не запускает никакого кода при импорте** — только определяет функцию. Это важно: тестовый файл может его `import`-ировать без побочных эффектов.

#### Примеры

```python
get_formatted_name('janis', 'joplin')                   # 'Janis Joplin'
get_formatted_name('wolfgang', 'mozart', 'amadeus')     # 'Wolfgang Amadeus Mozart'
```

### Использованные методы / концепции

- **Функция с необязательным параметром** (по умолчанию `=''`).
- **Истинность строк** для ветвления.
- **f-строки**, **`.title()`**.
