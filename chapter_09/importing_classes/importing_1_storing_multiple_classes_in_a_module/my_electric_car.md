# my_electric_car.py (importing_1_storing_multiple_classes_in_a_module)

## Section 1: English explanation

### Code

```python
from car import ElectricCar


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

### Explanation

This file imports a **specific class** out of a module that contains many classes — pulling only what it needs.

- `from car import ElectricCar` — fetches only `ElectricCar` (and indirectly `Car` and `Battery`, since `ElectricCar` references them, but those names aren't accessible here).
- The file then creates an `ElectricCar` instance and uses both inherited methods (`get_descriptive_name`) and the composed `battery` attribute.

This is the most common pattern: **a module hosts several classes**, and **clients pick exactly the ones they need**.

Output:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

### Methods / Concepts used

- **Selective class import** from a multi-class module.
- **Inherited methods** + **composition** in action.

---

## Раздел 2: Русский перевод

### Код

```python
from car import ElectricCar


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
```

### Объяснение

Этот файл импортирует **конкретный класс** из модуля, содержащего много классов — берёт только то, что нужно.

- `from car import ElectricCar` — получает только `ElectricCar` (косвенно `Car` и `Battery` нужны для работы, но напрямую недоступны здесь).
- Файл создаёт экземпляр `ElectricCar` и использует и унаследованные методы (`get_descriptive_name`), и композированный атрибут `battery`.

Это наиболее частый шаблон: **модуль содержит несколько классов**, **клиенты берут только нужные**.

Вывод:

```
2024 Nissan Leaf
This car has a 40-kWh battery.
This car can go about 150 miles on a full charge.
```

### Использованные методы / концепции

- **Селективный импорт класса** из мультиклассового модуля.
- **Унаследованные методы** + **композиция** в действии.
