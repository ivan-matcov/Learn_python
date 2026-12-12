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

**Identical to chapter 12's and 13's `bullet.py`.** No changes were needed in chapter 14 — bullet speed is now governed by `Settings.initialize_dynamic_settings()`/`increase_speed()` (read at runtime via `self.settings.bullet_speed`), so the bullet automatically gets faster as the player levels up without any code change here.

For a detailed walkthrough of `Sprite` inheritance, the float-position pattern, and `pygame.draw.rect`, see chapter 12's `bullet.md`.

### Methods / Concepts used

- Same as chapter 12.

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

**Идентичен `bullet.py` из глав 12 и 13.** В главе 14 правок не требовалось — скорость пули теперь управляется через `Settings.initialize_dynamic_settings()`/`increase_speed()` (читается в рантайме как `self.settings.bullet_speed`), так что пуля автоматически ускоряется при повышении уровня без изменений в этом файле.

Подробности про наследование от `Sprite`, паттерн float-позиции и `pygame.draw.rect` — см. `bullet.md` главы 12.

### Использованные методы / концепции

- То же, что в главе 12.
