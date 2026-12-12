# alien_invasion.py

## Section 1: English explanation

### Code (final-stage main file, condensed)

```python
import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.game_active = False                  # NEW: start inactive
        self.play_button = Button(self, "Play")   # NEW: Play button

    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:                  # NEW
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self.settings.initialize_dynamic_settings()  # reset speeds & points
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True

            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()

            pygame.mouse.set_visible(False)               # hide cursor

    # ... keydown/keyup, fire_bullet, update_bullets unchanged ...

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
                self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()                # speed up game
            self.stats.level += 1                         # next level
            self.sb.prep_level()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()                          # update ships icons
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)                # show cursor

    # ... update_aliens, fleet helpers same as ch.13 ...

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.sb.show_score()                              # NEW
        if not self.game_active:
            self.play_button.draw_button()                # NEW
        pygame.display.flip()
```

### Explanation

The chapter 14 final version. Compared to chapter 13, this file gains:

#### 1. New imports

- `from scoreboard import Scoreboard` — the on-screen score/level/ships HUD.
- `from button import Button` — a reusable text button class.

#### 2. New attributes

- `self.sb = Scoreboard(self)` — renders score, high score, level, and remaining ships.
- `self.game_active = False` — game starts on the **title screen** (waiting for Play). In chapter 13 it started immediately.
- `self.play_button = Button(self, "Play")` — a clickable button with the label `"Play"`.

#### 3. Mouse-button events

```python
elif event.type == pygame.MOUSEBUTTONDOWN:
    mouse_pos = pygame.mouse.get_pos()
    self._check_play_button(mouse_pos)
```

`MOUSEBUTTONDOWN` fires once per click. `pygame.mouse.get_pos()` returns the cursor position as `(x, y)`. We pass it to `_check_play_button`, which uses **`rect.collidepoint(mouse_pos)`** — a built-in `Rect` method that returns `True` if a point is inside the rect. That's the cleanest way to detect "did they click on this rectangle?".

#### 4. Starting a new game — `_check_play_button`

