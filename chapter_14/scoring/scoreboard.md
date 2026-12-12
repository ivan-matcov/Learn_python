# scoreboard.py

## Section 1: English explanation

### Code

```python
import pygame.font
from pygame.sprite import Group

from ship import Ship


class Scoreboard:
    """A class to report scoring information."""

    def __init__(self, ai_game):
        """Initialize scorekeeping attributes."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # Font settings for scoring information.
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # Prepare the initial score images.
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """Turn the score into a rendered image."""
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score:,}"
        self.score_image = self.font.render(score_str, True,
                self.text_color, self.settings.bg_color)

        # Display the score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_high_score(self):
        """Turn the high score into a rendered image."""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"{high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True,
                self.text_color, self.settings.bg_color)
        
        # Center the high score at the top of the screen.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def prep_level(self):
        """Turn the level into a rendered image."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True,
                self.text_color, self.settings.bg_color)

        # Position the level below the score.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_ships(self):
        """Show how many ships are left."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def check_high_score(self):
        """Check to see if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def show_score(self):
        """Draw scores, level, and ships to the screen."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)
```

### Explanation

The on-screen HUD: current score (top-right), high score (top-center), level (under the score), and a row of ship icons (top-left) showing remaining lives.

#### The `prep_*` pattern

Every dynamic piece of text has a `prep_<thing>` method. The pattern is always:

1. Build a string from the current stat.
2. Render it to a `Surface` with `font.render(...)`.
3. Get the surface's rect and position it.
4. Save the surface and rect on `self`.

`show_score()` later just `.blit`s the prepared images. Splitting "prep" from "show" is **important for performance**: rendering text is comparatively slow; we don't want to do it every frame, only when the value changes.

So in `AlienInvasion`:
- `prep_score()` is called when the score changes.
- `prep_level()` when the level increases.
- `prep_ships()` when a ship is lost or the game restarts.
- `prep_high_score()` from `check_high_score()` when a new record is set.
- `show_score()` runs every frame — fast, just blits.

#### `round(score, -1)` — round to nearest 10

```python
rounded_score = round(self.stats.score, -1)
```

A second argument of `-1` to `round()` rounds to the nearest **10**: `1247 → 1250`, `1252 → 1250`. This makes the visible score "tick" in tens, which feels more arcade-y.

(`round(x, -2)` would round to the nearest 100, etc.)

#### `f"{rounded_score:,}"` — thousands separator

The `:,` format spec tells Python to insert a comma every three digits: `12000 → "12,000"`. A nice readability boost for big scores.

#### `font.render(str, True, fg_color, bg_color)`

Same call as in the `Button` class. The background color is set to `settings.bg_color` — the **gray of the screen** — so the rendered text appears as if it's drawn directly on the screen background, with no rectangle around it.

#### Positioning the four elements

Each `prep_*` ends by placing the rect:

| Element | Position |
|---|---|
| Score | Top-right (`right = screen.right - 20`, `top = 20`) |
| High score | Top-center (`centerx = screen.centerx`, `top = same as score`) |
| Level | Under score (`right = score.right`, `top = score.bottom + 10`) |
| Ships | Top-left (`x = 10 + n * ship_width`, `y = 10`) |

Note how `prep_level` positions the level **relative to the score's rect**. So if the score's position is changed in one place, the level moves with it — a small but elegant chaining.

#### `prep_ships` — using the `Ship` class as an icon

```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_game)
    ship.rect.x = 10 + ship_number * ship.rect.width
    ship.rect.y = 10
    self.ships.add(ship)
```

Instead of designing a separate "ship icon" image, the scoreboard **reuses the same `Ship` class** the player flies. Each remaining life becomes a small ship sprite at the top-left.

This is why `Ship` had to inherit from `pygame.sprite.Sprite` in chapter 14 — so it could live in a `Group` and be drawn with `self.ships.draw(self.screen)`.

#### `check_high_score`

```python
if self.stats.score > self.stats.high_score:
    self.stats.high_score = self.stats.score
    self.prep_high_score()
```

Called after every score change. Updates and re-renders the high score only when actually beaten.

