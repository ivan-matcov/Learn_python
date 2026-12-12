# cars.py

## Section 1: English explanation

### Code

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()
print(cars)
```

### Explanation

This program demonstrates the **`.reverse()`** list method — reversing the order of items in place.

- **Line 1:** Creates a list `cars` with four brand names.
- **Line 2:** Prints the list in its original order: `['bmw', 'audi', 'toyota', 'subaru']`.
- **Line 4:** `cars.reverse()` reverses the list **in place** — that is, it modifies `cars` directly. Note: it returns `None`, so do **not** write `cars = cars.reverse()` (you'd lose your list).
- **Line 5:** Prints the now-reversed list.

`.reverse()` is permanent in the sense that it changes the list, but you can simply call `.reverse()` a second time to restore the original order.

Output:

```
['bmw', 'audi', 'toyota', 'subaru']
['subaru', 'toyota', 'audi', 'bmw']
```

Two related techniques (not used here but worth knowing):
- `sorted(cars, reverse=True)` — returns a **new** sorted list in reverse alphabetical order.
- `cars[::-1]` — slice notation that returns a **new** reversed list without changing `cars`.

### Methods / Concepts used

- **`.reverse()`** — reverses a list in place.
- **In-place modification** vs returning a new value.

---

## Раздел 2: Русский перевод

### Код

```python
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)

cars.reverse()
print(cars)
```

### Объяснение

Эта программа демонстрирует метод списка **`.reverse()`** — обращение порядка элементов на месте.

- **Строка 1:** Создаёт список `cars` с четырьмя марками автомобилей.
- **Строка 2:** Выводит список в исходном порядке: `['bmw', 'audi', 'toyota', 'subaru']`.
- **Строка 4:** `cars.reverse()` переворачивает список **на месте** — то есть изменяет сам `cars`. Внимание: метод возвращает `None`, поэтому **не** пишите `cars = cars.reverse()` (вы потеряете список).
- **Строка 5:** Выводит уже перевёрнутый список.

`.reverse()` «навсегда» в том смысле, что меняет список, но достаточно вызвать `.reverse()` ещё раз, чтобы вернуть исходный порядок.

Вывод:

```
['bmw', 'audi', 'toyota', 'subaru']
['subaru', 'toyota', 'audi', 'bmw']
```

Два связанных приёма (здесь не используются, но полезно знать):
- `sorted(cars, reverse=True)` — возвращает **новый** список, отсортированный в обратном алфавитном порядке.
- `cars[::-1]` — синтаксис среза, возвращающий **новый** перевёрнутый список без изменения `cars`.

### Использованные методы / концепции

- **`.reverse()`** — переворачивает список на месте.
- **Изменение на месте** vs возврат нового значения.
