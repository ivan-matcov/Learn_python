# motorcycles_11_index_error.py

## Section 1: English explanation

### Code

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[3])
```

### Explanation

This is an **intentional error example** from the book. It demonstrates what happens when you ask for a list index that does not exist.

- **Line 1:** Creates a list with three items. The valid indices are:
  - `0` → `'honda'`
  - `1` → `'yamaha'`
  - `2` → `'suzuki'`
- **Line 2:** Tries to access `motorcycles[3]`. There is no element at index `3` (the highest valid index is `2`), so Python raises an **`IndexError`**:

```
Traceback (most recent call last):
  File "motorcycles_11_index_error.py", line 2, in <module>
    print(motorcycles[3])
          ~~~~~~~~~~~^^^
IndexError: list index out of range
```

The lesson: a list of length `n` has valid indices `0` through `n - 1`. To safely get the last item, use **`motorcycles[-1]`** instead of trying to remember the length.

### Methods / Concepts used

- **List indexing** and **off-by-one errors**.
- **`IndexError`** — raised when an index is out of range.
- **Negative indexing** as a safer alternative for the last element.

---

## Раздел 2: Русский перевод

### Код

```python
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[3])
```

### Объяснение

Это **намеренный пример ошибки** из книги. Он показывает, что происходит, когда вы запрашиваете несуществующий индекс списка.

- **Строка 1:** Создаёт список из трёх элементов. Допустимые индексы:
  - `0` → `'honda'`
  - `1` → `'yamaha'`
  - `2` → `'suzuki'`
- **Строка 2:** Пытается обратиться к `motorcycles[3]`. Элемента с индексом `3` нет (максимальный допустимый индекс — `2`), поэтому Python выбрасывает **`IndexError`**:

```
Traceback (most recent call last):
  File "motorcycles_11_index_error.py", line 2, in <module>
    print(motorcycles[3])
          ~~~~~~~~~~~^^^
IndexError: list index out of range
```

Урок: список длиной `n` имеет допустимые индексы от `0` до `n - 1`. Чтобы безопасно получить последний элемент, используйте **`motorcycles[-1]`** вместо запоминания длины.

### Использованные методы / концепции

- **Индексация списков** и **ошибки на единицу** (off-by-one).
- **`IndexError`** — возникает, когда индекс выходит за пределы.
- **Отрицательная индексация** как более безопасный способ получить последний элемент.
