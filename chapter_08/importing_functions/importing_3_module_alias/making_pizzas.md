# making_pizzas.py (importing_3_module_alias)

## Section 1: English explanation

### Code

```python
import pizza as p


p.make_pizza(16, 'pepperoni')
p.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Explanation

This file demonstrates **import style 3**: importing the entire **module** with an **alias**.

- **Line 1:** `import pizza as p` — same as `import pizza`, but the module is reachable as `p` instead of `pizza` in this file.
- **Lines 4–5:** Use the alias as the prefix: `p.make_pizza(...)`.

This is the most common alias style in real-world Python, especially in scientific code:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

These short aliases are conventional — almost everyone in the community uses them, so they're well understood. For your own modules, generally **use the real name** unless you have a strong reason.

### Methods / Concepts used

- **`import module as alias`** — module-level renaming.

---

## Раздел 2: Русский перевод

### Код

```python
import pizza as p


p.make_pizza(16, 'pepperoni')
p.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')
```

### Объяснение

Этот файл демонстрирует **стиль импорта 3**: импорт всего **модуля** с **псевдонимом**.

- **Строка 1:** `import pizza as p` — то же, что `import pizza`, но в этом файле модуль доступен как `p`, а не `pizza`.
- **Строки 4–5:** Псевдоним используется как префикс: `p.make_pizza(...)`.

Это наиболее распространённый стиль псевдонима на практике, особенно в научном коде:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Эти короткие псевдонимы стали соглашением — их использует почти всё сообщество, поэтому они хорошо понятны. Для собственных модулей обычно лучше **оставлять настоящее имя**, если нет веской причины.

### Использованные методы / концепции

- **`import модуль as псевдоним`** — переименование модуля при импорте.
