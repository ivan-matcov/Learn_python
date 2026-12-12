# printing_models.py

## Section 1: English explanation

### Code

```python
def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design, until none are left.
    Move each design to completed_models after printing.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)

def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)
```

### Explanation

This program demonstrates **breaking a problem into multiple small functions** and shows that **lists are passed by reference** (functions can modify the caller's list).

- **`print_models`** takes two list parameters and:
  - Pops items from `unprinted_designs` until empty.
  - Appends each popped item to `completed_models`.
- **`show_completed_models`** loops over the list and prints each item.

After both calls finish, the original `unprinted_designs` list is **empty** (because the function modified it in place), and `completed_models` contains all three items. This is because Python passes a **reference** to the list, not a copy. The function and the caller share the same list object.

Output:

```
Printing model: dodecahedron
Printing model: robot pendant
Printing model: phone case

The following models have been printed:
dodecahedron
robot pendant
phone case
```

Defensive style: if you didn't want the function to modify the original, you'd pass a **copy** using a slice:

```python
print_models(unprinted_designs[:], completed_models)
```

Now the function works on a copy, leaving `unprinted_designs` intact for further use.

### Methods / Concepts used

- **Multiple functions**, each with one clear responsibility.
- **Multi-line docstrings** (triple-quoted strings spanning lines).
- **Mutable arguments** — lists are modified in place by called functions.

---

## Раздел 2: Русский перевод

### Код

```python
def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design, until none are left.
    Move each design to completed_models after printing.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)

def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)
```

### Объяснение

Эта программа демонстрирует **разбиение задачи на несколько небольших функций** и показывает, что **списки передаются по ссылке** (функция может изменить список вызывающего).

- **`print_models`** принимает два списка и:
  - Извлекает элементы из `unprinted_designs` через `.pop()`, пока не опустеет.
  - Добавляет каждый извлечённый элемент в `completed_models`.
- **`show_completed_models`** проходит по списку и выводит каждый элемент.

После обоих вызовов исходный `unprinted_designs` **пуст** (функция изменила его на месте), а `completed_models` содержит все три элемента. Так получилось потому, что Python передаёт **ссылку** на список, а не копию. Функция и вызывающий код работают с одним и тем же объектом-списком.

Вывод:

```
Printing model: dodecahedron
Printing model: robot pendant
Printing model: phone case

The following models have been printed:
dodecahedron
robot pendant
phone case
```

Защитный стиль: если не хотите, чтобы функция изменяла оригинал, передайте **копию** через срез:

```python
print_models(unprinted_designs[:], completed_models)
```

Теперь функция работает с копией, а исходный `unprinted_designs` остаётся для дальнейшего использования.

### Использованные методы / концепции

- **Несколько функций**, каждая с одной чёткой обязанностью.
- **Многострочные docstring** (тройные кавычки на несколько строк).
- **Изменяемые аргументы** — функция изменяет список на месте.
