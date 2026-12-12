# making_pizzas.py (importing_4_all_functions)

## Section 1: English explanation

### Code

```python
from pizza import *


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

This file demonstrates **import style 4**: the **wildcard import** (`*`).

- **Line 1:** `from pizza import *` — pulls **every** name from `pizza` into this file's namespace at once, with no prefix needed.
- **Lines 4–5:** Call `make_pizza(...)` directly.

### Important warning

The book mentions this style for completeness, but **most professional Python style guides recommend against it** for application code. Reasons:
1. **Name collisions** — if two modules define `helper`, the second wildcard import silently overwrites the first.
2. **Hidden origins** — looking at `make_pizza(...)` in code, you can't tell which module it came from. Tools and human readers both struggle.
3. **Linting confusion** — code analyzers can't always trace `*` imports, so they may produce false warnings.

When wildcard imports are acceptable:
- Inside the **interactive Python shell** for quick exploration.
- When a library is **specifically designed** for it (e.g., `from tkinter import *` is common in some tutorials).

For all other code, prefer the explicit styles 0–3.

### Methods / Concepts used

- **`from module import *`** — wildcard import (use sparingly).
- **Namespace pollution** as a real concern.

---

## Раздел 2: Русский перевод

### Код

```python
from pizza import *


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Этот файл демонстрирует **стиль импорта 4**: **импорт со звёздочкой** (`*`).

- **Строка 1:** `from pizza import *` — переносит **все** имена из `pizza` в пространство имён этого файла сразу, без префикса.
- **Строки 4–5:** Прямой вызов `make_pizza(...)`.

### Важное предупреждение

Книга упоминает этот стиль для полноты, но **большинство профессиональных стайл-гайдов Python не рекомендуют его** в прикладном коде. Причины:
1. **Конфликты имён** — если два модуля определяют `helper`, второй wildcard-импорт молча перезапишет первый.
2. **Скрытое происхождение** — глядя на `make_pizza(...)` в коде, нельзя понять, из какого она модуля. Инструментам и людям сложно.
3. **Путаница для линтеров** — анализаторы кода не всегда отслеживают `*`-импорты и могут давать ложные предупреждения.

Когда wildcard-импорт допустим:
- В **интерактивной оболочке Python** для быстрых экспериментов.
- Когда библиотека **специально для этого спроектирована** (например, `from tkinter import *` встречается в некоторых учебниках).

В остальных случаях предпочитайте явные стили 0–3.

### Использованные методы / концепции

- **`from модуль import *`** — wildcard-импорт (использовать осторожно).
- **Загрязнение пространства имён** как реальная проблема.
