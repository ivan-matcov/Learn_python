# alien.py

## Section 1: English explanation

### Code

```python
import pygame

from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
```

### Explanation

**Identical to chapter 13's `alien.py`.** Same approach: load the BMP, store a float-position, check edges, move per frame using `alien_speed * fleet_direction`.

The cool thing is: in chapter 14 the game speeds up at every level via `Settings.increase_speed()` — but the **alien class itself didn't need to change**. Because `update()` reads `self.settings.alien_speed` fresh each frame, just bumping the value in `Settings` is enough; every alien automatically moves faster on the next frame.

This is the payoff of routing all dynamic numbers through `Settings`: gameplay tuning becomes a one-line change.

For the detailed walkthrough (Sprite inheritance, edge-detection, speed×direction pattern), see chapter 13's `alien.md`.

### Methods / Concepts used

- Same as chapter 13.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame

from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
```

### Объяснение

**Идентичен `alien.py` главы 13.** Тот же подход: загружаем BMP, храним float-позицию, проверяем края, двигаемся каждый кадр через `alien_speed * fleet_direction`.

Самое интересное: в главе 14 игра ускоряется на каждом уровне через `Settings.increase_speed()` — но **сам класс пришельца менять не пришлось**. Поскольку `update()` каждый кадр заново читает `self.settings.alien_speed`, достаточно поднять значение в `Settings` — и все пришельцы тут же поедут быстрее.

Это и есть выигрыш от маршрутизации всех динамических чисел через `Settings`: тюнинг геймплея превращается в правку одной строки.

Подробности (наследование от `Sprite`, проверка краёв, паттерн скорость×направление) — см. `alien.md` главы 13.

### Использованные методы / концепции

- То же, что в главе 13.
