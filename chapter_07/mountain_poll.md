# mountain_poll.py

## Section 1: English explanation

### Code

```python
responses = {}
# Set a flag to indicate that polling is active.
polling_active = True

while polling_active:
    # Prompt for the person's name and response.
    name = input("\nWhat is your name? ")
    response = input("Which mountain would you like to climb someday? ")

    # Store the response in the dictionary.
    responses[name] = response

    # Find out if anyone else is going to take the poll.
    repeat = input("Would you like to let another person respond? (yes/ no) ")
    if repeat == 'no':
        polling_active = False

# Polling is complete. Show the results.
print("\n--- Poll Results ---")
for name, response in responses.items():
    print(f"{name} would like to climb {response}.")
```

### Explanation

This program builds an interactive **polling tool** — collecting name/response pairs into a dictionary using a `while` loop, then displaying a summary.

- **Line 1:** Start with an empty dictionary `responses = {}`.
- **Line 3:** Flag `polling_active = True` controls the loop.
- **Lines 5–16:** The polling loop:
  - Read the person's name and their answer.
  - **Line 11:** `responses[name] = response` — assigning to a key in a dictionary either **adds** a new key/value pair (if the key isn't there yet) or **updates** the existing one. So if two people give the same name, the second answer overwrites the first.
  - Ask whether to continue. If the user types `'no'`, set the flag to `False`, ending the loop on the next iteration check.
- **Lines 19–21:** After the loop, print a header and iterate over all stored responses with `.items()`, printing each in a formatted line.

Two design points worth noting:
1. The dictionary is built **incrementally** as the loop runs.
2. The loop body has **two responsibilities** — collecting data and deciding whether to continue. That's a common shape for interactive console tools.

Example session:

```

What is your name? Eric
Which mountain would you like to climb someday? Denali
Would you like to let another person respond? (yes/ no) yes

What is your name? Lynn
Which mountain would you like to climb someday? Devil's Tower
Would you like to let another person respond? (yes/ no) no

--- Poll Results ---
Eric would like to climb Denali.
Lynn would like to climb Devil's Tower.
```

### Methods / Concepts used

- **`while` loop** with **flag** pattern.
- **Dictionary built incrementally** via `responses[key] = value`.
- **`.items()`** to iterate the final dict.
- **`input()`** for user interaction.

---

## Раздел 2: Русский перевод

### Код

```python
responses = {}
# Set a flag to indicate that polling is active.
polling_active = True

while polling_active:
    # Prompt for the person's name and response.
    name = input("\nWhat is your name? ")
    response = input("Which mountain would you like to climb someday? ")

    # Store the response in the dictionary.
    responses[name] = response

    # Find out if anyone else is going to take the poll.
    repeat = input("Would you like to let another person respond? (yes/ no) ")
    if repeat == 'no':
        polling_active = False

# Polling is complete. Show the results.
print("\n--- Poll Results ---")
for name, response in responses.items():
    print(f"{name} would like to climb {response}.")
```

### Объяснение

Эта программа строит интерактивный **инструмент опроса** — собирает пары имя/ответ в словарь через цикл `while`, затем выводит сводку.

- **Строка 1:** Начинаем с пустого словаря `responses = {}`.
- **Строка 3:** Флаг `polling_active = True` управляет циклом.
- **Строки 5–16:** Цикл опроса:
  - Считываем имя и ответ.
  - **Строка 11:** `responses[name] = response` — присваивание по ключу в словаре либо **добавляет** новую пару (если ключа ещё нет), либо **обновляет** существующую. Значит, если двое назовут одно имя, второй ответ перезапишет первый.
  - Спрашиваем, продолжать ли. Если введено `'no'`, ставим флаг `False`, и цикл завершится на следующей проверке.
- **Строки 19–21:** После цикла выводим заголовок и перебираем все сохранённые ответы через `.items()`, печатая каждый отформатированной строкой.

Два момента, заслуживающих внимания:
1. Словарь формируется **постепенно** по ходу цикла.
2. Тело цикла имеет **две обязанности** — собирать данные и решать, продолжать ли. Это типичный «облик» интерактивных консольных утилит.

Пример сессии:

```

What is your name? Eric
Which mountain would you like to climb someday? Denali
Would you like to let another person respond? (yes/ no) yes

What is your name? Lynn
Which mountain would you like to climb someday? Devil's Tower
Would you like to let another person respond? (yes/ no) no

--- Poll Results ---
Eric would like to climb Denali.
Lynn would like to climb Devil's Tower.
```

### Использованные методы / концепции

- Цикл **`while`** с шаблоном **флаг**.
- **Постепенное построение словаря** через `responses[key] = value`.
- **`.items()`** для перебора итогового словаря.
- **`input()`** для взаимодействия с пользователем.
