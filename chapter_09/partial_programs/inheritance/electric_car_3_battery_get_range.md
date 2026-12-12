# electric_car_3_battery_get_range.py

## Section 1: English explanation

### Code

```python
class Car:
    """A simple attempt to represent a car."""
    # ... (same as chapter's car.py)


class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=40):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go about {range} miles on a full charge.")


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

### Explanation

Final step of the book's `inheritance` series — identical to the chapter's main `electric_car.py`. It brings together:

- **Inheritance** — `class ElectricCar(Car):` reuses everything in `Car`.
- **`super().__init__(...)`** — initializes the parent's attributes.
- **Composition** — `self.battery = Battery()` plugs a `Battery` instance into each `ElectricCar`.
- **Attribute chaining** — `my_leaf.battery.get_range()`.

Output:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

### Methods / Concepts used

- **Inheritance**, **`super()`**, **composition**, attribute chaining.

---

## Раздел 2: Русский перевод

### Код

```python
class Car:
    """A simple attempt to represent a car."""
    # ... (как в car.py главы)


class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=40):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go about {range} miles on a full charge.")


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

### Объяснение

Финальный шаг книжной серии `inheritance` — идентичен основному `electric_car.py` главы. Объединяет:

- **Наследование** — `class ElectricCar(Car):` переиспользует всё из `Car`.
- **`super().__init__(...)`** — инициализирует атрибуты родителя.
- **Композиция** — `self.battery = Battery()` встраивает экземпляр `Battery` в каждый `ElectricCar`.
- **Цепочка обращений** — `my_leaf.battery.get_range()`.

Вывод:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

### Использованные методы / концепции

- **Наследование**, **`super()`**, **композиция**, цепочка обращений.
