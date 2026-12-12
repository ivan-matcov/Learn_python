# forms.py — NEW in Chapter 19

## Section 1: English explanation

### Code

```python
from django import forms

from .models import Topic, Entry


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
```

### Explanation

A brand-new file in Chapter 19. It defines **HTML forms automatically generated from your models** — no manual `<input>` tags needed.

#### What is a `ModelForm`?

A regular Django `Form` is a Python class describing the fields, labels, validators, and widgets of an HTML form. A **`ModelForm`** is a subclass of `Form` that **builds itself from a model**: it inspects the model's fields and generates corresponding form fields automatically. Saves dozens of lines.

#### `class Meta:` — the configuration block

`ModelForm` uses an **inner `Meta` class** to declare what model to mirror and how. Three settings here:

| Key | Purpose |
|---|---|
| `model` | The model class this form is based on. |
| `fields` | Which model fields to include. `['text']` means only the `text` field — `owner`, `topic`, `date_added` are deliberately omitted (server-set or auto). |
| `labels` | Override the auto-generated labels. `{'text': ''}` means **no label** (the field stands alone). |
| `widgets` | Override the HTML widget for a field. |

#### Why exclude `owner` and `topic` from the form?

Fields the **user shouldn't control** are kept out of the form. The view sets them server-side via `form.save(commit=False); ...; .save()`:

- `Topic.owner` — set to `request.user` in `new_topic`.
- `Entry.topic` — set from URL parameter in `new_entry`.
- `date_added` — auto-set by `auto_now_add=True`.

Including them would (a) be redundant, and (b) let users tamper with them.

#### `widgets = {'text': forms.Textarea(attrs={'cols': 80})}`

By default, a `TextField` would render as a small `<textarea>`. We override the widget to be **80 columns wide**, giving a more spacious editor for entries.

`attrs` is a dict of HTML attributes. You could also do `{'cols': 80, 'rows': 10}` for height. Or set `class='my-css-class'` to style with CSS.

`TopicForm` uses the default widget for `CharField` (a single-line `<input type="text">`), so no `widgets` setting is needed there.

#### How it gets used in templates

Combined with the view, the template just writes:

```html
<form method="post" action="{% url 'learning_logs:new_topic' %}">
    {% csrf_token %}
    {{ form.as_p }}
    <button>Add topic</button>
</form>
```

`{{ form.as_p }}` renders all fields wrapped in `<p>` tags. `{% csrf_token %}` is **mandatory** for POST forms in Django — protects against cross-site request forgery.

### Methods / Concepts used

- **`forms.ModelForm`** — auto-build a form from a model.
- **Inner `Meta` class** to configure `model`, `fields`, `labels`, `widgets`.
- **Field exclusion** for server-set values (`owner`, `topic`, `date_added`).
- **`forms.Textarea(attrs={...})`** to customize HTML widgets.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Совершенно новый файл в главе 19. Определяет **HTML-формы, автогенерируемые из моделей** — никакой ручной разметки `<input>`.

#### Что такое `ModelForm`

Обычный `Form` Django — класс Python, описывающий поля, лейблы, валидаторы и виджеты HTML-формы. **`ModelForm`** — подкласс `Form`, который **строит себя из модели**: смотрит на её поля и автоматически создаёт соответствующие поля формы. Экономит десятки строк.

#### `class Meta:` — блок конфигурации

`ModelForm` использует **внутренний класс `Meta`** для декларации того, какую модель отражать и как. Три параметра:

| Ключ | Назначение |
|---|---|
| `model` | Класс модели, на которой основана форма. |
| `fields` | Какие поля модели включить. `['text']` означает только `text` — `owner`, `topic`, `date_added` намеренно исключены (выставляются сервером или авто). |
| `labels` | Переопределить автогенерируемые лейблы. `{'text': ''}` — **без лейбла** (поле стоит само по себе). |
| `widgets` | Переопределить HTML-виджет поля. |

#### Почему `owner` и `topic` исключены из формы

Поля, **которые пользователь контролировать не должен**, в форму не попадают. Вью выставляет их на сервере через `form.save(commit=False); ...; .save()`:

- `Topic.owner` — `request.user` в `new_topic`.
- `Entry.topic` — из параметра URL в `new_entry`.
- `date_added` — автозаполняется `auto_now_add=True`.

Их включение было бы (а) избыточным и (б) позволило бы пользователю их подменить.

#### `widgets = {'text': forms.Textarea(attrs={'cols': 80})}`

По умолчанию `TextField` отрисуется как маленькая `<textarea>`. Мы переопределяем виджет на **ширину 80 столбцов** — получается более просторный редактор записей.

`attrs` — словарь HTML-атрибутов. Можно ещё `{'cols': 80, 'rows': 10}` для высоты. Или `class='my-css-class'` для стилей CSS.

`TopicForm` оставляет дефолтный виджет для `CharField` (`<input type="text">` в одну строку), поэтому `widgets` там не нужен.

#### Как используется в шаблоне

Вместе с вью шаблон пишет лишь:

```html
<form method="post" action="{% url 'learning_logs:new_topic' %}">
    {% csrf_token %}
    {{ form.as_p }}
    <button>Add topic</button>
</form>
```

`{{ form.as_p }}` отрисует все поля в `<p>`. `{% csrf_token %}` **обязателен** для POST-форм Django — защита от CSRF.

### Использованные методы / концепции

- **`forms.ModelForm`** — автопостроение формы из модели.
- **Внутренний `Meta`** для настройки `model`, `fields`, `labels`, `widgets`.
- **Исключение полей** для серверных значений (`owner`, `topic`, `date_added`).
- **`forms.Textarea(attrs={...})`** для кастомизации HTML-виджетов.