When the player clicks **Play** (and the game isn't already running):
1. **`self.settings.initialize_dynamic_settings()`** — reset all the speed/point values that may have been ramped up in the previous game.
2. **`self.stats.reset_stats()`** — reset score, level, and ships left.
3. **`self.sb.prep_*()`** — re-render the score/level/ships images so the HUD is fresh.
4. **`game_active = True`** — let the loop start updating the world.
5. Clear bullets and aliens, create a new fleet, recenter the ship.
6. **`pygame.mouse.set_visible(False)`** — hide the cursor during play.

When the game ends (`_ship_hit` sets `game_active = False`), `pygame.mouse.set_visible(True)` re-shows the cursor so the player can click Play again.

#### 5. Scoring inside collisions

```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
if collisions:
    for aliens in collisions.values():
        self.stats.score += self.settings.alien_points * len(aliens)
    self.sb.prep_score()
    self.sb.check_high_score()
```

`groupcollide` returns a dict mapping `bullet → list_of_aliens_it_hit`. Why iterate `collisions.values()` instead of just adding `len(aliens) * points`? Because **a single bullet might hit multiple overlapping aliens** in one frame — counting per-bullet ensures each kill scores.

After updating `score`, we re-render the score image (`prep_score`) and check if a new high score was set.

#### 6. Leveling up

When `not self.aliens` (fleet wiped):

```python
self.bullets.empty()
self._create_fleet()
self.settings.increase_speed()    # everything gets faster
self.stats.level += 1
self.sb.prep_level()
```

`increase_speed()` multiplies ship/bullet/alien speeds by `speedup_scale = 1.1`, and bumps `alien_points` by `score_scale = 1.5`. The game gets harder *and* more rewarding each level.

#### 7. Drawing the HUD

`_update_screen` now also draws the scoreboard and (when paused/game-over) the Play button:

```python
self.sb.show_score()
if not self.game_active:
    self.play_button.draw_button()
```

The button only shows on the title screen and after game over — exactly when it can be clicked. Clean UX.

### Methods / Concepts used

- **Mouse events** (`MOUSEBUTTONDOWN`, `pygame.mouse.get_pos`).
- **`rect.collidepoint(point)`** for hit-testing.
- **`pygame.mouse.set_visible(...)`** — hide/show cursor.
- **Settings reset on Play** vs. once-only construction.
- **Per-bullet scoring** to handle multi-alien hits.
- **Level-up via speed/score multipliers**.

---

## Раздел 2: Русский перевод

### Код (главный файл финальной стадии, сокращённо)

См. английскую секцию выше.

### Объяснение

Финальная версия главы 14. По сравнению с главой 13, файл получает следующее:

#### 1. Новые импорты

- `from scoreboard import Scoreboard` — экранный HUD: счёт / уровень / корабли.
- `from button import Button` — переиспользуемый класс кнопки с текстом.

#### 2. Новые атрибуты

- `self.sb = Scoreboard(self)` — рендерит счёт, рекорд, уровень и оставшиеся корабли.
- `self.game_active = False` — игра стартует на **титульном экране** (ждём Play). В главе 13 — сразу.
- `self.play_button = Button(self, "Play")` — кликабельная кнопка с текстом `"Play"`.

#### 3. События мыши

```python
elif event.type == pygame.MOUSEBUTTONDOWN:
    mouse_pos = pygame.mouse.get_pos()
    self._check_play_button(mouse_pos)
```

`MOUSEBUTTONDOWN` срабатывает один раз на клик. `pygame.mouse.get_pos()` возвращает позицию курсора `(x, y)`. Передаём её в `_check_play_button`, где используется **`rect.collidepoint(mouse_pos)`** — встроенный метод `Rect`, возвращающий `True`, если точка внутри прямоугольника. Это чистейший способ определить «кликнули ли по этому прямоугольнику?».

#### 4. Старт новой игры — `_check_play_button`

При клике на **Play** (и если игра ещё не идёт):
1. **`self.settings.initialize_dynamic_settings()`** — сбрасывает все скорости и очки, которые могли быть подняты в прошлой игре.
2. **`self.stats.reset_stats()`** — сброс счёта, уровня и жизней.
3. **`self.sb.prep_*()`** — перерисовать изображения HUD, чтобы они стали свежими.
4. **`game_active = True`** — даём циклу обновлять мир.
5. Очищаем пули и пришельцев, создаём новый флот, центрируем корабль.
6. **`pygame.mouse.set_visible(False)`** — прячем курсор во время игры.

Когда игра кончается (`_ship_hit` ставит `game_active = False`), `pygame.mouse.set_visible(True)` снова показывает курсор, чтобы можно было кликнуть Play.

#### 5. Подсчёт очков при коллизиях

```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
if collisions:
    for aliens in collisions.values():
        self.stats.score += self.settings.alien_points * len(aliens)
    self.sb.prep_score()
    self.sb.check_high_score()
```

`groupcollide` возвращает словарь `пуля → список пришельцев, которых она задела`. Зачем итерироваться по `collisions.values()`, а не просто добавить `len(aliens) * points`? Потому что **одна пуля может задеть нескольких пришельцев** в одном кадре — поштучный подсчёт гарантирует, что каждое попадание идёт в зачёт.

После обновления `score` рендерим картинку счёта (`prep_score`) и проверяем, не побит ли рекорд.

#### 6. Повышение уровня

Когда `not self.aliens` (флот уничтожен):

```python
self.bullets.empty()
self._create_fleet()
self.settings.increase_speed()    # всё ускоряется
self.stats.level += 1
self.sb.prep_level()
```

`increase_speed()` умножает скорости корабля/пули/пришельца на `speedup_scale = 1.1` и поднимает `alien_points` через `score_scale = 1.5`. С каждым уровнем — и сложнее, и доходнее.

#### 7. Отрисовка HUD

`_update_screen` теперь рисует и табло, и (на паузе / game over) кнопку Play:

```python
self.sb.show_score()
if not self.game_active:
    self.play_button.draw_button()
```

Кнопка появляется только на титульном экране и после game over — именно когда по ней можно кликнуть.

### Использованные методы / концепции

- **События мыши** (`MOUSEBUTTONDOWN`, `pygame.mouse.get_pos`).
- **`rect.collidepoint(point)`** для попадания.
- **`pygame.mouse.set_visible(...)`** — скрыть/показать курсор.
- **Сброс настроек при Play** против одноразовой инициализации.
- **Поштучный подсчёт пуль** для мульти-попаданий.
- **Уровень через множители скорости/очков**.
