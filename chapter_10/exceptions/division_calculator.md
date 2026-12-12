# division_calculator.py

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

An interactive division calculator that uses **`try`/`except`/`else`** to handle the famous `ZeroDivisionError` without crashing.

- A `while True:` loop keeps the calculator running.
- Each prompt has a `'q'` escape that breaks out of the loop.
- The risky part is `int(first_number) / int(second_number)`. There are actually two potential exceptions here:
  - `ValueError` — if the input isn't a valid integer (`int("hello")` fails).
  - `ZeroDivisionError` — if the second number is `0`.
- This program only catches **`ZeroDivisionError`**. A `ValueError` would still crash the program. A more robust version would catch both.

Example session:

```
Give me two numbers, and I'll divide them.
Enter 'q' to quit.

First number: 5
Second number: 0
You can't divide by 0!

First number: 10
Second number: 2
5.0
```

#### Catching multiple exceptions

You can list several in one tuple:

```python
except (ZeroDivisionError, ValueError):
    print("Invalid input!")
```

Or have separate handlers:

```python
except ZeroDivisionError:
    print("You can't divide by 0!")
except ValueError:
    print("Please enter integers only.")
```

### Methods / Concepts used

- **`try`/`except`/`else`** with **`ZeroDivisionError`**.
- **`while True:` + `break`** loop.
- **`int()`** type conversion.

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

Интерактивный калькулятор деления, использующий **`try`/`except`/`else`** для обработки знаменитого `ZeroDivisionError` без падения программы.

- Цикл `while True:` поддерживает работу калькулятора.
- На каждом запросе есть «выход» по `'q'`, который выходит из цикла.
- Опасная часть — `int(first_number) / int(second_number)`. Здесь возможны два исключения:
  - `ValueError` — если ввод не целое число (`int("hello")` упадёт).
  - `ZeroDivisionError` — если второе число `0`.
- Эта программа ловит только **`ZeroDivisionError`**. `ValueError` всё равно уронит программу. Более защищённая версия ловила бы оба.

Пример сессии:

```
Give me two numbers, and I'll divide them.
Enter 'q' to quit.

First number: 5
Second number: 0
You can't divide by 0!

First number: 10
Second number: 2
5.0
```

#### Перехват нескольких исключений

Можно перечислить через кортеж:

```python
except (ZeroDivisionError, ValueError):
    print("Invalid input!")
```

Или сделать отдельные обработчики:

```python
except ZeroDivisionError:
    print("You can't divide by 0!")
except ValueError:
    print("Please enter integers only.")
```

### Использованные методы / концепции

- **`try`/`except`/`else`** с **`ZeroDivisionError`**.
- **`while True:` + `break`** цикл.
- **`int()`** — преобразование типа.
