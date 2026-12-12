# cities.py

## Section 1: English explanation

### Code

```python
prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.) "

while True:
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f"I'd love to go to {city.title()}!")
```

### Explanation

This program demonstrates the **`break`** statement and the common idiom **`while True:`** — an "infinite" loop that exits only via `break`.

- **Lines 1–2:** Build a multi-line prompt.
- **Line 4:** `while True:` — `True` is always `True`, so the condition never fails on its own. The loop relies on `break` somewhere inside the body to exit.
- **Line 5:** Read the user's input.
- **Lines 7–8:** If the user types `'quit'`, **`break`** immediately exits the loop. Unlike setting a flag, `break` exits *now*, not at the next condition check — anything after `break` in the loop body won't run for that iteration.
- **Lines 9–10:** Otherwise, echo the city name back with title-case capitalization.

Why use `while True` + `break` instead of a flag? Both work; `while True` is often a bit more direct when the exit condition isn't easily expressible as a single boolean condition.

`break` vs `continue` (refresher):
- **`break`** stops the loop completely.
- **`continue`** skips the rest of the current iteration and continues with the next one.

Example session:

```

Please enter the name of a city you have visited:
(Enter 'quit' when you are finished.) Tokyo
I'd love to go to Tokyo!

Please enter the name of a city you have visited:
(Enter 'quit' when you are finished.) quit
```

### Methods / Concepts used

- **`while True:`** infinite loop pattern.
- **`break`** to exit the loop.
- **`input()`** + multi-line prompt.

---

## Раздел 2: Русский перевод

### Код

```python
prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.) "

while True:
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f"I'd love to go to {city.title()}!")
```

### Объяснение

Эта программа демонстрирует инструкцию **`break`** и распространённый шаблон **`while True:`** — «бесконечный» цикл, выход из которого возможен только через `break`.

- **Строки 1–2:** Строится многострочное приглашение.
- **Строка 4:** `while True:` — `True` всегда истинно, поэтому условие само не может стать ложным. Цикл рассчитывает на `break` где-то внутри тела для выхода.
- **Строка 5:** Считываем ввод.
- **Строки 7–8:** Если пользователь ввёл `'quit'`, **`break`** немедленно выходит из цикла. В отличие от установки флага, `break` завершает цикл *сразу*, а не на следующей проверке условия — всё, что после `break` в теле, в этой итерации не выполняется.
- **Строки 9–10:** Иначе выводим название города в title-case.

Зачем `while True` + `break`, а не флаг? Оба способа работают; `while True` часто выглядит прямее, когда условие выхода не сводится к одному булеву выражению.

Сравнение `break` и `continue`:
- **`break`** полностью останавливает цикл.
- **`continue`** пропускает оставшуюся часть итерации и продолжает следующую.

Пример сессии:

```

Please enter the name of a city you have visited:
(Enter 'quit' when you are finished.) Tokyo
I'd love to go to Tokyo!

Please enter the name of a city you have visited:
(Enter 'quit' when you are finished.) quit
```

### Использованные методы / концепции

- Шаблон **бесконечного цикла `while True:`**.
- **`break`** для выхода из цикла.
- **`input()`** + многострочное приглашение.
