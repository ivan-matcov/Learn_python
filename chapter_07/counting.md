# counting.py

## Section 1: English explanation

### Code

```python
current_number = 0
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)
```

### Explanation

This program demonstrates the **`continue`** statement — skipping the rest of the current iteration and jumping back to the loop's condition check.

- **Line 1:** Initialize a counter at 0.
- **Line 2:** Loop while `current_number < 10`.
- **Line 3:** Increment the counter by 1 (`+=` is shorthand for `current_number = current_number + 1`).
- **Line 4:** Check whether the current number is even (`% 2 == 0`).
- **Line 5:** **`continue`** — if the number is even, skip the remaining lines of this iteration. Control jumps back to the `while` condition check, then proceeds to the next iteration.
- **Line 7:** Otherwise, print the number.

Net effect: the loop counts 1 through 10, but only prints the **odd** numbers.

Output:

```
1
3
5
7
9
```

`continue` vs `break`:

| Keyword | Effect |
|---|---|
| `continue` | Skip the rest of this iteration; check the condition again and continue looping. |
| `break` | Stop the loop entirely and jump to the code after it. |

A subtle but important detail: the increment (`current_number += 1`) is **before** the `continue`, not after. Otherwise, the loop would skip the increment for even numbers and run forever.

### Methods / Concepts used

- **`while` loop**.
- **`continue`** to skip iterations.
- **Modulo `%`** for evenness check.
- **`+=`** augmented assignment.

---

## Раздел 2: Русский перевод

### Код

```python
current_number = 0
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)
```

### Объяснение

Эта программа демонстрирует инструкцию **`continue`** — она пропускает оставшуюся часть текущей итерации и возвращает управление к проверке условия цикла.

- **Строка 1:** Инициализируем счётчик нулём.
- **Строка 2:** Цикл, пока `current_number < 10`.
- **Строка 3:** Увеличиваем счётчик на 1 (`+=` — сокращение `current_number = current_number + 1`).
- **Строка 4:** Проверяем, чётное ли текущее число (`% 2 == 0`).
- **Строка 5:** **`continue`** — если число чётное, пропустить оставшиеся строки этой итерации. Управление возвращается к проверке условия `while`, и начинается следующая итерация.
- **Строка 7:** Иначе выводим число.

Результат: цикл считает от 1 до 10, но выводит только **нечётные** числа.

Вывод:

```
1
3
5
7
9
```

Сравнение `continue` и `break`:

| Ключевое слово | Эффект |
|---|---|
| `continue` | Пропустить оставшуюся часть итерации; проверить условие и продолжить цикл. |
| `break` | Полностью прервать цикл и перейти к коду за ним. |

Тонкая, но важная деталь: инкремент (`current_number += 1`) идёт **перед** `continue`, а не после. Иначе для чётных чисел инкремент пропускался бы, и цикл стал бы бесконечным.

### Использованные методы / концепции

- Цикл **`while`**.
- **`continue`** для пропуска итераций.
- **Остаток `%`** для проверки чётности.
- **`+=`** составное присваивание.
