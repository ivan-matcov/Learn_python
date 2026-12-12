# car.py (importing_0_importing_single_class)

## Section 1: English explanation

### Code

This file is the same `Car` class as in the chapter root, with one notable difference: at the very top of the file there's a **module docstring**:

```python
"""A class that can be used to represent a car."""

class Car:
    ...
```

A string literal as the first statement of a `.py` file is the **module docstring** — it documents what the file/module does. Tools like `help(car)` and IDE tooltips read it.

The companion file `my_car.py` imports this module to use the `Car` class.

### Methods / Concepts used

- **Module docstring** at the top of a file.
- **`Car` class** with `__init__`, methods, and attributes.

---

## Раздел 2: Русский перевод

### Код

Это тот же класс `Car`, что и в корне главы, с одним отличием: в самом начале файла стоит **docstring модуля**:

```python
"""A class that can be used to represent a car."""

class Car:
    ...
```

Строковый литерал в качестве первой инструкции `.py`-файла — это **docstring модуля**, документирующий назначение файла. Его читают `help(car)`, всплывающие подсказки в IDE и т.п.

Файл-спутник `my_car.py` импортирует этот модуль для использования класса `Car`.

### Использованные методы / концепции

- **Docstring модуля** в начале файла.
- Класс **`Car`** с `__init__`, методами и атрибутами.
