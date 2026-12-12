# my_cars.py (importing_2_importing_multiple_classes_from_a_module)

## Section 1: English explanation

### Code

```python
from car import Car, ElectricCar


my_mustang = Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Explanation

This file demonstrates importing **multiple classes** from a single module on one line, separated by commas.

```python
from car import Car, ElectricCar
```

This is identical to:

```python
from car import Car
from car import ElectricCar
```

Just shorter. Both `Car` and `ElectricCar` become directly usable in this file.

Output:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Methods / Concepts used

- **Multi-name `from ... import`** on one line.

---

## Раздел 2: Русский перевод

### Код

```python
from car import Car, ElectricCar


my_mustang = Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Объяснение

Этот файл демонстрирует импорт **нескольких классов** из одного модуля в одной строке через запятую.

```python
from car import Car, ElectricCar
```

Это эквивалентно:

```python
from car import Car
from car import ElectricCar
```

Просто короче. И `Car`, и `ElectricCar` становятся доступны напрямую в этом файле.

Вывод:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Использованные методы / концепции

- **Импорт нескольких имён** через `from ... import` одной строкой.
