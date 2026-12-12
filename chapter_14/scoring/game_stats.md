# game_stats.py

## Section 1: English explanation

### Code

```python
class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        # High score should never be reset.
        self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
```

### Explanation

The chapter 13 `GameStats` class extended for chapter 14's scoring system. Two new fields per-game (`score`, `level`) and one persistent field (`high_score`).

#### What's new

| Field | Behavior |
|---|---|
| `score` | Current game's score. Starts at `0`. **Resets** every new game. |
| `level` | Current level. Starts at `1`. **Resets** every new game. |
| `high_score` | Highest score across **all** games this session. **Does NOT reset.** |

#### Why is `high_score` outside `reset_stats()`?

Look carefully at the placement:

```python
def __init__(self, ai_game):
    self.settings = ai_game.settings
    self.reset_stats()           # creates score, level, ships_left
    self.high_score = 0          # set once, then never touched by reset
```

`high_score` is initialized **only inside `__init__`**, after `reset_stats()` has run. Because `reset_stats()` doesn't mention `high_score`, calling it again later (when the player clicks Play) leaves the high score untouched.

This is exactly the behavior players expect: the high score persists from game to game. (It still resets when you close and reopen the program — saving across sessions would require writing it to a JSON file as in chapter 10.)

#### Field layering recap

| Layer | Class | Reset frequency |
|---|---|---|
| Static settings | `Settings.__init__` | Once per program run. |
| Dynamic settings | `Settings.initialize_dynamic_settings` | Per game. |
| Per-game stats | `GameStats.reset_stats` | Per game. |
| Persistent stats | `GameStats.__init__` (after reset) | Once per program run. |

This four-tier model is more elaborate than most beginner programs, but it scales beautifully — you'd recognize the same structure in commercial games.

### Methods / Concepts used

- **Per-game stats** (`reset_stats`) vs **persistent stats** (init only).
- Class as a **state container**.

---

## Раздел 2: Русский перевод

### Код

```python
class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.reset_stats()

        # High score should never be reset.
        self.high_score = 0

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
```

### Объяснение

Класс `GameStats` из главы 13, расширенный для системы счёта главы 14. Два новых поля на игру (`score`, `level`) и одно постоянное (`high_score`).

#### Что нового

| Поле | Поведение |
|---|---|
| `score` | Счёт текущей игры. Стартует с `0`. **Сбрасывается** каждую новую игру. |
| `level` | Текущий уровень. Стартует с `1`. **Сбрасывается** каждую новую игру. |
| `high_score` | Наибольший счёт за **все** игры этой сессии. **НЕ сбрасывается.** |

#### Почему `high_score` вне `reset_stats()`?

Посмотрите внимательно на размещение:

```python
def __init__(self, ai_game):
    self.settings = ai_game.settings
    self.reset_stats()           # создаёт score, level, ships_left
    self.high_score = 0          # один раз, дальше reset его не трогает
```

`high_score` инициализируется **только внутри `__init__`**, после `reset_stats()`. Поскольку `reset_stats()` не упоминает `high_score`, повторный вызов (при клике Play) оставляет рекорд нетронутым.

Это именно то поведение, которое игроки ждут: рекорд сохраняется между играми. (При закрытии и перезапуске программы он всё-таки сбросится — для хранения между сессиями нужно записать его в JSON-файл как в главе 10.)

#### Сводка по слоям полей

| Слой | Класс | Частота сброса |
|---|---|---|
| Статические настройки | `Settings.__init__` | Один раз за запуск. |
| Динамические настройки | `Settings.initialize_dynamic_settings` | На каждую игру. |
| Статистика на игру | `GameStats.reset_stats` | На каждую игру. |
| Постоянная статистика | `GameStats.__init__` (после reset) | Один раз за запуск. |

Эта четырёхслойная модель сложнее, чем в большинстве учебных программ, но прекрасно масштабируется — то же самое узнается в коммерческих играх.

### Использованные методы / концепции

- **Статистика на игру** (`reset_stats`) против **постоянной** (только init).
- Класс как **контейнер состояния**.