### Methods / Concepts used

- **`prep` (build image) vs `show` (blit image)** — separation for performance.
- **`round(x, -1)`** — round to nearest 10.
- **f-string `:,` format spec** for thousands separator.
- **Reusing `Ship` class as icons** in a sprite `Group`.
- **Relative positioning** chained from one rect to another.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Экранный HUD: текущий счёт (вверху справа), рекорд (вверху по центру), уровень (под счётом) и ряд иконок кораблей (вверху слева), показывающий жизни.

#### Паттерн `prep_*`

У каждого динамического текстового элемента есть метод `prep_<что-то>`. Паттерн всегда:

1. Сформировать строку из текущей статистики.
2. Отрендерить в `Surface` через `font.render(...)`.
3. Получить rect поверхности и позиционировать.
4. Сохранить поверхность и rect в `self`.

Потом `show_score()` просто `.blit`-ит готовые картинки. Разделение «prep» и «show» **важно для производительности**: рендер текста сравнительно медленный; не хочется делать его каждый кадр — только при изменении значения.

В `AlienInvasion`:
- `prep_score()` вызывается при изменении счёта.
- `prep_level()` при повышении уровня.
- `prep_ships()` при потере корабля или рестарте игры.
- `prep_high_score()` из `check_high_score()` при новом рекорде.
- `show_score()` идёт каждый кадр — быстро, просто blit.

#### `round(score, -1)` — округление до десятков

```python
rounded_score = round(self.stats.score, -1)
```

Второй аргумент `-1` у `round()` округляет до ближайших **десяти**: `1247 → 1250`, `1252 → 1250`. Счёт «тикает» десятками — ощущение более «аркадное».

(`round(x, -2)` округляло бы до сотен и т.д.)

#### `f"{rounded_score:,}"` — разделитель тысяч

Спецификатор `:,` вставляет запятую через каждые три цифры: `12000 → "12,000"`. Приятная читаемость для больших чисел.

#### `font.render(str, True, fg_color, bg_color)`

Тот же вызов, что в классе `Button`. Цвет фона — `settings.bg_color`, **серый цвет экрана** — чтобы текст казался нарисованным прямо на фоне, без прямоугольника вокруг.

#### Позиционирование четырёх элементов

Каждый `prep_*` в конце ставит rect:

| Элемент | Позиция |
|---|---|
| Счёт | Сверху-справа (`right = screen.right - 20`, `top = 20`) |
| Рекорд | Сверху по центру (`centerx = screen.centerx`, `top = как у счёта`) |
| Уровень | Под счётом (`right = score.right`, `top = score.bottom + 10`) |
| Корабли | Сверху-слева (`x = 10 + n * ширина_корабля`, `y = 10`) |

Заметьте, `prep_level` ставит уровень **относительно rect-а счёта**. Если позиция счёта меняется в одном месте — уровень переезжает за ним. Маленькая, но изящная цепочка.

#### `prep_ships` — `Ship` как иконка

```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_game)
    ship.rect.x = 10 + ship_number * ship.rect.width
    ship.rect.y = 10
    self.ships.add(ship)
```

Вместо отдельной картинки-иконки табло **переиспользует тот же класс `Ship`**, которым летает игрок. Каждая жизнь становится маленьким кораблём в углу.

Именно поэтому в главе 14 `Ship` был унаследован от `pygame.sprite.Sprite` — чтобы попадать в `Group` и рисоваться через `self.ships.draw(self.screen)`.

#### `check_high_score`

```python
if self.stats.score > self.stats.high_score:
    self.stats.high_score = self.stats.score
    self.prep_high_score()
```

Вызывается после каждого изменения счёта. Обновляет и перерендеривает рекорд только при реальном побитии.

### Использованные методы / концепции

- **`prep` (готовим картинку) vs `show` (блитим)** — разделение ради производительности.
- **`round(x, -1)`** — округление до десятков.
- **Спецификатор f-строк `:,`** для разделителя тысяч.
- **Переиспользование `Ship` как иконки** в `Group` спрайтов.
- **Относительное позиционирование** от одного rect к другому.
