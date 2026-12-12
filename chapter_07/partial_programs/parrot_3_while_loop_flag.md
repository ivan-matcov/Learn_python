# parrot_3_while_loop_flag.py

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

Final step of the book's `parrot` series — identical to the chapter's main `parrot.py`. It demonstrates the **flag pattern** for controlling a `while` loop.

- `active` is a boolean flag that starts as `True`.
- The loop runs as long as `active` is `True`.
- When the user types `'quit'`, we set `active = False`. The loop's next condition check fails, and the loop ends.

Why a flag instead of putting the exit condition directly in `while`? Better readability and easier to extend with multiple exit conditions.

### Methods / Concepts used

- **Flag pattern** (`active = True`/`False`).
- **`while`**, **`input()`**, **`+=`** on strings.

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

Финальный шаг книжной серии `parrot` — идентичен основному `parrot.py` главы. Демонстрирует шаблон **флаг** для управления циклом `while`.

- `active` — булев флаг, начинающий со значения `True`.
- Цикл выполняется, пока `active` — `True`.
- Когда пользователь вводит `'quit'`, ставим `active = False`. На следующей проверке условие даст `False`, цикл завершится.

Зачем флаг, а не условие выхода прямо в `while`? Лучше читается и легче расширять несколькими условиями выхода.

### Использованные методы / концепции

- Шаблон **флаг** (`active = True`/`False`).
- **`while`**, **`input()`**, **`+=`** на строках.
