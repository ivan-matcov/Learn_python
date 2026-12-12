# motorcycles.py

## Section 1: English explanation

### Code

```python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f"\nA {too_expensive.title()} is too expensive for me.")
```

### Explanation

This program shows how to **remove an item from a list by its value** and then reuse that value in a message.

- **Line 1:** Creates a list called `motorcycles` containing four string elements. Lists in Python are written in square brackets `[ ]`, with items separated by commas. They are **ordered** and **mutable** (you can change them).
- **Line 2:** Prints the whole list. Python shows it with the brackets and quotes: `['honda', 'yamaha', 'suzuki', 'ducati']`.
- **Line 4:** Stores the string `'ducati'` in the variable `too_expensive`. This is useful because we'll need that value twice — once to remove it, once to print it.
- **Line 5:** `motorcycles.remove(too_expensive)` — the **`.remove()`** list method searches the list for the first occurrence of the given value and deletes it. Note: `.remove()` modifies the list **in place** (it changes `motorcycles`) and returns `None`.
- **Line 6:** Prints the list again, now without `'ducati'`.
- **Line 7:** Builds an f-string. `\n` is the **newline escape sequence** — it inserts a blank line before the message. `too_expensive.title()` capitalizes the brand name → `"Ducati"`.

Output:

```
['honda', 'yamaha', 'suzuki', 'ducati']
['honda', 'yamaha', 'suzuki']

A Ducati is too expensive for me.
```

### Methods / Concepts used

- **List literal** `[ ]`.
- **`.remove(value)`** — removes the first occurrence of `value` from the list, in place.
- **Storing a value in a variable** to use it twice.
- **`\n`** — newline escape sequence inside a string.
- **f-string** with **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f"\nA {too_expensive.title()} is too expensive for me.")
```

### Объяснение

Эта программа показывает, как **удалить элемент списка по его значению** и затем повторно использовать это значение в сообщении.

- **Строка 1:** Создаёт список `motorcycles` из четырёх строковых элементов. Списки в Python записываются в квадратных скобках `[ ]`, элементы разделяются запятыми. Списки **упорядочены** и **изменяемы**.
- **Строка 2:** Выводит весь список целиком. Python печатает его со скобками и кавычками: `['honda', 'yamaha', 'suzuki', 'ducati']`.
- **Строка 4:** Сохраняет строку `'ducati'` в переменной `too_expensive`. Это удобно, потому что значение понадобится дважды — для удаления и для вывода.
- **Строка 5:** `motorcycles.remove(too_expensive)` — метод списка **`.remove()`** ищет первое вхождение указанного значения и удаляет его. Важно: `.remove()` изменяет список **на месте** и возвращает `None`.
- **Строка 6:** Снова выводит список — уже без `'ducati'`.
- **Строка 7:** Строит f-строку. `\n` — **экранированный символ перевода строки**, добавляющий пустую строку перед сообщением. `too_expensive.title()` делает первую букву марки заглавной → `"Ducati"`.

Вывод:

```
['honda', 'yamaha', 'suzuki', 'ducati']
['honda', 'yamaha', 'suzuki']

A Ducati is too expensive for me.
```

### Использованные методы / концепции

- **Литерал списка** `[ ]`.
- **`.remove(значение)`** — удаляет первое вхождение `значение` из списка, на месте.
- **Сохранение значения в переменной** для двукратного использования.
- **`\n`** — экранированный перевод строки внутри строки.
- **f-строка** с **`.title()`**.
