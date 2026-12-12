# first_numbers.py

## Section 1: English explanation

### Code

```python
numbers = list(range(1, 6))
print(numbers)
```

### Explanation

This program demonstrates how to convert a `range` into a **list**.

- **`range(1, 6)`** is a **range object** — a lightweight, lazy sequence that produces 1, 2, 3, 4, 5 on demand. The upper bound `6` is exclusive.
- **`list(...)`** is a built-in function (technically the constructor for the `list` type). It takes any iterable and returns a list containing those items. Wrapping `range(1, 6)` with `list()` gives `[1, 2, 3, 4, 5]`.
- **`print(numbers)`** displays the list.

Why convert? You usually don't need to — a `range` is fine for looping. But if you want to **store**, **slice**, or **modify** the numbers, you need an actual list.

Output:

```
[1, 2, 3, 4, 5]
```

### Methods / Concepts used

- **`range(start, stop)`** — lazy sequence of integers.
- **`list(iterable)`** — constructs a list from any iterable.

---

## Раздел 2: Русский перевод

### Код

```python
numbers = list(range(1, 6))
print(numbers)
```

### Объяснение

Эта программа показывает, как преобразовать `range` в **список**.

- **`range(1, 6)`** — это **объект диапазона**, лёгкая «ленивая» последовательность, которая по запросу выдаёт 1, 2, 3, 4, 5. Верхняя граница `6` не включается.
- **`list(...)`** — встроенная функция (точнее, конструктор типа `list`). Она принимает любой итерируемый объект и возвращает список из его элементов. Обёртка `list(range(1, 6))` даёт `[1, 2, 3, 4, 5]`.
- **`print(numbers)`** выводит список.

Зачем преобразовывать? Обычно не нужно — для циклов `range` подходит. Но если требуется **хранить**, **резать срезами** или **изменять** числа, нужен настоящий список.

Вывод:

```
[1, 2, 3, 4, 5]
```

### Использованные методы / концепции

- **`range(начало, конец)`** — ленивая последовательность целых чисел.
- **`list(итерируемое)`** — создаёт список из любого итерируемого объекта.
