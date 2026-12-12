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

This is the chapter 12 `Ship` class with **one new method**: `center_ship()`.

`center_ship()` is called from `_ship_hit()` after the player loses a ship. It restores the ship to the bottom-center of the screen and **also resets `self.x`** so the float-position pattern doesn't desync from the rect.

```python
def center_ship(self):
    self.rect.midbottom = self.screen_rect.midbottom
    self.x = float(self.rect.x)
```

That second line is the easy-to-miss part. If you only set `rect.midbottom` and forgot to update `self.x`, the next call to `update()` would pull the ship right back to wherever it was before, because `update()` writes `self.rect.x = self.x`.

For the rest of the class — image loading, rect anchors, the float-position trick, `update()` with bounds, and `blitme()` — see chapter 12's `ship.md`.

### Methods / Concepts used

- New: **`center_ship()`** — proper reset that updates **both** `rect` and `self.x`.
- Rest unchanged from chapter 12.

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

### Объяснение

Это `Ship` из главы 12 с **одним новым методом** — `center_ship()`.

`center_ship()` вызывается из `_ship_hit()` после потери корабля. Возвращает корабль к нижнему центру экрана и **также сбрасывает `self.x`**, чтобы паттерн float-позиции не рассинхронился с rect-ом.

```python
def center_ship(self):
    self.rect.midbottom = self.screen_rect.midbottom
    self.x = float(self.rect.x)
```

Вторая строка — то, что легко упустить. Если установить только `rect.midbottom` и забыть обновить `self.x`, следующий вызов `update()` вернёт корабль туда, где он был, потому что `update()` пишет `self.rect.x = self.x`.

Остальное — загрузка картинки, якоря rect, трюк float-позиции, `update()` с ограничениями и `blitme()` — см. `ship.md` главы 12.

### Использованные методы / концепции

- Новое: **`center_ship()`** — корректный сброс, обновляющий **и** `rect`, **и** `self.x`.
- Остальное — без изменений с главы 12.
