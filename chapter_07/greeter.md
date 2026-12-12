# greeter.py

## Section 1: English explanation

### Code

```python
prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"\nHello, {name}!")
```

### Explanation

This program shows how to build a **multi-line prompt** by appending strings, then use it with `input()`.

- **Line 1:** Start with the first line of the prompt.
- **Line 2:** Append a second line using `+=`. The `\n` makes the second sentence appear on a new line in the terminal. Note the trailing space after the question mark — it gives the user a visual gap between the question and their typed answer.
- **Line 4:** `input(prompt)` displays the multi-line prompt and waits for the user's reply. The reply (a string) is stored in `name`.
- **Line 5:** Greet the user with an f-string. The leading `\n` adds a blank line before the greeting for cleaner output.

Example session:

```
If you share your name, we can personalize the messages you see.
What is your first name? Eric

Hello, Eric!
```

A small but meaningful style detail: putting the prompt text in a variable (instead of inline inside `input(...)`) keeps the function call on a single, simple line and makes long prompts easier to edit.

### Methods / Concepts used

- **`input(prompt)`** with a multi-line prompt.
- **String concatenation** with `+=`.
- **f-string** for output.

---

## Раздел 2: Русский перевод

### Код

```python
prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"\nHello, {name}!")
```

### Объяснение

Эта программа показывает, как собрать **многострочное приглашение**, дописывая к строке, и затем использовать его в `input()`.

- **Строка 1:** Начинаем с первой строки приглашения.
- **Строка 2:** Дописываем вторую строку через `+=`. `\n` заставляет второе предложение появиться на новой строке в терминале. Обратите внимание на пробел после вопросительного знака — он создаёт визуальный отступ между вопросом и тем, что пользователь напечатает.
- **Строка 4:** `input(prompt)` показывает многострочное приглашение и ждёт ответа пользователя. Ответ (строка) сохраняется в `name`.
- **Строка 5:** Приветствует пользователя через f-строку. Ведущий `\n` добавляет пустую строку перед приветствием для опрятного вывода.

Пример сессии:

```
If you share your name, we can personalize the messages you see.
What is your first name? Eric

Hello, Eric!
```

Маленькая, но важная стилистическая деталь: вынесение текста приглашения в переменную (вместо вставки прямо в `input(...)`) делает вызов функции одной простой строкой и упрощает правку длинных приглашений.

### Использованные методы / концепции

- **`input(приглашение)`** с многострочным текстом.
- **Конкатенация строк** через `+=`.
- **f-строка** для вывода.
