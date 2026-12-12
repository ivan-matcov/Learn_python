# dimensions.py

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

This program introduces **tuples**, an immutable cousin of the list.

- **Line 1:** `dimensions = (200, 50)` creates a **tuple** of two values. Tuples are written with parentheses `( )`. Once created, a tuple's items **cannot be changed** — for example, `dimensions[0] = 250` would raise a `TypeError`.
- **Lines 2–4:** Print a header, then loop over the tuple just like you would loop over a list. Tuples are iterable.
- **Line 6:** `dimensions = (400, 100)` — this looks like a modification, but it isn't. We're **rebinding** the variable name to a brand-new tuple. The old tuple still exists for a moment and is then garbage-collected. This is allowed because we're changing the variable, not the tuple itself.
- **Lines 7–9:** Print the new dimensions. The `\n` adds a blank line of separation.

Use tuples when you have a small, fixed collection of related values that shouldn't change — coordinates, RGB colors, dimensions, etc. Their immutability also makes them slightly faster and safer.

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

- **Tuple** literal with parentheses.
- **Immutability** of tuples (vs lists).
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

Эта программа знакомит с **кортежами (tuples)** — неизменяемым «родственником» списка.

- **Строка 1:** `dimensions = (200, 50)` создаёт **кортеж** из двух значений. Кортежи записываются в круглых скобках `( )`. После создания элементы кортежа **изменить нельзя** — например, `dimensions[0] = 250` вызовет `TypeError`.
- **Строки 2–4:** Выводят заголовок и перебирают кортеж циклом так же, как перебирали бы список. Кортежи итерируемы.
- **Строка 6:** `dimensions = (400, 100)` — выглядит как изменение, но это не так. Мы **переприсваиваем** имя переменной к совершенно новому кортежу. Старый кортеж ещё существует мгновение, потом удаляется сборщиком мусора. Это разрешено, потому что меняется переменная, а не сам кортеж.
- **Строки 7–9:** Выводят новые значения. `\n` добавляет пустую строку для разделения.

Используйте кортежи, когда у вас небольшой набор связанных значений, которые не должны меняться — координаты, RGB-цвета, размеры и т.п. Их неизменяемость также делает их немного быстрее и безопаснее.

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

- **Литерал кортежа** в круглых скобках.
- **Неизменяемость** кортежей (в отличие от списков).
- **Переприсваивание переменной** vs изменение на месте.
- **Цикл `for`** по кортежу.
