# alien_invasion.py

## Section 1: English explanation

### Code (final-stage main file)

```python
import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.game_active = True

    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

    # ... event/keydown/keyup handlers (same as chapter 12) ...

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
                self.bullets, self.aliens, True, True)
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
```

### Explanation

This is the **chapter 13 final** version of the main game class. It builds on chapter 12 by adding aliens, fleet movement, collisions, ship lives, and a game-over state. Below I focus on **what's new**.

#### 1. New imports

- `from time import sleep` — used for a brief pause when the player loses a ship, so the game state change feels deliberate.
- `from game_stats import GameStats` — a new class for tracking lives and (later) score.
- `from alien import Alien` — the new alien sprite class.

#### 2. New attributes in `__init__`

- `self.stats = GameStats(self)` — holds the player's `ships_left` count.
- `self.aliens = pygame.sprite.Group()` — empty group for alien sprites; populated by `_create_fleet()`.
- `self.game_active = True` — a flag controlling whether the world is updated. `False` = game over; the loop still runs (so the user can quit), but ship/aliens/bullets no longer move.

#### 3. The main loop, now gated

```python
while True:
    self._check_events()
    if self.game_active:
        self.ship.update()
        self._update_bullets()
        self._update_aliens()
    self._update_screen()
    self.clock.tick(60)
```

Events and rendering always run; **state updates** only run while the game is active. This is the standard pattern for a pause/game-over state.

#### 4. Building the fleet — `_create_fleet` and `_create_alien`

This nested `while` loop fills the screen with a grid of aliens.

```python
alien = Alien(self)                              # one throw-away alien just to measure
alien_width, alien_height = alien.rect.size

current_x, current_y = alien_width, alien_height
while current_y < (screen_height - 3 * alien_height):
    while current_x < (screen_width - 2 * alien_width):
        self._create_alien(current_x, current_y)
        current_x += 2 * alien_width             # spacing = one alien width
    current_x = alien_width                      # carriage return
    current_y += 2 * alien_height                # next row
```

- The outer `while` walks down the screen, leaving 3 alien-heights of empty space at the bottom for the ship.
- The inner `while` fills one row left-to-right.
- Spacing is one alien-width horizontally and one alien-height vertically.

`_create_alien(x, y)` creates one alien, places it at `(x, y)`, and adds it to `self.aliens`.

#### 5. Fleet movement — `_check_fleet_edges`, `_change_fleet_direction`

The classic *Space Invaders* fleet motion:
- Every frame each alien drifts horizontally (`alien.update()` does this).
- If **any** alien touches a screen edge, the entire fleet drops down one step and reverses direction.

```python
self.settings.fleet_direction *= -1   # 1 → -1 → 1 → ...
```

Multiplying by `-1` is a clean way to flip a direction flag.

#### 6. Collisions — `pygame.sprite.groupcollide`

```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
```

This Pygame helper checks every bullet against every alien:
- The two `True` arguments mean: **delete bullet on collision**, **delete alien on collision** (a.k.a. "destroy both"). If you wanted bullets to survive, the first would be `False`.
- It returns a dict mapping bullets that collided to the lists of aliens they hit (useful for scoring later).

The check `if not self.aliens:` uses the **truthiness of an empty group** — if the fleet is wiped out, clear leftover bullets and spawn a fresh fleet.

#### 7. Ship-alien collision — `pygame.sprite.spritecollideany`

```python
if pygame.sprite.spritecollideany(self.ship, self.aliens):
    self._ship_hit()
```

`spritecollideany` returns the first sprite from the group that collides with the given sprite (or `None`). Truthy result = ship is hit.

#### 8. The `_ship_hit` cleanup routine

When the ship is hit, or an alien reaches the bottom:
1. Decrement `ships_left`.
2. Empty bullets and aliens.
3. Recreate the fleet, recenter the ship.
4. `sleep(0.5)` — brief pause so the player notices what happened.
5. If `ships_left == 0`, set `self.game_active = False` to end the game.

#### 9. Aliens reaching the bottom — `_check_aliens_bottom`

Iterates aliens; the first one whose `rect.bottom >= screen_height` triggers `_ship_hit()` (the alien was treated as if it landed on the ship).

#### 10. `aliens.draw(self.screen)`

Pygame's `Group.draw(surface)` blits **every sprite in the group** in one call — much shorter than a manual loop.

### Methods / Concepts used

- **`pygame.sprite.Group`** for aliens.
- **Nested loops** for grid generation.
- **`pygame.sprite.groupcollide`** and **`pygame.sprite.spritecollideany`** for collisions.
- **`from time import sleep`** for a small pause.
- **State flag `game_active`** to stop world updates on game over.
- **Direction flag flipping** with `*= -1`.

---

## Раздел 2: Русский перевод

### Код (главный файл финальной стадии)

```python
import sys
from time import sleep

import pygame

from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.game_active = True

    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)

    # ... обработчики событий (как в главе 12) ...

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
                self.bullets, self.aliens, True, True)
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
```

