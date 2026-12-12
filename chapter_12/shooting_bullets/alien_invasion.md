# alien_invasion.py

## Section 1: English explanation

### Code

```python
import sys

import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()            

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Update position of bullets and get rid of old bullets."""
        # Update bullet positions.
        self.bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()

        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game.
    ai = AlienInvasion()
    ai.run_game()
```

### Explanation

This is the **main entry point** for the *Alien Invasion* game. It is the orchestrator: it sets up Pygame, holds the game loop, and dispatches every frame to small private helper methods.

#### 1. Imports

- `sys` — used only to call `sys.exit()` to cleanly end the program.
- `pygame` — the third-party library that powers the game (graphics, events, sound, timing). Install with `pip install pygame`.
- `Settings`, `Ship`, `Bullet` — sibling modules in the same folder. Splitting the game across files keeps each class small and focused.

#### 2. The `__init__` (one-time setup)

Runs **once** when the game starts:

| Line | Purpose |
|---|---|
| `pygame.init()` | Initialize all Pygame subsystems (video, font, events, etc.). |
| `pygame.time.Clock()` | A timer used to enforce a steady frame rate. |
| `Settings()` | Create one settings object holding all tunable values (screen size, speeds, colors). |
| `pygame.display.set_mode((w, h))` | Open a window of the requested size and return a **`Surface`** representing it. Everything we want to draw goes onto this surface. |
| `pygame.display.set_caption(...)` | Set the window's title bar text. |
| `Ship(self)` | Build the player's ship. We pass `self` so the ship can reach back to the screen, settings, etc. |
| `pygame.sprite.Group()` | An empty container for bullets. A `Group` makes it easy to update and draw many sprites at once. |

#### 3. The main loop — `run_game()`

```python
while True:
    self._check_events()    # 1. read input
    self.ship.update()      # 2. update game state
    self._update_bullets()
    self._update_screen()   # 3. redraw
    self.clock.tick(60)     # 4. sleep just enough to cap at 60 FPS
```

This is the classic **event → update → render → sleep** game loop. `clock.tick(60)` delays the program just enough so the loop runs no faster than 60 times per second, regardless of CPU speed — making the game feel the same on slow and fast machines.

#### 4. Event handling — `_check_events`, `_check_keydown_events`, `_check_keyup_events`

- `pygame.event.get()` returns every event that happened since the last frame: clicks, key presses, window-close requests, etc.
- `pygame.QUIT` is fired when the user clicks the window's close button → we exit cleanly.
- **KEYDOWN** events set ship `moving_*` flags to `True` (continuous movement while held), or fire a bullet for `K_SPACE`, or quit on `K_q`.
- **KEYUP** events set the flags back to `False`, stopping movement when the key is released.

The leading underscore in `_check_events`, `_fire_bullet`, etc. is a Python convention meaning **"intended for internal use"** — these are helper methods, not part of the class's public API.

#### 5. Bullets — `_fire_bullet` and `_update_bullets`

- `_fire_bullet`: only spawn a new bullet if fewer than `bullets_allowed` are on screen. This keeps the game playable instead of letting players spam.
- `_update_bullets`:
  - `self.bullets.update()` — calls `.update()` on **every** sprite in the group. Pygame `Group` does this for us.
  - The for-loop **iterates over a copy** with `self.bullets.copy()` because we mustn't modify a list while iterating over it. Bullets that have flown off the top of the screen (`rect.bottom <= 0`) get removed to free memory.

#### 6. Rendering — `_update_screen`

The order matters — Pygame uses the **painter's algorithm** (later draws cover earlier ones):

1. `screen.fill(...)` — paint the background, erasing the previous frame.
2. Draw bullets.
3. Draw the ship on top.
4. **`pygame.display.flip()`** — swap the off-screen buffer to the visible window. This is what's called *double buffering*; you draw to a hidden surface and "flip" it on screen at once to avoid flicker.

#### 7. The `if __name__ == '__main__':` guard

This block runs only when the file is executed directly (`python alien_invasion.py`), not when the file is imported. It instantiates the game and starts the loop.

### Methods / Concepts used

- **Pygame** initialization, surfaces, event loop, sprite groups.
- **`pygame.time.Clock`** + `tick(60)` for frame-rate control.
- **Composition** — `AlienInvasion` holds a `Ship`, settings, and a sprites group.
- **Helper methods** with leading underscore convention.
- **Painter's algorithm** + `display.flip()` for double-buffered rendering.
- **`if __name__ == '__main__'`** entry-point guard.

---

## Раздел 2: Русский перевод

### Код

```python
import sys

import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()            

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _update_bullets(self):
        """Update position of bullets and get rid of old bullets."""
        # Update bullet positions.
        self.bullets.update()

        # Get rid of bullets that have disappeared.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()

        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game.
    ai = AlienInvasion()
    ai.run_game()
```

