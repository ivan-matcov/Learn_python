# car.py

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

This program builds a more substantial class than `Dog`, with **multiple methods**, a **default attribute**, **methods that take arguments**, and a **method that includes validation**.

- **`__init__`** takes three constructor arguments and stores them as attributes. It also sets `self.odometer_reading = 0` — a **default attribute** that doesn't depend on user input. New cars start with 0 miles.
- **`get_descriptive_name`** is a method that **returns** a value (formatted name string). It doesn't print directly — that lets the caller decide what to do with the value.
- **`read_odometer`** prints the current mileage.
- **`update_odometer(mileage)`** takes an argument and includes a guard: it refuses to lower the reading. This is a small validation pattern — methods often enforce rules about how attributes can change.
- **`increment_odometer(miles)`** adds to the existing reading using `+=`.

Two pythonic touches in the script section:
- `Car('subaru', 'outback', 2019)` — class instantiation looks just like a function call.
- `23_500` — Python lets you put **underscores in numeric literals** for readability. It's the same as `23500`.

Output:

```
2019 Subaru Outback
This car has 23500 miles on it.
This car has 23600 miles on it.
```

### Important class patterns shown here

| Pattern | Example | Why |
|---|---|---|
| Default attribute | `self.odometer_reading = 0` | New instances start with sensible values without forcing the user to provide them. |
| Method returning vs printing | `get_descriptive_name` returns; `read_odometer` prints | Returning is more flexible — caller can print, save, or transform the value. |
| Validation in mutators | `update_odometer` rejects rollbacks | Methods can protect attribute integrity. |
| `+=` on an attribute | `self.odometer_reading += miles` | Works exactly like on regular variables. |

### Methods / Concepts used

- **Class** with multiple methods.
- **Default attribute** (initialized in `__init__` independently of arguments).
- **Method validation** (`if mileage >= self.odometer_reading:`).
- **Numeric literals with underscores** (`23_500`).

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

Эта программа строит более серьёзный класс, чем `Dog`: **несколько методов**, **атрибут по умолчанию**, **методы с аргументами** и **метод с валидацией**.

- **`__init__`** принимает три аргумента конструктора и сохраняет их как атрибуты. Также устанавливает `self.odometer_reading = 0` — **атрибут по умолчанию**, не зависящий от пользовательского ввода. Новые машины начинают с пробега 0.
- **`get_descriptive_name`** — метод, **возвращающий** значение (отформатированное название). Не выводит сам — выбор предоставлен вызывающему.
- **`read_odometer`** выводит текущий пробег.
- **`update_odometer(mileage)`** принимает аргумент и содержит проверку: отказывается уменьшать показание. Это простой шаблон валидации — методы часто следят за тем, как могут меняться атрибуты.
- **`increment_odometer(miles)`** прибавляет к показанию через `+=`.

Два «питоничных» момента в блоке использования:
- `Car('subaru', 'outback', 2019)` — создание экземпляра выглядит как вызов функции.
- `23_500` — Python разрешает **подчёркивания в числовых литералах** для читаемости. То же, что `23500`.

Вывод:

```
2019 Subaru Outback
This car has 23500 miles on it.
This car has 23600 miles on it.
```

### Важные шаблоны классов, показанные здесь

| Шаблон | Пример | Зачем |
|---|---|---|
| Атрибут по умолчанию | `self.odometer_reading = 0` | Новые экземпляры начинают с разумных значений без необходимости указывать их. |
| Возврат vs вывод | `get_descriptive_name` возвращает; `read_odometer` печатает | Возврат гибче — вызывающий может вывести, сохранить или преобразовать значение. |
| Валидация в сеттерах | `update_odometer` отвергает откат | Методы могут защищать целостность атрибутов. |
| `+=` для атрибута | `self.odometer_reading += miles` | Работает так же, как с обычными переменными. |

### Использованные методы / концепции

- **Класс** с несколькими методами.
- **Атрибут по умолчанию** (инициализирован в `__init__` независимо от аргументов).
- **Валидация в методе** (`if mileage >= self.odometer_reading:`).
- **Числовые литералы с подчёркиванием** (`23_500`).
