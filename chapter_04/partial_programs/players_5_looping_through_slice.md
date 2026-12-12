# players_5_looping_through_slice.py

## Section 1: English explanation

### Code

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())
```

### Explanation

Final step of the book's `players` series. It loops over a **slice** of the list rather than the whole list.

- `players[:3]` returns a new list containing the items at indices 0, 1, 2 — i.e., `['charles', 'martina', 'michael']`.
- The `for` loop iterates over that slice and prints each name capitalized via `.title()`.

The original list `players` is unchanged; slicing always returns a new list.

Output:

```
Here are the first three players on my team:
Charles
Martina
Michael
```

### Methods / Concepts used

- **List slicing** `[:3]`.
- **`for` loop** over a slice.
- **`.title()`** string method.

---

## Раздел 2: Русский перевод

### Код

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())
```

### Объяснение

Финальный шаг книжной серии `players`. Здесь цикл идёт по **срезу** списка, а не по всему списку.

- `players[:3]` возвращает новый список с элементами на индексах 0, 1, 2 — то есть `['charles', 'martina', 'michael']`.
- Цикл `for` перебирает этот срез и выводит каждое имя с заглавной буквы через `.title()`.

Исходный список `players` не меняется; срез всегда возвращает новый список.

Вывод:

```
Here are the first three players on my team:
Charles
Martina
Michael
```

### Использованные методы / концепции

- **Срез списка** `[:3]`.
- **Цикл `for`** по срезу.
- **Строковый метод `.title()`**.