### Объяснение

Это **главная точка входа** игры *Alien Invasion*. Это оркестратор: настраивает Pygame, держит игровой цикл и каждый кадр распределяет работу по маленьким приватным методам-помощникам.

#### 1. Импорты

- `sys` — используется только для `sys.exit()`, чтобы корректно завершить программу.
- `pygame` — сторонняя библиотека, лежащая в основе игры (графика, события, звук, время). Установка: `pip install pygame`.
- `Settings`, `Ship`, `Bullet` — соседние модули в той же папке. Разделение игры по файлам позволяет держать каждый класс маленьким и сфокусированным.

#### 2. `__init__` (одноразовая настройка)

Выполняется **один раз** при запуске игры:

| Строка | Назначение |
|---|---|
| `pygame.init()` | Инициализирует все подсистемы Pygame (видео, шрифты, события и т.д.). |
| `pygame.time.Clock()` | Таймер, который держит стабильный FPS. |
| `Settings()` | Создаёт один объект настроек со всеми регулируемыми значениями (размер окна, скорости, цвета). |
| `pygame.display.set_mode((w, h))` | Открывает окно нужного размера и возвращает **`Surface`** для этого окна. Всё, что мы рисуем, попадает на эту поверхность. |
| `pygame.display.set_caption(...)` | Заголовок окна. |
| `Ship(self)` | Создаёт корабль игрока. Передаём `self`, чтобы корабль мог достучаться до экрана, настроек и т.д. |
| `pygame.sprite.Group()` | Пустой контейнер для пуль. `Group` упрощает массовое обновление и отрисовку спрайтов. |

#### 3. Главный цикл — `run_game()`

```python
while True:
    self._check_events()    # 1. читаем ввод
    self.ship.update()      # 2. обновляем состояние
    self._update_bullets()
    self._update_screen()   # 3. перерисовка
    self.clock.tick(60)     # 4. ограничение до 60 FPS
```

Это классический игровой цикл **событие → обновление → отрисовка → сон**. `clock.tick(60)` задерживает программу ровно настолько, чтобы цикл шёл не быстрее 60 раз в секунду — независимо от скорости CPU, ощущения от игры будут одинаковыми на быстрых и медленных машинах.

#### 4. Обработка событий — `_check_events`, `_check_keydown_events`, `_check_keyup_events`

- `pygame.event.get()` возвращает все события с прошлого кадра: клики, нажатия, закрытие окна и т.д.
- `pygame.QUIT` срабатывает по клику на крестик окна → выходим.
- **KEYDOWN** ставит флаги `moving_*` корабля в `True` (плавное движение, пока клавиша зажата), стреляет по `K_SPACE`, выходит по `K_q`.
- **KEYUP** возвращает флаги в `False`, останавливая движение при отпускании.

Подчёркивание перед `_check_events`, `_fire_bullet` и т.д. — соглашение Python, означающее **«для внутреннего использования»**: это вспомогательные методы, не часть публичного API класса.

#### 5. Пули — `_fire_bullet` и `_update_bullets`

- `_fire_bullet`: создаёт пулю, только если на экране меньше `bullets_allowed`. Это сохраняет игру играбельной, а не превращает её в спам.
- `_update_bullets`:
  - `self.bullets.update()` вызывает `.update()` у **каждой** пули в группе. `Group` делает это за нас.
  - Цикл итерируется по **копии** через `self.bullets.copy()`, потому что нельзя менять список, по которому идёт итерация. Пули, улетевшие за верх экрана (`rect.bottom <= 0`), удаляются для экономии памяти.

#### 6. Отрисовка — `_update_screen`

Порядок важен — Pygame использует **алгоритм художника** (последующая отрисовка покрывает предыдущую):

1. `screen.fill(...)` — заливка фона, стирающая прошлый кадр.
2. Отрисовка пуль.
3. Отрисовка корабля сверху.
4. **`pygame.display.flip()`** — выводит готовый «закадровый» буфер на экран. Это **двойная буферизация**: вы рисуете на скрытой поверхности и «переворачиваете» её на экран целиком, чтобы избежать мерцания.

#### 7. Защита `if __name__ == '__main__':`

Этот блок выполняется только при прямом запуске файла (`python alien_invasion.py`), а не при импорте. Он создаёт экземпляр игры и запускает цикл.

### Использованные методы / концепции

- **Pygame**: инициализация, поверхности, цикл событий, группы спрайтов.
- **`pygame.time.Clock`** + `tick(60)` для контроля FPS.
- **Композиция** — `AlienInvasion` содержит `Ship`, настройки и группу спрайтов.
- **Вспомогательные методы** с соглашением о подчёркивании.
- **Алгоритм художника** + `display.flip()` для двойной буферизации.
- Защита точки входа **`if __name__ == '__main__'`**.
