# my_cars.py (importing_4_importing_module_into_module)

## Section 1: English explanation

### Code

```python
from car import Car
from electric_car import ElectricCar


my_mustang = Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Explanation

This client file pulls **one class from each of two separate modules** — a clean, professional pattern.

- `from car import Car` — get the parent class.
- `from electric_car import ElectricCar` — get the child class. (When Python loads this, it automatically loads `car.py` too because `electric_car.py` imports from it. You as the user don't have to think about that chain.)

This style scales beautifully:
- Each module has one clear purpose.
- Each client imports exactly the names it uses.
- Refactoring is easier — you can rename or move things without breaking imports unrelated to them.

Output:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Methods / Concepts used

- **Multiple `from ... import` lines** for different modules.
- **Implicit transitive imports** (`car.py` is loaded as a side effect of importing from `electric_car.py`).

---

## Раздел 2: Русский перевод

### Код

```python
from car import Car
from electric_car import ElectricCar


my_mustang = Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Объяснение

Этот клиентский файл берёт **по одному классу из двух разных модулей** — чистый профессиональный шаблон.

- `from car import Car` — получаем родительский класс.
- `from electric_car import ElectricCar` — получаем дочерний класс. (Python при этом автоматически загружает и `car.py`, потому что `electric_car.py` оттуда импортирует. Пользователю об этой цепочке думать не нужно.)

Этот стиль отлично масштабируется:
- У каждого модуля одно ясное назначение.
- Каждый клиент импортирует ровно те имена, что использует.
- Рефакторинг проще — можно переименовывать или перемещать вещи без поломки несвязанных импортов.

Вывод:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Использованные методы / концепции

- **Несколько строк `from ... import`** для разных модулей.
- **Неявные транзитивные импорты** (`car.py` загружается как побочный эффект импорта из `electric_car.py`).
