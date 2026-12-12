# division_calculator_3_else_block.py

## Section 1: English explanation

### Code

```python
print("Give me two numbers, and I'll divide them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number == 'q':
        break
    second_number = input("Second number: ")
    if second_number == 'q':
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You can't divide by 0!")
    else:
        print(answer)
```

### Explanation

Final step of the book's `division_calculator` series — identical to `exceptions/division_calculator.py`. Demonstrates **`try`/`except`/`else`** to handle `ZeroDivisionError` cleanly — the success path lives in the `else` block.

### Methods / Concepts used

- **`try`/`except`/`else`** with **`ZeroDivisionError`**.
- **`while True:` + `break`**.
- **`int()`** conversion.

---

## Раздел 2: Русский перевод

### Код

```python
print("Give me two numbers, and I'll divide them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number == 'q':
        break
    second_number = input("Second number: ")
    if second_number == 'q':
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You can't divide by 0!")
    else:
        print(answer)
```

### Объяснение

Финальный шаг книжной серии `division_calculator` — идентичен `exceptions/division_calculator.py`. Демонстрирует **`try`/`except`/`else`** для аккуратной обработки `ZeroDivisionError`: успешный путь живёт в блоке `else`.

### Использованные методы / концепции

- **`try`/`except`/`else`** с **`ZeroDivisionError`**.
- **`while True:` + `break`**.
- Преобразование **`int()`**.
