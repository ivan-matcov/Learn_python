# greet_users.py (partial_programs)

## Section 1: English explanation

### Code

```python
def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        msg = f"Hello, {name.title()}!"
        print(msg)

usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)
```

### Explanation

This program demonstrates passing a **list as a single argument** to a function.

- **Line 1:** `greet_users(names)` — the function takes one parameter, `names`, expected to be a list.
- **Lines 3–5:** Loop over the list and greet each user with title-case capitalization.
- **Lines 7–8:** Build a list of usernames and pass it to the function.

A function-with-list-parameter is a clean way to encapsulate "do something for every item in this collection" without exposing the loop in the calling code.

Output:

```
Hello, Hannah!
Hello, Ty!
Hello, Margot!
```

### Methods / Concepts used

- **Function** taking a **list parameter**.
- **`for` loop** inside the function.
- **f-string** + **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        msg = f"Hello, {name.title()}!"
        print(msg)

usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)
```

### Объяснение

Эта программа демонстрирует передачу **списка как одного аргумента** в функцию.

- **Строка 1:** `greet_users(names)` — функция принимает один параметр `names`, ожидаемо являющийся списком.
- **Строки 3–5:** Цикл по списку, приветствие каждого пользователя в title-case.
- **Строки 7–8:** Создаём список имён и передаём его функции.

Функция со списком-параметром — чистый способ инкапсулировать «сделай что-то для каждого элемента коллекции», не раскрывая цикл в вызывающем коде.

Вывод:

```
Hello, Hannah!
Hello, Ty!
Hello, Margot!
```

### Использованные методы / концепции

- **Функция** со **списочным параметром**.
- **Цикл `for`** внутри функции.
- **f-строка** + **`.title()`**.
