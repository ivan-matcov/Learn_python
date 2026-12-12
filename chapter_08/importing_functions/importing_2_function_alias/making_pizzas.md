# making_pizzas.py (importing_2_function_alias)

## Section 1: English explanation

### Code

```python
from pizza import make_pizza as mp


mp(16, 'pepperoni')
mp(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

This file demonstrates **import style 2**: importing a function with an **alias** (a different local name).

- **Line 1:** `from pizza import make_pizza as mp` — same as the previous style, but the function is renamed to `mp` in this file.
- **Lines 4–5:** Call it as `mp(...)`.

When is this useful?
- **Avoiding name conflicts** — if you want `make_pizza` from two different modules, you can alias one to keep them separate.
- **Shortening verbose names** — `from numpy import linalg as la` is common in scientific Python.
- **Conventional aliases** — the data-science world uses `import numpy as np`, `import pandas as pd`, etc. (these are module aliases — see style 3).

**Caution:** don't use `as` for cosmetic shortening if it makes code harder to read for others. `mp` is unclear out of context; `make_pizza` is self-explanatory.

### Methods / Concepts used

- **`from module import name as alias`** — local renaming on import.

---

## Раздел 2: Русский перевод

### Код

```python
from pizza import make_pizza as mp


mp(16, 'pepperoni')
mp(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Этот файл демонстрирует **стиль импорта 2**: импорт функции с **псевдонимом** (другим локальным именем).

- **Строка 1:** `from pizza import make_pizza as mp` — то же, что и в предыдущем стиле, но функция переименована в `mp` в этом файле.
- **Строки 4–5:** Вызываем её как `mp(...)`.

Когда это полезно?
- **Избежать конфликтов имён** — если нужны `make_pizza` из двух разных модулей, одну можно переименовать, чтобы их различать.
- **Сократить длинные имена** — `from numpy import linalg as la` распространено в научном Python.
- **Общепринятые псевдонимы** — в data-science мире используют `import numpy as np`, `import pandas as pd` и т.п. (это псевдонимы модулей — см. стиль 3).

**Предостережение:** не используйте `as` ради косметического сокращения, если из-за этого код становится непонятным для других. `mp` неясно вне контекста; `make_pizza` самодокументирующее.

### Использованные методы / концепции

- **`from модуль import имя as псевдоним`** — локальное переименование при импорте.
