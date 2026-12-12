# bullet.py

## Section 1: English explanation

### Code

```python
import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_game):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Create a bullet rect at (0, 0) and then set correct position.
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
            self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's position as a float.
        self.y = float(self.rect.y)

    def update(self):
        """Move the bullet up the screen."""
        # Update the exact position of the bullet.
        self.y -= self.settings.bullet_speed
        # Update the rect position.
        self.rect.y = self.y

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)
```

### Explanation

This class represents a single bullet. Unlike the ship, bullets aren't loaded from an image file — they're just **filled rectangles drawn directly on the screen**.

#### Inheritance: `Bullet(Sprite)`

```python
from pygame.sprite import Sprite

class Bullet(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        ...
```

`Sprite` is Pygame's lightweight base class. By inheriting from it, every bullet can be added to a **`Group`** (which `AlienInvasion` does in `self.bullets = pygame.sprite.Group()`). The `Group` then provides:
- `group.update()` — calls `update()` on every sprite.
- `group.add(sprite)`, `group.remove(sprite)`.
- Convenient collision-detection helpers (used in chapter 13).

The `super().__init__()` call is **required** — `Sprite`'s constructor sets up internal bookkeeping that the group methods depend on. Forgetting it leads to subtle bugs.

#### Building the rect from scratch

Because there's no image file, the bullet creates its rect by hand:

```python
self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
self.rect.midtop = ai_game.ship.rect.midtop
```

- `pygame.Rect(x, y, width, height)` — make a rect at `(0, 0)` with the configured size.
- Then set `rect.midtop = ai_game.ship.rect.midtop` — align the **top center** of the bullet with the **top center** of the ship. This is exactly where you'd expect a bullet to spawn: out of the ship's nose.

This is a perfect example of why Rect's named anchor properties are so useful — one assignment positions the bullet exactly where it should be, with no manual math.

#### Float-position pattern, again

Just like the ship, the bullet stores its precise vertical position in `self.y` as a float, and copies it to `self.rect.y` after each update. This lets `bullet_speed = 2.0` (or any float) work smoothly.

#### `update()` — moving up

```python
self.y -= self.settings.bullet_speed
self.rect.y = self.y
```

`y` decreases because in Pygame, **`y = 0` is the top of the window** and `y` grows downward. So "moving up the screen" means subtracting from `y`.

The `AlienInvasion._update_bullets()` method calls `self.bullets.update()`, which calls this `update()` on every bullet sprite, then removes any whose `rect.bottom <= 0` (bullets that have gone off the top).

#### `draw_bullet()` — drawing without an image

```python
pygame.draw.rect(self.screen, self.color, self.rect)
```

`pygame.draw.rect(surface, color, rect)` fills the given rect with a flat color. That's how the bullet appears on screen — a thin dark gray rectangle (`bullet_color = (60, 60, 60)`, `width=3`, `height=15`).

This pattern (procedural drawing) is much faster to set up than using image files for simple shapes.

### Methods / Concepts used

- **Inheritance from `pygame.sprite.Sprite`**, with mandatory `super().__init__()`.
- **`pygame.Rect(...)`** to build a rect from scratch.
- **Rect anchor alignment** (`midtop = ...`).
- **Float-position pattern** (same as the ship).
- **`pygame.draw.rect`** for filled-rectangle drawing without an image.
- **Pygame coordinate system** — y grows downward.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_game):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        # Create a bullet rect at (0, 0) and then set correct position.
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
            self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        # Store the bullet's position as a float.
        self.y = float(self.rect.y)

    def update(self):
        """Move the bullet up the screen."""
        # Update the exact position of the bullet.
        self.y -= self.settings.bullet_speed
        # Update the rect position.
        self.rect.y = self.y

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)
```

### Объяснение

Этот класс представляет одну пулю. В отличие от корабля, пули не грузятся из файла-картинки — это просто **закрашенные прямоугольники, рисуемые прямо на экране**.

#### Наследование: `Bullet(Sprite)`

```python
from pygame.sprite import Sprite

class Bullet(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        ...
```

`Sprite` — лёгкий базовый класс Pygame. Наследуясь от него, каждая пуля может быть добавлена в **`Group`** (что и делает `AlienInvasion` в `self.bullets = pygame.sprite.Group()`). `Group` предоставляет:
- `group.update()` — вызывает `update()` у каждого спрайта.
- `group.add(sprite)`, `group.remove(sprite)`.
- Удобные хелперы коллизий (используются в главе 13).

Вызов `super().__init__()` **обязателен** — конструктор `Sprite` настраивает внутренние структуры, от которых зависят методы группы. Забыть его — получить хитрые баги.

#### Построение rect-а вручную

Поскольку файла-изображения нет, пуля создаёт rect руками:

```python
self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
self.rect.midtop = ai_game.ship.rect.midtop
```

- `pygame.Rect(x, y, width, height)` — создаёт rect в `(0, 0)` с заданным размером.
- Затем `rect.midtop = ai_game.ship.rect.midtop` — совмещает **середину верха** пули с **серединой верха** корабля. Именно там и должна появиться пуля: из «носа» корабля.

Прекрасный пример того, насколько полезны именованные «якоря» Rect — одно присваивание ставит пулю точно куда нужно, без ручных вычислений.

#### Снова паттерн float-позиции

Как и корабль, пуля хранит точную вертикальную позицию во `float`-овом `self.y`, и копирует её в `self.rect.y` после каждого обновления. Это позволяет `bullet_speed = 2.0` (или любому float) работать плавно.

#### `update()` — движение вверх

```python
self.y -= self.settings.bullet_speed
self.rect.y = self.y
```

`y` уменьшается, потому что в Pygame **`y = 0` — это верх окна**, и `y` растёт вниз. Поэтому «движение вверх» — это вычитание из `y`.

Метод `AlienInvasion._update_bullets()` вызывает `self.bullets.update()`, который вызывает этот `update()` у каждой пули, а затем удаляет те, у которых `rect.bottom <= 0` (пули, ушедшие за верх).

#### `draw_bullet()` — отрисовка без картинки

```python
pygame.draw.rect(self.screen, self.color, self.rect)
```

`pygame.draw.rect(surface, color, rect)` заливает данный rect плоским цветом. Так пуля и появляется на экране — тонкий тёмно-серый прямоугольник (`bullet_color = (60, 60, 60)`, `width=3`, `height=15`).

Этот паттерн (процедурная отрисовка) гораздо проще в настройке, чем картинки для простых фигур.

### Использованные методы / концепции

- **Наследование от `pygame.sprite.Sprite`** с обязательным `super().__init__()`.
- **`pygame.Rect(...)`** для построения rect-а с нуля.
- **Выравнивание по якорю Rect** (`midtop = ...`).
- **Паттерн float-позиции** (как у корабля).
- **`pygame.draw.rect`** — отрисовка закрашенного прямоугольника без картинки.
- **Система координат Pygame** — `y` растёт вниз.
