# magicians.py

## Section 1: English explanation

### Code

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")

print("Thank you, everyone. That was a great magic show!")
```

### Explanation

This program demonstrates a **`for` loop** with multiple lines of work per iteration, plus code that runs **after** the loop ends.

- **Line 1:** Creates a list of three magicians.
- **Line 2:** `for magician in magicians:` — iterates over the list. On each pass, the variable `magician` is bound to the next item (`'alice'`, then `'david'`, then `'carolina'`).
- **Lines 3–4:** Both lines are indented under the `for`, so both run on every iteration. They use f-strings with `.title()` to display each magician's name capitalized. The `\n` at the end of line 4 adds a blank line for readability between magicians.
- **Line 6:** This `print()` is **not** indented under the loop, so it runs **once**, after all iterations complete. This pattern (loop body + post-loop summary) is very common.

Indentation is what tells Python where the loop body starts and stops. If you accidentally indent line 6 under the loop, it would print four times instead of once.

Output:

```
Alice, that was a great trick!
I can't wait to see your next trick, Alice.

David, that was a great trick!
I can't wait to see your next trick, David.

Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.

Thank you, everyone. That was a great magic show!
```

### Methods / Concepts used

- **`for` loop** with multi-line body.
- **Indentation** to define what is/isn't inside the loop.
- **f-string** with **`.title()`**.
- **`\n`** newline escape sequence.

---

## Раздел 2: Русский перевод

### Код

```python
magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")

print("Thank you, everyone. That was a great magic show!")
```

### Объяснение

Эта программа демонстрирует **цикл `for`** с несколькими строками работы на каждой итерации и кодом, выполняющимся **после** окончания цикла.

- **Строка 1:** Создаёт список из трёх фокусников.
- **Строка 2:** `for magician in magicians:` — перебирает список. На каждом проходе переменная `magician` принимает значение следующего элемента (`'alice'`, затем `'david'`, затем `'carolina'`).
- **Строки 3–4:** Обе строки имеют отступ под `for`, поэтому обе выполняются на каждой итерации. Они используют f-строки с `.title()` для вывода имени с заглавной буквы. `\n` в конце четвёртой строки добавляет пустую строку для разделения между фокусниками.
- **Строка 6:** Эта `print()` **не** имеет отступа под циклом, поэтому выполняется **один раз** после всех итераций. Шаблон «тело цикла + завершающий вывод» очень распространён.

Именно отступы говорят Python, где начинается и заканчивается тело цикла. Если случайно поставить отступ у строки 6 под циклом, она напечатается четыре раза вместо одного.

Вывод:

```
Alice, that was a great trick!
I can't wait to see your next trick, Alice.

David, that was a great trick!
I can't wait to see your next trick, David.

Carolina, that was a great trick!
I can't wait to see your next trick, Carolina.

Thank you, everyone. That was a great magic show!
```

### Использованные методы / концепции

- **Цикл `for`** с многострочным телом.
- **Отступы** для определения, что входит в цикл, а что нет.
- **f-строка** с **`.title()`**.
- **`\n`** — экранированный символ перевода строки.
