# bullet.py

## Section 1: English explanation

### Code

```python
import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
            self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
```

### Explanation

**Identical to chapter 12's `bullet.py`.** No changes were needed in chapter 13 — the bullet class already inherits from `Sprite`, which is enough for `pygame.sprite.groupcollide()` to work with bullets and aliens together.

For a detailed walkthrough (Sprite inheritance, the float-position pattern, `pygame.draw.rect`), see chapter 12's `bullet.md`.

### Methods / Concepts used

- Same as chapter 12's `bullet.md`.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """A class to manage bullets fired from the ship."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
            self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
```

### Объяснение

**Идентичен `bullet.py` главы 12.** В главе 13 правок не потребовалось — класс уже наследуется от `Sprite`, чего достаточно, чтобы `pygame.sprite.groupcollide()` работал с пулями и пришельцами.

Подробное описание (наследование от `Sprite`, паттерн float-позиции, `pygame.draw.rect`) — см. `bullet.md` главы 12.

### Использованные методы / концепции

- То же, что в `bullet.md` главы 12.
