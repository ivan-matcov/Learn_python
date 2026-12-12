# bicycles.py

## Section 1: English explanation

### Code

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My first bicycle was a {bicycles[0].title()}."

print(message)
```

### Explanation

This program shows how to **access an individual element of a list by its index**, and how to use that element inside an f-string.

- **Line 1:** Creates a list called `bicycles` with four string elements.
- **Line 2:** Builds a message using an f-string. Inside `{ }` we have the expression `bicycles[0].title()`.
  - **`bicycles[0]`** — square-bracket indexing. Python lists are **zero-indexed**, meaning the first item is at index `0`, the second at `1`, and so on. So `bicycles[0]` gives `'trek'`.
  - **`.title()`** — string method that returns `'Trek'` (first letter capitalized).
  - The whole f-string therefore evaluates to `"My first bicycle was a Trek."`.
- **Line 4:** Prints the message.

Useful related indexing tricks:
- `bicycles[-1]` — the **last** item (negative indexing).
- `bicycles[-2]` — second-to-last, and so on.

Output:

```
My first bicycle was a Trek.
```

### Methods / Concepts used

- **List indexing** with `[index]` (zero-based).
- **`.title()`** — capitalizes the first letter.
- **f-string** with embedded expression.

---

## Раздел 2: Русский перевод

### Код

```python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message = f"My first bicycle was a {bicycles[0].title()}."

print(message)
```

### Объяснение

Эта программа показывает, как **обращаться к отдельному элементу списка по его индексу** и использовать этот элемент внутри f-строки.

- **Строка 1:** Создаёт список `bicycles` из четырёх строковых элементов.
- **Строка 2:** Формирует сообщение с помощью f-строки. Внутри `{ }` находится выражение `bicycles[0].title()`.
  - **`bicycles[0]`** — индексация в квадратных скобках. Списки в Python **индексируются с нуля**: первый элемент имеет индекс `0`, второй — `1`, и т.д. Значит, `bicycles[0]` даёт `'trek'`.
  - **`.title()`** — строковый метод, возвращающий `'Trek'` (первая буква заглавная).
  - Вся f-строка превращается в `"My first bicycle was a Trek."`.
- **Строка 4:** Выводит сообщение.

Полезные приёмы индексации:
- `bicycles[-1]` — **последний** элемент (отрицательная индексация).
- `bicycles[-2]` — предпоследний, и т.д.

Вывод:

```
My first bicycle was a Trek.
```

### Использованные методы / концепции

- **Индексация списка** через `[индекс]` (с нуля).
- **`.title()`** — заглавная первая буква.
- **f-строка** со встроенным выражением.
