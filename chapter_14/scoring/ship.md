# ship.py

## Section 1: English explanation

### Code

```python
import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image and get its rect.
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        """Update the ship's position based on movement flags."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)
```

### Explanation

The chapter 13 `Ship` class with **one important new line**: it now inherits from `pygame.sprite.Sprite`.

#### What changed?

```python
from pygame.sprite import Sprite

class Ship(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        ...
```

Two consequences:
1. The class declaration is now `class Ship(Sprite):` instead of `class Ship:`.
2. `__init__` calls `super().__init__()` first — required by `Sprite`.

#### Why was this change necessary?

Because `Scoreboard.prep_ships()` builds a `pygame.sprite.Group` of `Ship` instances to display remaining lives:

```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_game)
    ...
    self.ships.add(ship)
```

`Group.add(sprite)` requires the object to be a `Sprite`. Without inheritance, you'd get a `TypeError` at runtime.

This is a perfect real-world example of how **a small change in one file (subclassing `Sprite`) enables a much bigger feature in another (the lives display in `Scoreboard`)**. As programs grow, designs evolve — a class that started life as "just my ship" becomes "any ship-shaped sprite I want to put in groups."

#### Everything else is unchanged

For details on `center_ship()`, the `update()` movement bounds, `blitme()`, the float-position pattern, and the rect anchoring — see chapter 12's and chapter 13's `ship.md`.

### Methods / Concepts used

- New: **inherits from `pygame.sprite.Sprite`** with mandatory `super().__init__()` so instances can live in a `Group`.
- Otherwise unchanged from chapter 13.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """A class to manage the ship."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self):
        self.screen.blit(self.image, self.rect)
```

### Объяснение

Класс `Ship` из главы 13 с **одной важной новой строкой**: теперь он наследуется от `pygame.sprite.Sprite`.

#### Что изменилось?

```python
from pygame.sprite import Sprite

class Ship(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        ...
```

Два следствия:
1. Объявление теперь `class Ship(Sprite):` вместо `class Ship:`.
2. В `__init__` сначала вызывается `super().__init__()` — обязательно для `Sprite`.

#### Зачем это понадобилось?

Потому что `Scoreboard.prep_ships()` собирает `pygame.sprite.Group` из экземпляров `Ship` для отображения жизней:

```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_game)
    ...
    self.ships.add(ship)
```

`Group.add(sprite)` требует, чтобы объект был `Sprite`. Без наследования будет `TypeError` во время выполнения.

Прекрасный реальный пример того, как **маленькое изменение в одном файле (наследование от `Sprite`) включает гораздо большую фичу в другом (отображение жизней в `Scoreboard`)**. По мере роста программы дизайн эволюционирует — класс, начинавшийся как «просто мой корабль», становится «любым корабль-образным спрайтом, который я хочу класть в группы».

#### Остальное — без изменений

Подробности про `center_ship()`, ограничения движения в `update()`, `blitme()`, паттерн float-позиции и якоря rect — см. `ship.md` глав 12 и 13.

### Использованные методы / концепции

- Новое: **наследование от `pygame.sprite.Sprite`** с обязательным `super().__init__()`, чтобы экземпляры могли жить в `Group`.
- В остальном без изменений с главы 13.
