# car_5_incrementing_attribute.py

## Section 1: English explanation

### Code

```python
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


my_used_car = Car('subaru', 'outback', 2019)
print(my_used_car.get_descriptive_name())

my_used_car.update_odometer(23_500)
my_used_car.read_odometer()

my_used_car.increment_odometer(100)
my_used_car.read_odometer()
```

### Explanation

Final step of the book's "working with classes & instances" series — identical to the chapter's main `car.py`. Demonstrates **multiple methods**, including a **mutator with validation** (`update_odometer`) and an **incrementing method** (`increment_odometer`).

Output:

```
2019 Subaru Outback
This car has 23500 miles on it.
This car has 23600 miles on it.
```

### Methods / Concepts used

- Class with multiple methods, default attribute, and validation.
- Numeric literal with underscore (`23_500`).

---

## Раздел 2: Русский перевод

### Код

```python
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


my_used_car = Car('subaru', 'outback', 2019)
print(my_used_car.get_descriptive_name())

my_used_car.update_odometer(23_500)
my_used_car.read_odometer()

my_used_car.increment_odometer(100)
my_used_car.read_odometer()
```

### Объяснение

Финальный шаг книжной серии «работа с классами и экземплярами» — идентичен основному `car.py` главы. Демонстрирует **несколько методов**, включая **мутатор с валидацией** (`update_odometer`) и **метод-инкрементатор** (`increment_odometer`).

Вывод:

```
2019 Subaru Outback
This car has 23500 miles on it.
This car has 23600 miles on it.
```

### Использованные методы / концепции

- Класс с несколькими методами, атрибутом по умолчанию и валидацией.
- Числовой литерал с подчёркиванием (`23_500`).
