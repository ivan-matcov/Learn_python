# alien.py

## Section 1: English explanation

### Code

```python
import pygame

from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Load the alien image and set its rect attribute.
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the alien right or left."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
```

### Explanation

The new sprite class for chapter 13. An `Alien` is a small flying enemy. Many aliens together form the **fleet**, managed by `pygame.sprite.Group()` in `AlienInvasion`.

#### Same patterns as `Ship` and `Bullet`

- Inherits from `pygame.sprite.Sprite` (so it can live in a `Group`).
- `super().__init__()` is required.
- Loads its image with `pygame.image.load(...)`.
- Uses the **float-position pattern** for sub-pixel horizontal movement (`self.x` is a float, `self.rect.x` is the rounded integer drawn on screen).

#### Initial position

```python
self.rect.x = self.rect.width
self.rect.y = self.rect.height
```

This sets the alien at one alien-width from the left edge and one alien-height from the top — a default starting position. The `_create_alien(x, y)` method in `AlienInvasion` overrides this to place each alien on the grid.

#### `check_edges()` — at the screen border?

```python
return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
```

Returns `True` if **either** edge of the alien has touched **either** edge of the screen. `AlienInvasion._check_fleet_edges()` polls every alien and calls `_change_fleet_direction()` on the first hit.

This is how a single alien acts as a "scout" for the whole fleet — it doesn't matter which alien hits the edge, the entire fleet still drops and reverses.

#### `update()` — combined speed and direction

```python
self.x += self.settings.alien_speed * self.settings.fleet_direction
```

A clever one-liner:
- `alien_speed` is a positive number like `1.0`.
- `fleet_direction` is `1` (right) or `-1` (left).
- Their product is a signed velocity in pixels per frame.

When `_change_fleet_direction()` flips the global `fleet_direction`, **every alien immediately starts moving the other way** on the next frame — no per-alien state needed.

### Methods / Concepts used

- **Inheritance from `pygame.sprite.Sprite`**.
- **Float-position pattern**.
- **`check_edges()`** as a per-sprite probe; the parent class polls all of them.
- **Speed × direction** for clean reversible motion via shared settings.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame

from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the alien right or left."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
```

### Объяснение

Новый класс спрайта в главе 13. `Alien` — небольшой летающий враг. Множество пришельцев вместе образуют **флот**, управляемый `pygame.sprite.Group()` в `AlienInvasion`.

#### Те же паттерны, что у `Ship` и `Bullet`

- Наследуется от `pygame.sprite.Sprite` (чтобы жить в `Group`).
- `super().__init__()` обязателен.
- Картинка через `pygame.image.load(...)`.
- **Паттерн float-позиции** для субпиксельного горизонтального движения (`self.x` — float, `self.rect.x` — округлённое целое для отрисовки).

#### Начальная позиция

```python
self.rect.x = self.rect.width
self.rect.y = self.rect.height
```

Устанавливает пришельца в одну ширину от левого края и одну высоту от верха — стартовая дефолтная позиция. Метод `_create_alien(x, y)` в `AlienInvasion` переопределяет её, расставляя пришельцев по сетке.

#### `check_edges()` — на краю экрана?

```python
return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
```

Возвращает `True`, если **любой** край пришельца касается **любого** края экрана. `AlienInvasion._check_fleet_edges()` опрашивает всех пришельцев и при первом срабатывании вызывает `_change_fleet_direction()`.

Так один пришелец становится «разведчиком» для всего флота — не важно, какой из них достиг края, весь флот опускается и разворачивается.

#### `update()` — скорость и направление вместе

```python
self.x += self.settings.alien_speed * self.settings.fleet_direction
```

Хитрая короткая строка:
- `alien_speed` — положительное число вроде `1.0`.
- `fleet_direction` — `1` (вправо) или `-1` (влево).
- Их произведение — знаковая скорость в пикселях на кадр.

Когда `_change_fleet_direction()` переключает глобальный `fleet_direction`, **все пришельцы тут же поедут в обратную сторону** на следующем кадре — без хранения направления у каждого отдельно.

### Использованные методы / концепции

- **Наследование от `pygame.sprite.Sprite`**.
- **Паттерн float-позиции**.
- **`check_edges()`** как проверка для одного спрайта; родительский класс опрашивает их все.
- **Скорость × направление** для чистого обратимого движения через общие настройки.
