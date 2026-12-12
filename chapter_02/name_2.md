# name_2.py

## Section 1: English explanation

### Code

```python
name = "Ada Lovelace"
print(name.upper())
print(name.lower())
```

### Explanation

This program demonstrates two more **string methods** for changing letter case.

- **Line 1:** Assigns the string `"Ada Lovelace"` to the variable `name`.
- **Line 2:** `name.upper()` returns a new string with all letters converted to **uppercase**: `"ADA LOVELACE"`. The result is printed.
- **Line 3:** `name.lower()` returns a new string with all letters converted to **lowercase**: `"ada lovelace"`. The result is printed.

Neither method modifies `name`. Each call returns a brand-new string, leaving the original untouched.

Output:

```
ADA LOVELACE
ada lovelace
```

The `.lower()` method is especially useful for storing data — for example, you can lowercase user input before saving it so that name lookups don't depend on capitalization.

### Methods / Concepts used

- **`.upper()`** — returns the string in all uppercase.
- **`.lower()`** — returns the string in all lowercase.
- **Multiple `print()` calls** for multi-line output.

---

## Раздел 2: Русский перевод

### Код

```python
name = "Ada Lovelace"
print(name.upper())
print(name.lower())
```

### Объяснение

Эта программа демонстрирует ещё два **метода строк**, изменяющих регистр букв.

- **Строка 1:** Присваивает строку `"Ada Lovelace"` переменной `name`.
- **Строка 2:** `name.upper()` возвращает новую строку, в которой все буквы переведены в **верхний регистр**: `"ADA LOVELACE"`. Результат выводится на экран.
- **Строка 3:** `name.lower()` возвращает новую строку, в которой все буквы переведены в **нижний регистр**: `"ada lovelace"`. Результат выводится на экран.

Ни один из методов не изменяет переменную `name`. Каждый вызов возвращает совершенно новую строку, оставляя исходную нетронутой.

Вывод:

```
ADA LOVELACE
ada lovelace
```

Метод `.lower()` особенно полезен при хранении данных: например, можно перевести пользовательский ввод в нижний регистр перед сохранением, чтобы поиск имён не зависел от регистра букв.

### Использованные методы / концепции

- **`.upper()`** — возвращает строку целиком в верхнем регистре.
- **`.lower()`** — возвращает строку целиком в нижнем регистре.
- **Несколько вызовов `print()`** для вывода в несколько строк.
