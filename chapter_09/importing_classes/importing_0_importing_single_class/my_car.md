# my_car.py (importing_0_importing_single_class)

## Section 1: English explanation

### Code

```python
from car import Car


my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading = 23
my_new_car.read_odometer()
```

### Explanation

This file demonstrates **import style 0 for classes**: importing a single class from a module.

- **Line 1:** `from car import Car` — pulls just the `Car` class from `car.py`.
- **Lines 4–5:** Use `Car` as if it were defined locally.
- **Line 7:** `my_new_car.odometer_reading = 23` — directly setting an attribute from outside the class. This works because Python attributes aren't private by default.

The clean separation between **module** (`car.py`) and **client** (`my_car.py`) is the foundation of all real-world Python programs — every project worth its salt splits its code across multiple files this way.

Output:

```
2024 Audi A4
This car has 23 miles on it.
```

### Methods / Concepts used

- **`from module import ClassName`**.
- **Direct attribute assignment** from outside the class.

---

## Раздел 2: Русский перевод

### Код

```python
from car import Car


my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())

my_new_car.odometer_reading = 23
my_new_car.read_odometer()
```

### Объяснение

Этот файл демонстрирует **стиль импорта 0 для классов**: импорт одного класса из модуля.

- **Строка 1:** `from car import Car` — берёт только класс `Car` из `car.py`.
- **Строки 4–5:** Используем `Car`, как если бы он был определён локально.
- **Строка 7:** `my_new_car.odometer_reading = 23` — прямое присвоение атрибута извне класса. Работает, потому что атрибуты в Python по умолчанию не приватные.

Чистое разделение между **модулем** (`car.py`) и **клиентом** (`my_car.py`) — основа всех реальных Python-программ: любой серьёзный проект разбивает код по нескольким файлам именно так.

Вывод:

```
2024 Audi A4
This car has 23 miles on it.
```

### Использованные методы / концепции

- **`from модуль import ИмяКласса`**.
- **Прямое присвоение атрибута** извне класса.
