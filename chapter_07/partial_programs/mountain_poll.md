# mountain_poll.py (partial_programs)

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

Identical to the chapter's main `mountain_poll.py`. Builds an interactive polling tool: a `while` loop collects name/response pairs into a dictionary, then a `for` loop prints the results.

- `responses[name] = response` adds (or updates) a key in the dictionary.
- The `polling_active` flag controls when to stop.
- After the loop, `.items()` walks the collected pairs.

### Methods / Concepts used

- **`while`** with **flag**.
- **Building a dictionary incrementally**.
- **`.items()`** for iteration.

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

Идентичен основному `mountain_poll.py` главы. Строит интерактивный опрос: цикл `while` собирает пары имя/ответ в словарь, затем цикл `for` выводит результаты.

- `responses[name] = response` добавляет (или обновляет) ключ в словаре.
- Флаг `polling_active` управляет остановкой.
- После цикла `.items()` проходит по собранным парам.

### Использованные методы / концепции

- **`while`** с **флагом**.
- **Постепенное построение словаря**.
- **`.items()`** для итерации.
