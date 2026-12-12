# printing_models_1_two_functions.py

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

Final step of the book's `printing_models` series — identical to the chapter's main `printing_models.py`. Demonstrates **splitting work into two functions**, each with one clear responsibility.

- `print_models` mutates two lists in place — popping from one and appending to the other.
- `show_completed_models` just prints; it doesn't change the list.

### Methods / Concepts used

- Multiple functions with clear single purposes.
- **Mutable list arguments** modified in place.
- Multi-line **docstrings**.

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

Финальный шаг книжной серии `printing_models` — идентичен основному `printing_models.py` главы. Демонстрирует **разделение работы между двумя функциями**, у каждой одна чёткая обязанность.

- `print_models` изменяет два списка на месте — извлекает из одного и добавляет во второй.
- `show_completed_models` только выводит; не меняет список.

### Использованные методы / концепции

- Несколько функций с чёткой единой целью.
- **Изменяемые списки-аргументы** меняются на месте.
- Многострочные **docstring**.
