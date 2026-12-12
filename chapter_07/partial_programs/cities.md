# cities.py (partial_programs)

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

Identical to the chapter's main `cities.py`. Demonstrates the **`while True:`** + **`break`** idiom — an "infinite" loop that exits only when something inside calls `break`.

- `while True:` — the condition is always true; we rely on `break` to exit.
- Inside the loop, when the user types `'quit'`, `break` exits the loop immediately. No further iterations run.

### Methods / Concepts used

- **`while True:`** + **`break`** pattern.
- **`input()`**, **f-string**, **`.title()`**.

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

Идентичен основному `cities.py` главы. Демонстрирует идиому **`while True:`** + **`break`** — «бесконечный» цикл, выход из которого осуществляется только через `break`.

- `while True:` — условие всегда истинно; на выход рассчитываем через `break`.
- Внутри цикла, когда пользователь вводит `'quit'`, `break` немедленно завершает цикл. Дальше ничего не выполняется.

### Использованные методы / концепции

- Шаблон **`while True:`** + **`break`**.
- **`input()`**, **f-строка**, **`.title()`**.
