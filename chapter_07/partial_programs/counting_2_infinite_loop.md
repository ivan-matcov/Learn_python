# counting_2_infinite_loop.py

## Section 1: English explanation

### Code

```python
# This loop runs forever!
x = 1
while x <= 5:
    print(x)
```

### Explanation

This is a **deliberately broken example** from the book — a classic **infinite loop** bug.

- **Line 2:** `x = 1`.
- **Line 3:** `while x <= 5:` — looks reasonable: keep looping while `x` is at most 5.
- **Line 4:** `print(x)` — prints `1` and then... loops back to the condition. The condition is **still** `True` because `x` is still `1`. So `print(x)` runs again. And again. Forever.

The bug: **the loop body never changes `x`**. To escape from a `while` loop, **something inside the body must eventually make the condition `False`**. Here we forgot to increment `x`.

The fix is to add `x += 1` to the body:

```python
x = 1
while x <= 5:
    print(x)
    x += 1   # the missing line!
```

Now `x` becomes 2, 3, 4, 5, 6 — and at 6 the condition fails and the loop ends.

If you run the broken version, **press `Ctrl + C`** in the terminal to interrupt it. That's the universal "stop the running program" key.

### Why this matters

Infinite loops are one of the most common beginner bugs. Whenever you write a `while` loop, look at the body and ask: *"What inside this block will eventually make the condition false?"* If the answer is nothing, you've got an infinite loop.

### Methods / Concepts used

- **`while` loop** mechanics.
- **Infinite loop** as a common bug class.
- **`Ctrl + C`** to interrupt a runaway process.

---

## Раздел 2: Русский перевод

### Код

```python
# This loop runs forever!
x = 1
while x <= 5:
    print(x)
```

### Объяснение

Это **намеренно сломанный пример** из книги — классическая ошибка **бесконечного цикла**.

- **Строка 2:** `x = 1`.
- **Строка 3:** `while x <= 5:` — выглядит разумно: повторять, пока `x` не более 5.
- **Строка 4:** `print(x)` — выводит `1`, а затем... возвращается к проверке условия. Условие **по-прежнему** `True`, потому что `x` по-прежнему `1`. Поэтому `print(x)` выполняется снова. И снова. Бесконечно.

Ошибка: **тело цикла не меняет `x`**. Чтобы выйти из цикла `while`, **что-то внутри тела должно в какой-то момент сделать условие `False`**. Здесь забыли увеличить `x`.

Исправление — добавить `x += 1` в тело:

```python
x = 1
while x <= 5:
    print(x)
    x += 1   # пропущенная строка!
```

Теперь `x` станет 2, 3, 4, 5, 6 — и при 6 условие не выполнится, и цикл закончится.

Если вы запустили сломанную версию, **нажмите `Ctrl + C`** в терминале, чтобы прервать. Это универсальная клавиша «остановить выполняющуюся программу».

### Почему это важно

Бесконечные циклы — одна из самых частых ошибок у новичков. Каждый раз, когда пишете цикл `while`, смотрите на тело и спрашивайте: *«Что внутри этого блока в какой-то момент сделает условие ложным?»* Если ответа нет — у вас бесконечный цикл.

### Использованные методы / концепции

- Механика цикла **`while`**.
- **Бесконечный цикл** как распространённая категория багов.
- **`Ctrl + C`** для прерывания зацикленного процесса.
