# pets_4_default_values.py

## Section 1: English explanation

### Code

```python
def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
```

### Explanation

Final step of the book's `pets` series — identical to the chapter's main `pets.py`. Demonstrates **default parameter values** with a **keyword argument** call.

- `animal_type='dog'` provides a default; if not passed, the function treats the pet as a dog.
- Calling with `pet_name='willie'` (a keyword argument) is self-documenting.

### Methods / Concepts used

- **Default parameter values**.
- **Keyword arguments** in function calls.

---

## Раздел 2: Русский перевод

### Код

```python
def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(pet_name='willie')
```

### Объяснение

Финальный шаг книжной серии `pets` — идентичен основному `pets.py` главы. Демонстрирует **значения параметров по умолчанию** с вызовом через **именованный аргумент**.

- `animal_type='dog'` задаёт значение по умолчанию; если не передано, функция считает питомца собакой.
- Вызов с `pet_name='willie'` (именованный аргумент) самодокументирующий.

### Использованные методы / концепции

- **Значения параметров по умолчанию**.
- **Именованные аргументы** в вызовах функций.
