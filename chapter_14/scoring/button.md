# button.py

## Section 1: English explanation

### Code

```python
import pygame.font


class Button:
    """A class to build buttons for the game."""

    def __init__(self, ai_game, msg):
        """Initialize button attributes."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties of the button.
        self.width, self.height = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        # Build the button's rect object and center it.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # The button message needs to be prepped only once.
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Turn msg into a rendered image and center text on the button."""
        self.msg_image = self.font.render(msg, True, self.text_color,
                self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw blank button and then draw message."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)
```

### Explanation

A new, **reusable** class for clickable text buttons. Constructed once with a label string and drawn each frame the game wants to show it.

#### `pygame.font.SysFont(None, 48)`

- `pygame.font` is the text-rendering submodule of Pygame.
- `SysFont(name, size)` returns a system font. Passing `None` for the name uses Pygame's default font — a portable choice that works on every OS without needing a `.ttf` file in your project.
- `48` is the font size in pixels.

#### Building the rect

```python
self.rect = pygame.Rect(0, 0, self.width, self.height)
self.rect.center = self.screen_rect.center
```

A 200×50 rectangle centered on the screen. **Order matters** — first build the rect at the origin (size matters but position is a placeholder), then move it to the center via the `center` attribute.

#### `_prep_msg` — text → image

Pygame doesn't draw text directly. You must first **render** a string into a `Surface` (an image) with `font.render(text, antialias, fg_color, bg_color)`:

| Argument | Meaning |
|---|---|
| `msg` | The text. |
| `True` | Antialiasing — smooth edges. |
| `self.text_color` | Foreground color — white. |
| `self.button_color` | Background color — same green as the button, so the text image blends in seamlessly. |

We then center the resulting `msg_image_rect` on the button's `rect`. The message is prepared **once** in `__init__` because the button text never changes.

(For dynamic text — like the score — you re-render every time the value changes. That's exactly what `Scoreboard.prep_score` does.)

#### `draw_button` — two-step rendering

```python
self.screen.fill(self.button_color, self.rect)        # 1. green rectangle
self.screen.blit(self.msg_image, self.msg_image_rect) # 2. white text on top
```

`screen.fill(color, rect)` fills only the given rect (not the whole screen) with the color. Then we blit the text image on top.

#### Why is this class reusable?

You can create as many buttons as you want — for "Play", "Pause", "Difficulty: Hard", etc. — by passing different `msg` strings:

```python
self.play_button = Button(self, "Play")
self.quit_button = Button(self, "Quit")
```

You'd want to extend it slightly to support different positions and colors per instance, but the foundation is here.

### Methods / Concepts used

- **`pygame.font.SysFont`** — load a system font.
- **`font.render(text, AA, fg, bg)`** — text → `Surface`.
- **`screen.fill(color, rect)`** — paint a sub-rectangle.
- **`Rect.center`** for centered positioning.
- **Reusable UI class** parameterized by message.

---

## Раздел 2: Русский перевод

### Код

```python
import pygame.font


class Button:
    """A class to build buttons for the game."""

    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width, self.height = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        self.msg_image = self.font.render(msg, True, self.text_color,
                self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)
```

### Объяснение

Новый **переиспользуемый** класс кнопок с текстом. Создаётся один раз с надписью и отрисовывается каждый кадр, когда игре нужно её показать.

#### `pygame.font.SysFont(None, 48)`

- `pygame.font` — подмодуль Pygame для отрисовки текста.
- `SysFont(name, size)` возвращает системный шрифт. `None` в качестве имени — использовать дефолтный шрифт Pygame, переносимый выбор: работает на любой ОС без `.ttf`-файла в проекте.
- `48` — размер шрифта в пикселях.

#### Построение rect-а

```python
self.rect = pygame.Rect(0, 0, self.width, self.height)
self.rect.center = self.screen_rect.center
```

Прямоугольник 200×50 в центре экрана. **Порядок важен** — сначала задаём rect в начале координат (важен размер; позиция — заглушка), потом перемещаем в центр через атрибут `center`.

#### `_prep_msg` — текст → картинка

Pygame не рисует текст напрямую. Сначала надо **отрендерить** строку в `Surface` (изображение) через `font.render(text, antialias, fg_color, bg_color)`:

| Аргумент | Значение |
|---|---|
| `msg` | Текст. |
| `True` | Сглаживание — мягкие края. |
| `self.text_color` | Цвет переднего плана — белый. |
| `self.button_color` | Цвет фона — тот же зелёный, что и у кнопки, чтобы картинка текста бесшовно ложилась. |

Затем центрируем получившийся `msg_image_rect` относительно `rect` кнопки. Сообщение готовится **один раз** в `__init__`, потому что текст кнопки не меняется.

(Для динамического текста — счёта — перерисовываем каждый раз при изменении значения. Этим и занимается `Scoreboard.prep_score`.)

#### `draw_button` — отрисовка в два шага

```python
self.screen.fill(self.button_color, self.rect)        # 1. зелёный прямоугольник
self.screen.blit(self.msg_image, self.msg_image_rect) # 2. белый текст сверху
```

`screen.fill(color, rect)` заливает не весь экран, а только указанный rect. Затем отрисовывается картинка текста сверху.

#### Почему класс переиспользуемый?

Можно создавать сколько угодно кнопок — «Play», «Pause», «Сложность: Hard» и т.д., передавая разные `msg`:

```python
self.play_button = Button(self, "Play")
self.quit_button = Button(self, "Quit")
```

Чтобы поддержать разные позиции и цвета на экземпляр, класс нужно слегка расширить — но фундамент уже есть.

### Использованные методы / концепции

- **`pygame.font.SysFont`** — загрузка системного шрифта.
- **`font.render(text, AA, fg, bg)`** — текст → `Surface`.
- **`screen.fill(color, rect)`** — заливка под-прямоугольника.
- **`Rect.center`** для центрированного позиционирования.
- **Переиспользуемый UI-класс**, параметризованный сообщением.
