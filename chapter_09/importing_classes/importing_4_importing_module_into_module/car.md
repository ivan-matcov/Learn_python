# car.py (importing_4_importing_module_into_module)

## Section 1: English explanation

### Code

This file contains **only the `Car` class** — `Battery` and `ElectricCar` have been moved to a separate `electric_car.py` file in the same folder.

This split shows a more mature project structure:
- One module per concept.
- Smaller, more focused files.
- Each class lives in the file most appropriate for it.

`car.py` here is purely the parent-class definition — clean and self-contained.

### Methods / Concepts used

- **Single-class module** — separation of concerns.

---

## Раздел 2: Русский перевод

### Код

В этом файле **только класс `Car`** — `Battery` и `ElectricCar` вынесены в отдельный файл `electric_car.py` в той же папке.

Это разделение показывает более зрелую структуру проекта:
- Один модуль на одну концепцию.
- Файлы меньше и сфокусированнее.
- Каждый класс живёт в наиболее подходящем для него файле.

`car.py` здесь — чистое определение родительского класса, изолированное и самодостаточное.

### Использованные методы / концепции

- **Модуль с одним классом** — разделение ответственности.
