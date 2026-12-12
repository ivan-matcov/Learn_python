# greeter_1_longer_prompt.py

## Section 1: English explanation

### Code

```python
prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"\nHello, {name}!")
```

### Explanation

Final step of the book's `greeter` series — identical to the chapter's main `greeter.py`. Builds a multi-line prompt by string concatenation (`+=`), then uses it with `input()`.

- The `\n` between the two parts of the prompt puts the question on its own line.
- `input(prompt)` displays the prompt and waits for the user's reply.

### Methods / Concepts used

- **`input()`** with a multi-line prompt.
- **`+=`** for string concatenation.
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

Финальный шаг книжной серии `greeter` — идентичен основному `greeter.py` главы. Собирает многострочное приглашение через конкатенацию (`+=`), затем использует его в `input()`.

- `\n` между двумя частями приглашения помещает вопрос на отдельную строку.
- `input(prompt)` показывает приглашение и ждёт ввод.

### Использованные методы / концепции

- **`input()`** с многострочным приглашением.
- **`+=`** для конкатенации строк.
- **f-строка** для вывода.
