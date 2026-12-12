# ship.py

## Section 1: English explanation

### Code

```python
import pygame


class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image and get its rect.
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ship's exact horizontal position.
        self.x = float(self.rect.x)

        # Movement flags; start with a ship that's not moving.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Update the ship's position based on movement flags."""
        # Update the ship's x value, not the rect.
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
            
        # Update rect object from self.x.
        self.rect.x = self.x

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)
```

### Explanation

The ship class manages the player's spacecraft — its image, position, and movement.

#### Why pass `ai_game` into `__init__`?

Notice the ship doesn't take `screen` and `settings` as separate parameters. Instead it takes the parent **`AlienInvasion` instance** and pulls out what it needs:

```python
self.screen = ai_game.screen
self.settings = ai_game.settings
self.screen_rect = ai_game.screen.get_rect()
```

This is a deliberate design choice. As the game grows, the ship may need access to lots of game-wide objects — passing one `ai_game` reference is cleaner than adding parameter after parameter.

#### Image and rect

- **`pygame.image.load('images/ship.bmp')`** — load the BMP image into a `Surface`. The `images/` folder must exist next to the script.
- **`self.rect = self.image.get_rect()`** — every Pygame `Surface` has a bounding rectangle (`Rect`). The Rect is what we'll move and use to detect collisions; the image gets blitted at the rect's position.

#### Convenient `rect` properties

`Rect` has many handy attributes that make positioning intuitive:

| Attribute | Meaning |
|---|---|
| `top`, `bottom`, `left`, `right` | Edge coordinates. |
| `center`, `centerx`, `centery` | Center point. |
| `midtop`, `midbottom`, `midleft`, `midright` | Middle of an edge. |
| `topleft`, `topright`, `bottomleft`, `bottomright` | Corner points. |
| `x`, `y` | Top-left corner (same as `topleft`). |

The line `self.rect.midbottom = self.screen_rect.midbottom` aligns the ship's bottom-center to the screen's bottom-center — so the ship starts at the bottom middle, exactly where you want it.

#### The float-position trick

Pygame `Rect` coordinates are **integers**. If `ship_speed` is `1.5`, you can't add it to an integer rect — `rect.x + 1.5` would either round (losing motion) or error.

The fix:

```python
self.x = float(self.rect.x)         # accurate float position
...
self.x += self.settings.ship_speed  # update the float
self.rect.x = self.x                # assign back; Pygame truncates to int
```

The float `self.x` accumulates the true position; the integer rect is updated each frame from it. This lets you have any speed you want, including non-integer ones.

#### `update()` — movement with bounds

Each frame, the main loop calls `ship.update()`. The two `if`s check the movement flags **and** that the ship hasn't reached the screen edge — preventing the ship from sliding off.

Note both `if`s are independent (not `if/elif`): if both keys are held simultaneously, the additions cancel and the ship stops, which feels right.

#### `blitme()` — drawing

`screen.blit(image, rect)` copies the image's pixels onto the screen surface at the rect's position. The word "blit" is short for *block transfer*.

### Methods / Concepts used

- **Pygame `Surface` + `Rect`** — image and its bounding box.
- **Rect's positional shortcuts** — `midbottom`, `right`, etc.
- **Float-position pattern** — accurate movement on an integer grid.
- **Composition via `ai_game`** for shared resources.
- **`Surface.blit`** for drawing.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame


class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image and get its rect.
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store a float for the ship's exact horizontal position.
        self.x = float(self.rect.x)

        # Movement flags; start with a ship that's not moving.
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Update the ship's position based on movement flags."""
        # Update the ship's x value, not the rect.
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
            
        # Update rect object from self.x.
        self.rect.x = self.x

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)
```

### Объяснение

Класс корабля управляет космическим кораблём игрока — его изображением, позицией и движением.

#### Зачем передавать `ai_game` в `__init__`?

Обратите внимание: корабль не принимает `screen` и `settings` как отдельные параметры. Вместо этого он принимает родительский **экземпляр `AlienInvasion`** и достаёт нужное:

```python
self.screen = ai_game.screen
self.settings = ai_game.settings
self.screen_rect = ai_game.screen.get_rect()
```

Это сознательное решение. По мере роста игры кораблю понадобится доступ к множеству глобальных объектов — передавать одну ссылку `ai_game` чище, чем добавлять параметр за параметром.

#### Изображение и rect

- **`pygame.image.load('images/ship.bmp')`** — загружает BMP-изображение в `Surface`. Папка `images/` должна быть рядом со скриптом.
- **`self.rect = self.image.get_rect()`** — у каждого `Surface` Pygame есть ограничивающий прямоугольник (`Rect`). Именно его мы будем двигать и использовать для коллизий; картинка отрисовывается в позиции rect-а.

#### Удобные свойства `rect`

У `Rect` много удобных атрибутов, делающих позиционирование интуитивным:

| Атрибут | Значение |
|---|---|
| `top`, `bottom`, `left`, `right` | Координаты сторон. |
| `center`, `centerx`, `centery` | Центральная точка. |
| `midtop`, `midbottom`, `midleft`, `midright` | Середина стороны. |
| `topleft`, `topright`, `bottomleft`, `bottomright` | Угловые точки. |
| `x`, `y` | Верхний левый угол (то же, что `topleft`). |

Строка `self.rect.midbottom = self.screen_rect.midbottom` совмещает середину низа корабля с серединой низа экрана — так корабль стартует прямо снизу-по-центру.

#### Трюк с float-позицией

Координаты `Rect` в Pygame — **целые**. Если `ship_speed` равно `1.5`, его нельзя прибавить к целочисленной координате rect-а — `rect.x + 1.5` либо округлится (теряя движение), либо упадёт.

Решение:

```python
self.x = float(self.rect.x)         # точная float-позиция
...
self.x += self.settings.ship_speed  # обновляем float
self.rect.x = self.x                # присваиваем обратно; Pygame усекает до int
```

Float `self.x` копит точную позицию; целочисленный rect обновляется из неё каждый кадр. Это позволяет задавать любую скорость, в том числе нецелую.

#### `update()` — движение с ограничениями

Каждый кадр главный цикл вызывает `ship.update()`. Два `if` проверяют флаги движения **и** что корабль не дошёл до края экрана — чтобы корабль не уехал за пределы.

Заметьте, оба `if` независимы (не `if/elif`): при одновременном зажатии обеих клавиш сложение и вычитание сократятся, и корабль остановится — это ощущается естественно.

#### `blitme()` — отрисовка

`screen.blit(image, rect)` копирует пиксели картинки на поверхность экрана в позицию rect-а. Слово «blit» — сокращение от *block transfer*.

### Использованные методы / концепции

- **Pygame `Surface` + `Rect`** — изображение и его ограничивающий прямоугольник.
- **Позиционные шорткаты `Rect`** — `midbottom`, `right` и т.д.
- **Паттерн float-позиции** — точное движение на целой сетке.
- **Композиция через `ai_game`** для общих ресурсов.
- **`Surface.blit`** для отрисовки.
