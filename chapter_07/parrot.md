# parrot.py

## Section 1: English explanation

### Code

```python
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True
while active:
    message = input(prompt)

    if message == 'quit':
        active = False
    else:
        print(message)
```

### Explanation

This program demonstrates the **flag** pattern — a boolean variable that controls a `while` loop.

- **Lines 1–2:** Build a multi-line prompt. Two interesting things:
  - The **`\n`** escape sequence inserts a line break inside the string.
  - **`+=`** is the **augmented assignment operator**: `prompt += "..."` is shorthand for `prompt = prompt + "..."`. So line 2 appends to the existing prompt.
- **Line 4:** Set the flag `active` to `True`. A flag is just a regular boolean variable that we read in the loop's condition and write inside the loop body.
- **Line 5:** `while active:` — the loop continues as long as `active` is `True`.
- **Line 6:** Read input from the user using the prompt we built.
- **Lines 8–9:** If the user typed `'quit'`, set `active = False`. The loop will exit on its **next** iteration check (it doesn't break out immediately — it finishes the current pass, then re-checks the condition).
- **Lines 10–11:** Otherwise, echo the message back.

Why use a flag instead of putting the exit condition directly in `while`? Two reasons:
1. **Readability** — `while active:` reads better than a complex condition.
2. **Multiple exit conditions** — if you have several different ways to stop, you can set `active = False` from any of them, keeping each branch simple.

Example session:

```

Tell me something, and I will repeat it back to you:
Enter 'quit' to end the program. Hello!
Hello!

Tell me something, and I will repeat it back to you:
Enter 'quit' to end the program. quit
```

### Methods / Concepts used

- **Flag pattern** for controlling a `while` loop.
- **`input()`** with a stored prompt.
- **`+=`** augmented assignment.
- **`\n`** newline escape sequence.

---

## Раздел 2: Русский перевод

### Код

```python
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True
while active:
    message = input(prompt)

    if message == 'quit':
        active = False
    else:
        print(message)
```

### Объяснение

Эта программа демонстрирует шаблон **флаг** — булеву переменную, управляющую циклом `while`.

- **Строки 1–2:** Строится многострочное приглашение. Две интересные детали:
  - Экранированный символ **`\n`** добавляет перенос строки внутри строки.
  - **`+=`** — оператор **составного присваивания**: `prompt += "..."` — это сокращение для `prompt = prompt + "..."`. Поэтому строка 2 дописывает к существующему приглашению.
- **Строка 4:** Устанавливаем флаг `active = True`. Флаг — это просто обычная булева переменная, которую мы читаем в условии цикла и меняем внутри его тела.
- **Строка 5:** `while active:` — цикл выполняется, пока `active` — `True`.
- **Строка 6:** Читаем ввод пользователя с подготовленным приглашением.
- **Строки 8–9:** Если пользователь ввёл `'quit'`, устанавливаем `active = False`. Цикл завершится на **следующей** проверке условия (не сразу — текущий проход заканчивается, потом проверяется условие).
- **Строки 10–11:** Иначе печатаем сообщение обратно.

Зачем использовать флаг вместо проверки условия выхода прямо в `while`? Две причины:
1. **Читаемость** — `while active:` читается лучше, чем сложное условие.
2. **Несколько условий выхода** — если есть разные способы выйти, из любого можно установить `active = False`, и каждая ветка остаётся простой.

Пример сессии:

```

Tell me something, and I will repeat it back to you:
Enter 'quit' to end the program. Hello!
Hello!

Tell me something, and I will repeat it back to you:
Enter 'quit' to end the program. quit
```

### Использованные методы / концепции

- Шаблон **флаг** для управления `while`.
- **`input()`** с заранее сохранённым приглашением.
- **`+=`** составное присваивание.
- Экранированный **`\n`**.
