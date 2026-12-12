# cars.py

## Section 1: English explanation

### Code

```python
cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
```

### Explanation

This program shows how to mix a **`for` loop** with an **`if`/`else`** test to handle one item differently from the rest.

- **Line 1:** A list of car-brand strings.
- **Line 3:** Iterates over each `car` in the list.
- **Line 4:** `if car == 'bmw':` — the **equality operator (`==`)** compares two values. Note: `==` (comparison) is **completely different** from `=` (assignment). Mixing them up is one of the most common beginner errors.
- **Line 5:** When the current item is `'bmw'`, print it in uppercase using **`.upper()`**, which returns `"BMW"`. (BMW is an acronym, so all caps is appropriate.)
- **Lines 6–7:** Otherwise, print the brand with `.title()` (first letter capitalized).

Output:

```
Audi
BMW
Subaru
Toyota
```

Comparison rules in Python:
- String comparison with `==` is **case-sensitive**: `'BMW' == 'bmw'` is `False`. To compare ignoring case, lowercase both sides first: `car.lower() == 'bmw'`.

### Methods / Concepts used

- **`for` loop** + **`if`/`else`**.
- **`==`** equality operator (vs `=` assignment).
- **`.upper()`** and **`.title()`** string methods.

---

## Раздел 2: Русский перевод

### Код

```python
cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
```

### Объяснение

Эта программа показывает, как смешивать **цикл `for`** с проверкой **`if`/`else`**, чтобы один элемент обработать иначе, чем остальные.

- **Строка 1:** Список строк с марками машин.
- **Строка 3:** Перебирает каждый `car` из списка.
- **Строка 4:** `if car == 'bmw':` — оператор **равенства (`==`)** сравнивает два значения. Важно: `==` (сравнение) **полностью отличается** от `=` (присваивание). Их путаница — одна из самых частых ошибок новичков.
- **Строка 5:** Когда текущий элемент — `'bmw'`, выводит его в верхнем регистре через **`.upper()`**, что даёт `"BMW"`. (BMW — аббревиатура, и заглавные буквы здесь уместны.)
- **Строки 6–7:** Иначе выводит марку через `.title()` (первая буква заглавная).

Вывод:

```
Audi
BMW
Subaru
Toyota
```

Правила сравнения в Python:
- Сравнение строк через `==` **чувствительно к регистру**: `'BMW' == 'bmw'` — это `False`. Чтобы сравнивать без учёта регистра, приведите обе стороны к нижнему: `car.lower() == 'bmw'`.

### Использованные методы / концепции

- **Цикл `for`** + **`if`/`else`**.
- Оператор равенства **`==`** (vs `=` присваивание).
- Строковые методы **`.upper()`** и **`.title()`**.
