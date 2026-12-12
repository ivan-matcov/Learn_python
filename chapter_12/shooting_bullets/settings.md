# settings.py

## Section 1: English explanation

### Code

```python
class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship settings.
        self.ship_speed = 1.5

        # Bullet settings
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
```

### Explanation

This is a **central configuration class** — a common and powerful pattern in real software. Every tweakable number lives in one place.

#### Why a class instead of just constants?

You could write `SCREEN_WIDTH = 1200` etc. at module level. The class form has two practical benefits:

1. **Grouping** — instead of imports cluttered with dozens of names, you `from settings import Settings` once and access everything as `self.settings.screen_width`.
2. **Per-instance settings** — later in the book, when difficulty levels are added, the same class can be reused with different starting values, or values can be reset between games.

#### What's inside

| Field | Meaning |
|---|---|
| `screen_width`, `screen_height` | Window size in pixels. |
| `bg_color` | Background color as **(R, G, B)** tuple. `(230, 230, 230)` is a light gray. Each channel ranges 0–255. |
| `ship_speed` | How many pixels the ship moves per frame. **Float** — supports speeds smaller than 1 pixel/frame (the ship class accumulates this in a `float` and rounds for the actual rect position). |
| `bullet_speed`, `bullet_width`, `bullet_height`, `bullet_color` | Bullet appearance and motion. |
| `bullets_allowed` | Maximum bullets on screen at once. The cap forces the player to time shots, making the game more interesting. |

#### Color tuples

Pygame colors are simple Python tuples of integers in the range 0–255:
- `(255, 0, 0)` — red.
- `(0, 0, 0)` — black.
- `(255, 255, 255)` — white.
- `(60, 60, 60)` — dark gray (used for bullets here).

### Methods / Concepts used

- A class used purely as a **named configuration container**.
- **(R, G, B) tuples** for color.
- **Floats** for sub-pixel movement.

---

## Раздел 2: Русский перевод

### Код

```python
class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship settings.
        self.ship_speed = 1.5

        # Bullet settings
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
```

### Объяснение

Это **класс центральной конфигурации** — распространённый и мощный паттерн в реальном ПО. Все настраиваемые числа лежат в одном месте.

#### Зачем класс вместо просто констант?

Можно было бы писать `SCREEN_WIDTH = 1200` и т.д. на уровне модуля. Класс даёт два практических преимущества:

1. **Группировка** — вместо импортов с десятками имён один раз делаем `from settings import Settings` и обращаемся ко всему как `self.settings.screen_width`.
2. **Настройки на экземпляр** — позже в книге, при добавлении уровней сложности, тот же класс будет переиспользоваться с разными стартовыми значениями или сбрасываться между играми.

#### Что внутри

| Поле | Значение |
|---|---|
| `screen_width`, `screen_height` | Размер окна в пикселях. |
| `bg_color` | Цвет фона как кортеж **(R, G, B)**. `(230, 230, 230)` — светло-серый. Каждый канал — 0–255. |
| `ship_speed` | Сколько пикселей корабль проходит за кадр. **Float** — поддерживает скорости меньше 1 пикс/кадр (класс корабля копит их во `float` и округляет для финальной позиции rect). |
| `bullet_speed`, `bullet_width`, `bullet_height`, `bullet_color` | Внешний вид и движение пуль. |
| `bullets_allowed` | Максимум пуль на экране одновременно. Ограничение заставляет игрока выбирать момент выстрела, делая игру интереснее. |

#### Кортежи цвета

Цвета в Pygame — простые кортежи целых чисел из диапазона 0–255:
- `(255, 0, 0)` — красный.
- `(0, 0, 0)` — чёрный.
- `(255, 255, 255)` — белый.
- `(60, 60, 60)` — тёмно-серый (используется для пуль здесь).

### Использованные методы / концепции

- Класс как **именованный контейнер настроек**.
- **(R, G, B)-кортежи** для цвета.
- **Float** для субпиксельного движения.
