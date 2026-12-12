# names.py

## Section 1: English explanation

### Code

```python
from name_function import get_formatted_name


print("Enter 'q' at any time to quit.")
while True:
    first = input("\nPlease give me a first name: ")
    if first == 'q':
        break
    last = input("Please give me a last name: ")
    if last == 'q':
        break
        
    formatted_name = get_formatted_name(first, last)
    print(f"\tNeatly formatted name: {formatted_name}.")
```

### Explanation

This is an **interactive driver** that exercises `get_formatted_name` manually. It demonstrates *one way* a programmer might "test" a function before learning automated testing — by typing inputs and visually inspecting outputs.

- `from name_function import get_formatted_name` — import the function from the sibling module.
- `while True:` — loop forever; each iteration reads a first and last name.
- Either prompt accepts `'q'` to break out.
- The formatted result is printed indented with `\t` (tab).

#### Why this is a *bad* way to test

- Slow — you must run it and type for every check.
- Easy to forget edge cases (e.g. middle names).
- No record of what was tested or what passed.

The next file, `test_name_function.py`, replaces this manual loop with **automated tests** using **pytest**.

Example session:

```
Enter 'q' at any time to quit.

Please give me a first name: janis
Please give me a last name: joplin
	Neatly formatted name: Janis Joplin.

Please give me a first name: q
```

### Methods / Concepts used

- **`from module import name`** import.
- **`while True:` + `break`** loop.
- **`input()`**, **`print()`**, **f-strings** with `\t`.

---

## Раздел 2: Русский перевод

### Код

```python
from name_function import get_formatted_name


print("Enter 'q' at any time to quit.")
while True:
    first = input("\nPlease give me a first name: ")
    if first == 'q':
        break
    last = input("Please give me a last name: ")
    if last == 'q':
        break
        
    formatted_name = get_formatted_name(first, last)
    print(f"\tNeatly formatted name: {formatted_name}.")
```

### Объяснение

Это **интерактивный драйвер**, вручную проверяющий `get_formatted_name`. Демонстрирует *один из способов*, как программист может «тестировать» функцию до знакомства с автоматическим тестированием — вводить данные и глазами проверять вывод.

- `from name_function import get_formatted_name` — импорт функции из соседнего модуля.
- `while True:` — бесконечный цикл; каждая итерация читает имя и фамилию.
- На каждом запросе можно ввести `'q'`, чтобы выйти.
- Отформатированный результат выводится с отступом `\t` (табуляция).

#### Почему это *плохой* способ тестирования

- Медленно — нужно запускать и печатать для каждой проверки.
- Легко забыть краевые случаи (например, отчество).
- Нет записи того, что проверили и что прошло.

Следующий файл, `test_name_function.py`, заменяет этот ручной цикл на **автоматические тесты** с помощью **pytest**.

Пример сессии:

```
Enter 'q' at any time to quit.

Please give me a first name: janis
Please give me a last name: joplin
	Neatly formatted name: Janis Joplin.

Please give me a first name: q
```

### Использованные методы / концепции

- Импорт **`from module import name`**.
- Цикл **`while True:` + `break`**.
- **`input()`**, **`print()`**, **f-строки** с `\t`.
