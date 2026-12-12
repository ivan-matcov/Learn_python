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
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed = 2.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Alien settings.
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
```

### Explanation

This is the chapter 12 settings class extended with new fields needed for chapter 13's gameplay.

**New since chapter 12:**

| Field | Meaning |
|---|---|
| `ship_limit = 3` | Total number of ships the player has. Used by `GameStats` to initialize `ships_left`. |
| `alien_speed = 1.0` | Pixels per frame an alien moves horizontally. |
| `fleet_drop_speed = 10` | Pixels the whole fleet drops down each time it hits a screen edge. |
| `fleet_direction = 1` | Direction flag: `1` = moving right, `-1` = moving left. The trick `direction *= -1` flips it cleanly. |

**Tweaked since chapter 12:**
- `bullet_speed` was bumped from `2.0` → `2.5` to feel a bit snappier.

This file is the single place to **balance the game**. Want easier gameplay? Lower `alien_speed` or raise `ship_limit`. Want chaos? Increase `bullets_allowed`.

### Methods / Concepts used

- Configuration class with grouped sections (screen / ship / bullet / alien).
- **Direction-flag pattern** with `±1`.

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
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed = 2.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Alien settings.
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
```

### Объяснение

Это класс настроек главы 12, расширенный новыми полями для геймплея главы 13.

**Новое со времён главы 12:**

| Поле | Значение |
|---|---|
| `ship_limit = 3` | Общее число кораблей у игрока. Используется `GameStats` для инициализации `ships_left`. |
| `alien_speed = 1.0` | Пикселей за кадр, на которые пришелец движется по горизонтали. |
| `fleet_drop_speed = 10` | На сколько пикселей весь флот опускается вниз при касании края экрана. |
| `fleet_direction = 1` | Флаг направления: `1` = вправо, `-1` = влево. Трюк `direction *= -1` чисто инвертирует его. |

**Изменено со времён главы 12:**
- `bullet_speed` поднят с `2.0` до `2.5` — пули летят бойчее.

Этот файл — единое место, где **балансируется игра**. Хотите проще? Снизьте `alien_speed` или поднимите `ship_limit`. Хотите хаоса? Увеличьте `bullets_allowed`.

### Использованные методы / концепции

- Класс настроек с сгруппированными секциями (экран / корабль / пуля / пришелец).
- **Паттерн флага направления** через `±1`.
