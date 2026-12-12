# electric_car.py (importing_4_importing_module_into_module)

## Section 1: English explanation

### Code

```python
"""A set of classes that can be used to represent electric cars."""

from car import Car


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
    """Models aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()
```

### Explanation

This file demonstrates **importing one module *inside* another module** — a common pattern in larger codebases.

- **Line 3:** `from car import Car` — `electric_car.py` imports `Car` so that `class ElectricCar(Car):` can inherit from it.
- The file defines two new classes: `Battery` and `ElectricCar`. `ElectricCar` uses `Car` (parent) and `Battery` (composition).

**Why split this way?**

This is a textbook example of **separation of concerns**:
- `car.py` knows only about generic cars.
- `electric_car.py` knows about electric cars and batteries.
- Anyone using a regular car only needs `car.py`. Anyone using an electric car pulls in both, automatically through `electric_car.py`'s import.

This kind of layered import structure is what real Python projects look like once they grow past one file.

### Methods / Concepts used

- **Module-to-module import** (`from car import Car`).
- **Inheritance across files**.
- **Layered project structure**.

---

## Раздел 2: Русский перевод

### Код

```python
"""A set of classes that can be used to represent electric cars."""

from car import Car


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
    """Models aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()
```

### Объяснение

Этот файл демонстрирует **импорт одного модуля *внутрь* другого модуля** — частый шаблон в крупных проектах.

- **Строка 3:** `from car import Car` — `electric_car.py` импортирует `Car`, чтобы `class ElectricCar(Car):` мог от него наследоваться.
- Файл определяет два новых класса: `Battery` и `ElectricCar`. `ElectricCar` использует `Car` (родитель) и `Battery` (композиция).

**Зачем такое разделение?**

Это учебный пример **разделения ответственности**:
- `car.py` знает только об обычных машинах.
- `electric_car.py` знает об электромобилях и батареях.
- Тем, кто использует обычную машину, нужен только `car.py`. Тем, кто использует электромобиль, через импорт в `electric_car.py` автоматически приходят оба.

Такая многослойная структура импортов — то, как выглядят реальные Python-проекты, когда вырастают за один файл.

### Использованные методы / концепции

- **Импорт между модулями** (`from car import Car`).
- **Наследование между файлами**.
- **Многослойная структура проекта**.
