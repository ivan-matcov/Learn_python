# dog.py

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

This is your **first class**. It introduces the four key building blocks of object-oriented Python: **class definition**, **`__init__` method**, **attributes**, and **methods**.

- **Line 1:** `class Dog:` defines a new **class** (a "blueprint" for creating objects). By convention, class names use **CapitalCase** (also called PascalCase) — `Dog`, `ElectricCar` — to distinguish them from regular variables and functions.
- **Line 2:** A **docstring** describing the class.
- **Lines 4–7:** `def __init__(self, name, age):` is a special method called the **initializer** (or constructor). Python calls it automatically every time you create a new instance.
  - **`self`** is the first parameter of every method. It refers to the specific instance being acted on. You don't pass `self` explicitly — Python provides it.
  - `self.name = name` and `self.age = age` create **instance attributes** — pieces of data attached to this specific dog.
- **Lines 9–11:** `def sit(self):` is a **method** — a function that lives inside a class. Inside the body, `self.name` reads the instance's attribute.
- **Lines 13–15:** `roll_over` works the same way.
- **Lines 18–19:** `Dog('Willie', 6)` **creates two instances** of the class. Notice the call looks like a function call. Python:
  1. Creates a new empty `Dog` object.
  2. Calls `__init__` on it with the arguments.
  3. Returns the populated object.
- **Lines 21–27:** Access attributes with **dot notation** (`my_dog.name`) and call methods with parentheses (`my_dog.sit()`).

Each instance is **independent** — `my_dog` and `your_dog` have their own `name` and `age` attributes. Calling `my_dog.sit()` only affects Willie; `your_dog.sit()` only affects Lucy.

Output:

```
My dog's name is Willie.
My dog is 6 years old.
Willie is now sitting.

Your dog's name is Lucy.
Your dog is 3 years old.
Lucy is now sitting.
```

### Methods / Concepts used

- **`class`** definition with **CapitalCase** name.
- **`__init__`** initializer / constructor.
- **`self`** — reference to the current instance.
- **Instance attributes** (`self.name = ...`).
- **Methods** (functions inside a class).
- **Creating instances** by calling the class.
- **Dot notation** for attribute access and method calls.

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

Это ваш **первый класс**. Он знакомит с четырьмя ключевыми кирпичиками объектно-ориентированного Python: **определение класса**, **метод `__init__`**, **атрибуты** и **методы**.

- **Строка 1:** `class Dog:` определяет новый **класс** («чертёж» для создания объектов). По соглашению имена классов пишутся в **CapitalCase** (PascalCase) — `Dog`, `ElectricCar` — чтобы отличать их от обычных переменных и функций.
- **Строка 2:** **Docstring** с описанием класса.
- **Строки 4–7:** `def __init__(self, name, age):` — особый метод-**инициализатор** (или конструктор). Python вызывает его автоматически каждый раз при создании нового экземпляра.
  - **`self`** — первый параметр каждого метода. Ссылается на конкретный экземпляр, над которым выполняется операция. Самостоятельно `self` не передаётся — это делает Python.
  - `self.name = name` и `self.age = age` создают **атрибуты экземпляра** — данные, привязанные к конкретной собаке.
- **Строки 9–11:** `def sit(self):` — **метод**, функция, живущая внутри класса. В теле `self.name` читает атрибут экземпляра.
- **Строки 13–15:** `roll_over` работает аналогично.
- **Строки 18–19:** `Dog('Willie', 6)` **создаёт два экземпляра** класса. Вызов выглядит как вызов функции. Python:
  1. Создаёт новый пустой объект `Dog`.
  2. Вызывает `__init__` на нём с переданными аргументами.
  3. Возвращает заполненный объект.
- **Строки 21–27:** Доступ к атрибутам через **точечную нотацию** (`my_dog.name`) и вызов методов со скобками (`my_dog.sit()`).

Каждый экземпляр **независим**: у `my_dog` и `your_dog` свои собственные атрибуты `name` и `age`. Вызов `my_dog.sit()` влияет только на Willie; `your_dog.sit()` — только на Lucy.

Вывод:

```
My dog's name is Willie.
My dog is 6 years old.
Willie is now sitting.

Your dog's name is Lucy.
Your dog is 3 years old.
Lucy is now sitting.
```

### Использованные методы / концепции

- Определение **`class`** с именем в **CapitalCase**.
- Инициализатор / конструктор **`__init__`**.
- **`self`** — ссылка на текущий экземпляр.
- **Атрибуты экземпляра** (`self.name = ...`).
- **Методы** (функции внутри класса).
- **Создание экземпляров** вызовом класса.
- **Точечная нотация** для доступа к атрибутам и вызова методов.
