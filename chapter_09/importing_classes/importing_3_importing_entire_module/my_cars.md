# my_cars.py (importing_3_importing_entire_module)

## Section 1: English explanation

### Code

```python
import car


my_mustang = car.Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = car.ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Explanation

This file demonstrates **importing the entire module**, then accessing classes through the module name.

- `import car` — bring in the whole module under the name `car`.
- `car.Car(...)` and `car.ElectricCar(...)` — access classes via dotted notation.

**Pros:** Very explicit — readers can see exactly where each class comes from. No ambiguity if you import several modules that have similarly named classes.
**Cons:** Slightly more typing.

This style scales best in larger projects with many modules.

Output:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Methods / Concepts used

- **`import module`** then **`module.ClassName`** access.

---

## Раздел 2: Русский перевод

### Код

```python
import car


my_mustang = car.Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

my_leaf = car.ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
```

### Объяснение

Этот файл демонстрирует **импорт всего модуля** с обращением к классам через имя модуля.

- `import car` — подключаем весь модуль под именем `car`.
- `car.Car(...)` и `car.ElectricCar(...)` — обращение через точку.

**Плюсы:** Очень явно — читатели видят, откуда какой класс. Нет путаницы, если есть несколько модулей с одноимёнными классами.
**Минусы:** Чуть больше нужно набирать.

Этот стиль лучше масштабируется в крупных проектах с большим количеством модулей.

Вывод:

```
2024 Ford Mustang
2024 Nissan Leaf
```

### Использованные методы / концепции

- **`import модуль`**, затем доступ через **`модуль.ИмяКласса`**.
