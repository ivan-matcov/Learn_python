# settings.py

## Section 1: English explanation

### Code

```python
class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's static settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship settings
        self.ship_limit = 3

        # Bullet settings
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Alien settings
        self.fleet_drop_speed = 10

        # How quickly the game speeds up
        self.speedup_scale = 1.1
        # How quickly the alien point values increase
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0

        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1

        # Scoring settings
        self.alien_points = 50

    def increase_speed(self):
        """Increase speed settings and alien point values."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
```

### Explanation

The chapter 14 settings class introduces a powerful **two-tier design**: static (constant) vs. dynamic (resettable / changeable) settings.

#### Why two tiers?

- **Static** values never change during play (window size, bullet width, scaling factors).
- **Dynamic** values change as the game runs (current speeds, alien point value) and **must reset to a known good baseline when starting a new game**.

Without this split, "Play again" would either reuse the levelled-up speeds (so the new game is super hard immediately), or you'd manually reset many fields one by one.

#### Three methods

1. **`__init__`** — runs once when the `Settings` object is constructed. Stores the static values, then calls `initialize_dynamic_settings()` to populate the dynamic ones for the first time.
2. **`initialize_dynamic_settings()`** — sets the dynamic values to their starting baseline. Called from `__init__` AND every time the player clicks Play (so a fresh game always starts at level-1 speeds).
3. **`increase_speed()`** — called when a fleet is wiped out (level up). Multiplies all the speeds by `speedup_scale` (`1.1`, i.e. +10%) and bumps `alien_points` by `score_scale` (`1.5`).

#### `int(...)` on points

```python
self.alien_points = int(self.alien_points * self.score_scale)
```

After the multiplier, the score might be `75.0`, `112.5`, etc. We **cast back to `int`** so the score stays whole (and prints cleanly without a decimal). Each level: `50 → 75 → 112 → 168 → 252 → ...`.

#### Why two scaling factors?

- `speedup_scale = 1.1` — gentle, multiplicative speed-up.
- `score_scale = 1.5` — bigger reward jump per level. Encourages risk-taking on later levels.

Both are tunable in one place, exactly where you'd want to balance the game.

### Methods / Concepts used

- **Static vs dynamic settings split**.
- **Method called from `__init__`** to share initialization with reset.
- **Multiplicative scaling** for game progression.
- **`int(...)`** to keep score values whole.

---

## Раздел 2: Русский перевод

### Код

```python
class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's static settings."""
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        self.ship_limit = 3

        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        self.fleet_drop_speed = 10

        self.speedup_scale = 1.1
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        """Increase speed settings and alien point values."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
```

### Объяснение

Класс настроек главы 14 вводит мощный **двухуровневый дизайн**: статические (постоянные) против динамических (сбрасываемых / изменяемых) настроек.

#### Зачем два уровня?

- **Статические** значения не меняются во время игры (размер окна, ширина пули, коэффициенты масштабирования).
- **Динамические** меняются по ходу игры (текущие скорости, очки за пришельца) и **должны сбрасываться к стартовому состоянию при новой игре**.

Без этого разделения кнопка «Play снова» либо переиспользовала бы прокачанные скорости (новая игра становится мгновенно сверхсложной), либо требовала бы вручную сбрасывать много полей.

#### Три метода

1. **`__init__`** — выполняется один раз при создании `Settings`. Сохраняет статические значения, затем вызывает `initialize_dynamic_settings()` для первичной инициализации динамических.
2. **`initialize_dynamic_settings()`** — устанавливает динамические значения в стартовый базис. Вызывается из `__init__` И каждый раз при клике Play (чтобы каждая новая игра всегда стартовала на скоростях 1-го уровня).
3. **`increase_speed()`** — вызывается при уничтожении флота (повышение уровня). Умножает все скорости на `speedup_scale` (`1.1`, +10%) и поднимает `alien_points` через `score_scale` (`1.5`).

#### `int(...)` для очков

```python
self.alien_points = int(self.alien_points * self.score_scale)
```

После множителя счёт может стать `75.0`, `112.5` и т.д. Делаем **приведение к `int`**, чтобы счёт оставался целым (и выводился без дробной части). По уровням: `50 → 75 → 112 → 168 → 252 → ...`.

#### Зачем два коэффициента?

- `speedup_scale = 1.1` — мягкое, мультипликативное ускорение.
- `score_scale = 1.5` — больший скачок награды за уровень. Стимулирует рисковать на поздних уровнях.

Оба настраиваются в одном месте — именно там, где удобно балансировать игру.

### Использованные методы / концепции

- **Разделение статических и динамических настроек**.
- **Метод, вызываемый из `__init__`**, чтобы делить инициализацию между стартом и сбросом.
- **Мультипликативное масштабирование** для прогрессии.
- **`int(...)`** для целочисленного счёта.
