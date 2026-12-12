# car.py (importing_1_storing_multiple_classes_in_a_module)

## Section 1: English explanation

### Code

This file contains **three classes** in one module: `Car`, `Battery`, and `ElectricCar`. The structure mirrors the chapter's main `electric_car.py` exactly. The only practical difference is that this file is meant to be **imported** rather than run directly.

A module can contain as many classes as you want. Common reasons to put related classes in the same module:
- They are tightly related (e.g., `Car` and `ElectricCar(Car)` belong together).
- They form a small cohesive unit.

When the module grows large, you split classes into separate files (style 4 in this set demonstrates that).

### Methods / Concepts used

- **Multiple classes in one module**.
- **Module docstring**.
- **Inheritance** between classes within the same module.

---

## Раздел 2: Русский перевод

### Код

В этом файле **три класса** в одном модуле: `Car`, `Battery` и `ElectricCar`. Структура полностью повторяет основной `electric_car.py` главы. Практическое отличие — этот файл предназначен для **импорта**, а не прямого запуска.

В модуле может быть сколько угодно классов. Типичные причины поместить связанные классы в один модуль:
- Они тесно связаны (например, `Car` и `ElectricCar(Car)`).
- Они образуют небольшую цельную единицу.

Когда модуль становится большим, классы разносят по разным файлам (стиль 4 в этом наборе это демонстрирует).

### Использованные методы / концепции

- **Несколько классов в одном модуле**.
- **Docstring модуля**.
- **Наследование** между классами внутри одного модуля.
