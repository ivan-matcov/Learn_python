# cars.py (partial_programs)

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

Identical to the chapter's main `cars.py`. Combines a **`for` loop** with an **`if`/`else`** to handle one item differently from the rest.

- `car == 'bmw'` uses the **equality operator `==`** (note: not `=`, which is assignment).
- For `'bmw'` it prints all-uppercase via `.upper()` → `BMW`.
- For all other brands, it prints title-case via `.title()` → e.g., `Audi`.

Output:

```
Audi
BMW
Subaru
Toyota
```

### Methods / Concepts used

- **`for` + `if`/`else`**.
- **`==`** equality operator.
- **`.upper()`** and **`.title()`**.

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

Идентичен основному `cars.py` главы. Объединяет **цикл `for`** с **`if`/`else`**, чтобы один элемент обработать иначе, чем остальные.

- `car == 'bmw'` использует оператор **равенства `==`** (внимание: не `=`, это присваивание).
- Для `'bmw'` выводит верхним регистром через `.upper()` → `BMW`.
- Для других марок выводит с заглавной буквы через `.title()` → например, `Audi`.

Вывод:

```
Audi
BMW
Subaru
Toyota
```

### Использованные методы / концепции

- **`for` + `if`/`else`**.
- Оператор равенства **`==`**.
- **`.upper()`** и **`.title()`**.