### Объяснение

Это **финальная версия главы 13** главного игрового класса. Она наращивается поверх главы 12 — добавлены пришельцы, движение флота, коллизии, жизни корабля и состояние «game over». Ниже акцент на том, **что нового**.

#### 1. Новые импорты

- `from time import sleep` — короткая пауза при потере корабля, чтобы смена состояния ощущалась.
- `from game_stats import GameStats` — новый класс для статистики (жизни, позже — счёт).
- `from alien import Alien` — новый класс пришельца.

#### 2. Новые атрибуты в `__init__`

- `self.stats = GameStats(self)` — хранит `ships_left`.
- `self.aliens = pygame.sprite.Group()` — пустая группа спрайтов; заполняется `_create_fleet()`.
- `self.game_active = True` — флаг, контролирующий обновление мира. `False` = game over; цикл продолжает крутиться (чтобы можно было выйти), но корабль/пришельцы/пули не двигаются.

#### 3. Главный цикл, теперь с условием

```python
while True:
    self._check_events()
    if self.game_active:
        self.ship.update()
        self._update_bullets()
        self._update_aliens()
    self._update_screen()
    self.clock.tick(60)
```

События и отрисовка идут всегда; **обновления состояния** только пока игра активна. Стандартный паттерн для паузы / game over.

#### 4. Построение флота — `_create_fleet` и `_create_alien`

Вложенный `while` заполняет экран сеткой пришельцев.

```python
alien = Alien(self)                              # одноразовый — чтобы померить размер
alien_width, alien_height = alien.rect.size

current_x, current_y = alien_width, alien_height
while current_y < (screen_height - 3 * alien_height):
    while current_x < (screen_width - 2 * alien_width):
        self._create_alien(current_x, current_y)
        current_x += 2 * alien_width             # промежуток = ширина пришельца
    current_x = alien_width                      # «возврат каретки»
    current_y += 2 * alien_height                # следующая строка
```

- Внешний `while` идёт вниз по экрану, оставляя снизу 3 высоты пришельца под корабль.
- Внутренний `while` заполняет одну строку слева направо.
- Промежутки — одна ширина по горизонтали и одна высота по вертикали.

`_create_alien(x, y)` создаёт пришельца, ставит его в позицию и добавляет в `self.aliens`.

#### 5. Движение флота — `_check_fleet_edges`, `_change_fleet_direction`

Классическое движение флота из *Space Invaders*:
- Каждый кадр каждый пришелец сдвигается по горизонтали (это делает `alien.update()`).
- Если **хоть один** пришелец касается края экрана, весь флот опускается на шаг вниз и меняет направление.

```python
self.settings.fleet_direction *= -1   # 1 → -1 → 1 → ...
```

Умножение на `-1` — чистый способ инвертировать флаг направления.

#### 6. Коллизии — `pygame.sprite.groupcollide`

```python
collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
```

Хелпер Pygame проверяет каждую пулю против каждого пришельца:
- Два `True` означают: **удалить пулю при столкновении**, **удалить пришельца при столкновении** (т.е. «оба гибнут»). Если бы пуля должна была выживать, первый был бы `False`.
- Возвращает словарь: пули → список пришельцев, в кого они попали (полезно для подсчёта очков).

Проверка `if not self.aliens:` использует **истинность пустой группы** — если флот уничтожен, очищаем пули и создаём новый флот.

#### 7. Коллизия корабля с пришельцем — `pygame.sprite.spritecollideany`

```python
if pygame.sprite.spritecollideany(self.ship, self.aliens):
    self._ship_hit()
```

`spritecollideany` возвращает первого спрайта из группы, столкнувшегося с данным (или `None`). Правдивый результат = корабль подбит.

#### 8. Процедура `_ship_hit`

Когда корабль подбит или пришелец достиг низа:
1. Уменьшаем `ships_left`.
2. Очищаем пули и пришельцев.
3. Пересоздаём флот, центрируем корабль.
4. `sleep(0.5)` — пауза, чтобы игрок успел заметить.
5. Если `ships_left == 0`, ставим `self.game_active = False`.

#### 9. Пришельцы у нижнего края — `_check_aliens_bottom`

Перебираем пришельцев; первый, у которого `rect.bottom >= screen_height`, вызывает `_ship_hit()` (как будто он приземлился).

#### 10. `aliens.draw(self.screen)`

`Group.draw(surface)` Pygame отрисовывает **все спрайты группы** одним вызовом — короче ручного цикла.

### Использованные методы / концепции

- **`pygame.sprite.Group`** для пришельцев.
- **Вложенные циклы** для генерации сетки.
- **`pygame.sprite.groupcollide`** и **`pygame.sprite.spritecollideany`** для коллизий.
- **`from time import sleep`** для паузы.
- **Флаг состояния `game_active`** для остановки обновлений при game over.
- Инверсия направления через `*= -1`.
