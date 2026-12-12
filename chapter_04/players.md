# players.py

## Section 1: English explanation

### Code

```python
players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())
```

### Explanation

This program demonstrates **list slicing** combined with a `for` loop.

- **Line 1:** Creates a list of five player names.
- **Line 3:** Prints a header.
- **Line 4:** `players[:3]` is a **slice** — it returns a *new* list containing items from the start up to (but not including) index `3`, i.e. the first three players: `['charles', 'martina', 'michael']`. The `for` loop then iterates over this slice.
- **Line 5:** Inside the loop, `player.title()` capitalizes the first letter of each name before printing.

Slice syntax is `list[start:stop:step]`, and any of those parts can be omitted:
- `players[:3]` → first three (omits `start`, defaults to 0).
- `players[2:]` → everything from index 2 to the end.
- `players[1:4]` → indices 1, 2, 3.
- `players[::2]` → every second element.

Importantly, slicing creates a **new list**; the original `players` is unchanged.

Output:

```
Here are the first three players on my team:
Charles
Martina
Michael
```

### Methods / Concepts used

- **Slicing** `list[start:stop]` (returns a new list).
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

Эта программа демонстрирует **срезы списков** в сочетании с циклом `for`.

- **Строка 1:** Создаёт список из пяти имён игроков.
- **Строка 3:** Выводит заголовок.
- **Строка 4:** `players[:3]` — это **срез**, возвращающий *новый* список с элементами от начала до (не включая) индекса `3`, т.е. первые трёх игроков: `['charles', 'martina', 'michael']`. Цикл `for` затем перебирает этот срез.
- **Строка 5:** Внутри цикла `player.title()` делает первую букву каждого имени заглавной перед выводом.

Синтаксис среза — `список[начало:конец:шаг]`, и любую часть можно опустить:
- `players[:3]` → первые три (опущено `начало`, по умолчанию 0).
- `players[2:]` → всё с индекса 2 до конца.
- `players[1:4]` → индексы 1, 2, 3.
- `players[::2]` → каждый второй элемент.

Важно: срез создаёт **новый список**; исходный `players` не меняется.

Вывод:

```
Here are the first three players on my team:
Charles
Martina
Michael
```

### Использованные методы / концепции

- **Срезы** `список[начало:конец]` (возвращает новый список).
- **Цикл `for`** по срезу.
- **Строковый метод `.title()`**.
