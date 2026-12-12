# dimensions_3_writing_over_tuple.py

## Section 1: English explanation

### Code

```python
dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)
```

### Explanation

Final step of the book's `dimensions` series. It demonstrates that even though tuples themselves are **immutable**, the *variable name* pointing to a tuple can be reassigned to a brand-new tuple.

- **Line 1:** Creates a 2-element tuple `(200, 50)`.
- **Lines 2–4:** Print the values one per line by iterating over the tuple.
- **Line 6:** `dimensions = (400, 100)` — this is **rebinding**, not modification. The original tuple is unchanged (in fact, no one has a reference to it anymore so it's discarded). The name `dimensions` now points to a new tuple.
- **Lines 7–9:** Print the new tuple's values.

If we tried to *change* a tuple (e.g. `dimensions[0] = 250`), Python would raise a `TypeError`, because tuple items can't be reassigned.

Output:

```
Original dimensions:
200
50

Modified dimensions:
400
100
```

### Methods / Concepts used

- **Tuples** and their **immutability**.
- **Variable rebinding** vs in-place modification.
- **`for` loop** over a tuple.

---

## Раздел 2: Русский перевод

### Код

```python
dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)
```

### Объяснение

Финальный шаг книжной серии `dimensions`. Демонстрирует, что хотя сами кортежи **неизменяемы**, *имя переменной*, указывающее на кортеж, можно переприсвоить совсем другому кортежу.

- **Строка 1:** Создаёт кортеж из двух элементов `(200, 50)`.
- **Строки 2–4:** Выводят значения по одному на строку, перебирая кортеж.
- **Строка 6:** `dimensions = (400, 100)` — это **переприсваивание**, а не изменение. Исходный кортеж не меняется (и поскольку на него больше никто не ссылается, он просто удаляется). Имя `dimensions` теперь указывает на новый кортеж.
- **Строки 7–9:** Выводят значения нового кортежа.

Если бы мы попытались *изменить* кортеж (например, `dimensions[0] = 250`), Python выбросил бы `TypeError`, потому что элементы кортежа нельзя переприсвоить.

Вывод:

```
Original dimensions:
200
50

Modified dimensions:
400
100
```

### Использованные методы / концепции

- **Кортежи** и их **неизменяемость**.
- **Переприсваивание переменной** vs изменение на месте.
- **Цикл `for`** по кортежу.
