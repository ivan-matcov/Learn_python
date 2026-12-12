# electric_car.py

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
        """Set the odometer reading to the given value."""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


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

This program demonstrates two big object-oriented concepts: **inheritance** and **composition**.

#### 1. Inheritance: `class ElectricCar(Car):`

`ElectricCar(Car)` declares that **`ElectricCar` inherits from `Car`** — i.e., `ElectricCar` automatically gets all of `Car`'s attributes and methods. We don't need to redefine `get_descriptive_name`, `read_odometer`, etc. — they're inherited.

- `Car` is called the **parent class** (or superclass).
- `ElectricCar` is the **child class** (or subclass).

Inside `ElectricCar.__init__`:

```python
super().__init__(make, model, year)
```

The **`super()` call** delegates to the parent class's `__init__`, which sets up `make`, `model`, `year`, and `odometer_reading`. Without `super()`, those attributes wouldn't get initialized, and any inherited method that uses them would fail.

#### 2. Composition: `self.battery = Battery()`

After `super()` runs, `ElectricCar` adds an attribute that is itself an **instance of another class** (`Battery`). This is **composition** — "an electric car *has a* battery." It's the standard alternative to making everything one giant class.

To use the battery's methods, we chain attribute access:

```python
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

This reads as: "Take `my_leaf`, find its `battery` attribute, call that battery's `describe_battery` method."

#### Inheritance vs composition — when to use which?

| Question | Use |
|---|---|
| "Is X a kind of Y?" | **Inheritance** (`class X(Y):`) |
| "Does X have a Y?" | **Composition** (`self.thing = Y(...)`) |

ElectricCar **is a** Car (inheritance) and **has a** Battery (composition). Both are correct here.

Output:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

A small note: using `range` as a local variable inside `get_range` shadows the built-in `range()` function. It works in this small case but is poor practice — better to use a different name like `miles` or `range_miles`.

### Methods / Concepts used

- **Inheritance** — `class Child(Parent):`.
- **`super().__init__(...)`** — call the parent's initializer.
- **Composition** — an instance attribute that is itself an object.
- **Attribute chaining** — `obj.thing.method()`.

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
        """Set the odometer reading to the given value."""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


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

Эта программа демонстрирует две большие концепции ООП: **наследование** и **композицию**.

#### 1. Наследование: `class ElectricCar(Car):`

`ElectricCar(Car)` объявляет, что **`ElectricCar` наследует от `Car`** — то есть `ElectricCar` автоматически получает все атрибуты и методы `Car`. Не нужно заново определять `get_descriptive_name`, `read_odometer` и т.п. — они унаследованы.

- `Car` называется **родительским классом** (суперкласс).
- `ElectricCar` — **дочерний класс** (подкласс).

Внутри `ElectricCar.__init__`:

```python
super().__init__(make, model, year)
```

Вызов **`super()`** передаёт управление `__init__` родителя, который настраивает `make`, `model`, `year`, `odometer_reading`. Без `super()` эти атрибуты не были бы инициализированы, и любой унаследованный метод, использующий их, упал бы с ошибкой.

#### 2. Композиция: `self.battery = Battery()`

После `super()` `ElectricCar` добавляет атрибут, который сам является **экземпляром другого класса** (`Battery`). Это **композиция** — «у электромобиля *есть* батарея». Стандартная альтернатива созданию одного огромного класса.

Чтобы использовать методы батареи, обращаемся через цепочку:

```python
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

Читается как: «Возьми `my_leaf`, найди его атрибут `battery`, вызови у этой батареи метод `describe_battery`».

#### Наследование vs композиция — когда что?

| Вопрос | Использовать |
|---|---|
| «X — это разновидность Y?» | **Наследование** (`class X(Y):`) |
| «У X есть Y?» | **Композиция** (`self.thing = Y(...)`) |

ElectricCar **является** Car (наследование) и **имеет** Battery (композиция). Оба здесь уместны.

Вывод:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

Небольшое замечание: использование `range` как локальной переменной внутри `get_range` затеняет встроенную функцию `range()`. В этом маленьком случае работает, но это плохая практика — лучше выбрать другое имя, например `miles` или `range_miles`.

### Использованные методы / концепции

- **Наследование** — `class Child(Parent):`.
- **`super().__init__(...)`** — вызов инициализатора родителя.
- **Композиция** — атрибут-экземпляр, сам являющийся объектом.
- **Цепочка обращений** — `obj.thing.method()`.
