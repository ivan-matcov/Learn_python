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

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
```

### Explanation

A small but important class introduced in chapter 13: a **dedicated home for game-state numbers** that change during play.

#### Why a separate class?

Settings (`Settings`) are values you write once and rarely touch (screen size, alien speed). Stats (`GameStats`) are values that **change** as you play (lives left, score, level). Mixing them would be confusing — separating them makes it clear what's a knob vs. what's live state.

In chapter 14 this class will grow with `score`, `level`, and `high_score` attributes. Right now it just tracks `ships_left`.

#### `__init__` and `reset_stats` — why the split?

```python
def __init__(self, ai_game):
    self.settings = ai_game.settings
    self.reset_stats()

def reset_stats(self):
    self.ships_left = self.settings.ship_limit
```

`__init__` does **one-time setup** (storing a reference to settings).
`reset_stats()` does **the things that need to be redone every new game**.

This split is important because when the player loses all lives and chooses to play again (Play button in chapter 14), the game just calls `stats.reset_stats()` — no need to construct a brand-new `GameStats` object.

The pattern is the OOP equivalent of "factor out the resettable bit so you can call it from two places: at construction, and at restart."

#### `ships_left = settings.ship_limit`

The lives counter starts at the configured maximum (`3` from `settings.py`). `AlienInvasion._ship_hit()` decrements this each time a ship is destroyed.

### Methods / Concepts used

- **Stats class** distinct from settings.
- **`reset_stats()` factored out** for reuse at startup and at "play again."
- Composition with `ai_game.settings`.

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

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
```

### Объяснение

Маленький, но важный класс, появившийся в главе 13: **отдельный дом для игровых счётчиков**, которые меняются по ходу игры.

#### Зачем отдельный класс?

Настройки (`Settings`) — значения, которые задаются один раз и редко трогаются (размер экрана, скорость пришельцев). Статистика (`GameStats`) — значения, которые **меняются** во время игры (жизни, очки, уровень). Смешивать их запутывает — разделение делает явным: что регулятор, а что текущее состояние.

В главе 14 этот класс получит атрибуты `score`, `level`, `high_score`. Сейчас он отслеживает только `ships_left`.

#### `__init__` и `reset_stats` — зачем разделение?

```python
def __init__(self, ai_game):
    self.settings = ai_game.settings
    self.reset_stats()

def reset_stats(self):
    self.ships_left = self.settings.ship_limit
```

`__init__` делает **одноразовую настройку** (сохраняет ссылку на настройки).
`reset_stats()` делает **то, что нужно делать заново каждую новую игру**.

Это разделение важно потому, что когда игрок теряет все жизни и выбирает «играть снова» (кнопка Play в главе 14), игра просто вызывает `stats.reset_stats()` — пересоздавать `GameStats` не нужно.

Паттерн — это ООП-эквивалент мысли «вынести сбрасываемую часть, чтобы вызывать её из двух мест: при создании и при рестарте».

#### `ships_left = settings.ship_limit`

Счётчик жизней начинается с максимума из настроек (`3` из `settings.py`). `AlienInvasion._ship_hit()` уменьшает его при каждом уничтожении корабля.

### Использованные методы / концепции

- **Класс статистики** отдельно от настроек.
- **Вынесенный `reset_stats()`** для переиспользования при старте и «играть снова».
- Композиция через `ai_game.settings`.
