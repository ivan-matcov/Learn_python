# dog_2_multiple_instances.py

## Section 1: English explanation

### Code

```python
class Dog:
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """Simulate rolling over in response to a command."""
        print(f"{self.name} rolled over!")


my_dog = Dog('Willie', 6)
your_dog = Dog('Lucy', 3)

print(f"My dog's name is {my_dog.name}.")
print(f"My dog is {my_dog.age} years old.")
my_dog.sit()

print(f"\nYour dog's name is {your_dog.name}.")
print(f"Your dog is {your_dog.age} years old.")
your_dog.sit()
```

### Explanation

Final step of the book's `dog` series — identical to the chapter's main `dog.py`. Demonstrates that you can create **multiple independent instances** from the same class.

- `my_dog` and `your_dog` are **two separate `Dog` objects**, each with its own `name` and `age`.
- Method calls on one instance do not affect the other — `my_dog.sit()` only prints Willie's name.

### Methods / Concepts used

- **Multiple instances** from one class.
- **Independent instance attributes**.

---

## Раздел 2: Русский перевод

### Код

```python
class Dog:
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """Simulate rolling over in response to a command."""
        print(f"{self.name} rolled over!")


my_dog = Dog('Willie', 6)
your_dog = Dog('Lucy', 3)

print(f"My dog's name is {my_dog.name}.")
print(f"My dog is {my_dog.age} years old.")
my_dog.sit()

print(f"\nYour dog's name is {your_dog.name}.")
print(f"Your dog is {your_dog.age} years old.")
your_dog.sit()
```

### Объяснение

Финальный шаг книжной серии `dog` — идентичен основному `dog.py` главы. Демонстрирует, что из одного класса можно создавать **несколько независимых экземпляров**.

- `my_dog` и `your_dog` — **два отдельных объекта `Dog`**, у каждого свои `name` и `age`.
- Вызов метода у одного экземпляра не влияет на другого — `my_dog.sit()` выводит только имя Willie.

### Использованные методы / концепции

- **Несколько экземпляров** одного класса.
- **Независимые атрибуты экземпляра**.
