# square_numbers.py

## Section 1: English explanation

### Code

```python
squares = []
for value in range(1, 11):
    squares.append(value**2)

print(squares)
```

### Explanation

This program builds a list of the first ten squares using a classic **for-loop + append** pattern. Compare it to the more concise `squares.py`, which does the same thing with a list comprehension.

- **Line 1:** `squares = []` creates an **empty list** that will hold the results.
- **Line 2:** `for value in range(1, 11):` starts a `for` loop that runs once for each integer 1 through 10. The colon `:` ends the loop header.
- **Line 3:** Indented under the `for`, the body executes for each iteration. `squares.append(value**2)` calculates the square of `value` and adds it to the end of `squares` using the **`.append()`** list method.
- **Line 5:** After the loop ends, prints the completed list.

Output:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

Two important Python rules visible here:
1. The colon at the end of `for` is required; without it you get a `SyntaxError`.
2. Indentation matters — the line(s) belonging to the loop must be indented (typically 4 spaces). Mixing tabs and spaces causes errors.

### Methods / Concepts used

- **`for` loop** with `range()`.
- **`.append(item)`** — adds `item` to the end of a list, in place.
- **Indentation** as syntax.

---

## Раздел 2: Русский перевод

### Код

```python
squares = []
for value in range(1, 11):
    squares.append(value**2)

print(squares)
```

### Объяснение

Эта программа строит список первых десяти квадратов классическим способом **«цикл `for` + `append`»**. Сравните с более компактным `squares.py`, делающим то же самое через списочное включение.

- **Строка 1:** `squares = []` создаёт **пустой список**, в который будут собираться результаты.
- **Строка 2:** `for value in range(1, 11):` запускает цикл `for`, который выполняется по разу для каждого целого числа от 1 до 10. Двоеточие `:` завершает заголовок цикла.
- **Строка 3:** С отступом под `for` находится тело цикла, выполняющееся на каждой итерации. `squares.append(value**2)` вычисляет квадрат `value` и добавляет его в конец `squares` методом списка **`.append()`**.
- **Строка 5:** После завершения цикла выводит готовый список.

Вывод:

```
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

Два важных правила Python, видных здесь:
1. Двоеточие в конце `for` обязательно, иначе будет `SyntaxError`.
2. Отступы значимы — строки, относящиеся к циклу, должны быть с отступом (обычно 4 пробела). Смешивание табов и пробелов вызывает ошибки.

### Использованные методы / концепции

- **Цикл `for`** с `range()`.
- **`.append(элемент)`** — добавляет `элемент` в конец списка, на месте.
- **Отступы** как часть синтаксиса.
