# learning_logs/urls.py — Chapter 19 (3 new routes)

## Section 1: English explanation

### Code

```python
"""Defines URL patterns for learning_logs."""

from django.urls import path

from . import views

app_name = 'learning_logs'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Page that shows all topics.
    path('topics/', views.topics, name='topics'),
    # Detail page for a single topic.
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # Page for adding a new topic.
    path('new_topic/', views.new_topic, name='new_topic'),
    # Page for adding a new entry.
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # Page for editing an entry.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
]
```

### Explanation

Same pattern as Chapter 18, with **three new routes** for the data-creation pages introduced in Chapter 19.

#### New routes

| URL | View | Purpose |
|---|---|---|
| `new_topic/` | `views.new_topic` | Form to add a new topic. |
| `new_entry/<int:topic_id>/` | `views.new_entry` | Form to add an entry to topic `topic_id`. |
| `edit_entry/<int:entry_id>/` | `views.edit_entry` | Form to edit entry `entry_id`. |

#### Why some routes have `<int:...>` and others don't

- `new_topic/` — no parameter; topics are user-owned globally.
- `new_entry/<int:topic_id>/` — the URL itself encodes which topic the entry belongs to. The view reads `topic_id` and assigns the entry to that topic via `new_entry.topic = topic`.
- `edit_entry/<int:entry_id>/` — the URL identifies which entry to load and update.

#### Why include the IDs in the URL at all?

The book's design **embeds the resource ID in the URL** rather than in form data:

- URLs become **bookmarkable / shareable**: `/edit_entry/7/` is a stable address for that entry.
- It plays nicely with `Http404` ownership checks in the view — the ID is required before any DB work happens.
- It's the **REST-style convention** Django strongly encourages.

#### Reverse URL examples

These names are used in templates and views:

| Code | Resolves to |
|---|---|
| `{% url 'learning_logs:new_topic' %}` | `/new_topic/` |
| `{% url 'learning_logs:new_entry' topic.id %}` | `/new_entry/3/` |
| `{% url 'learning_logs:edit_entry' entry.id %}` | `/edit_entry/12/` |
| `redirect('learning_logs:topic', topic_id=5)` | `/topics/5/` |

### Methods / Concepts used

- **Adding routes** by appending to `urlpatterns`.
- **`<int:topic_id>`** URL converters mapping to view function arguments.
- **REST-style URL design** — IDs in the path.
- **Named URLs** for cross-template/view references.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Тот же паттерн, что в главе 18, плюс **три новых маршрута** для страниц создания данных, появившихся в главе 19.

#### Новые маршруты

| URL | Вью | Назначение |
|---|---|---|
| `new_topic/` | `views.new_topic` | Форма добавления темы. |
| `new_entry/<int:topic_id>/` | `views.new_entry` | Форма добавления записи к теме `topic_id`. |
| `edit_entry/<int:entry_id>/` | `views.edit_entry` | Форма редактирования записи `entry_id`. |

#### Почему у одних маршрутов есть `<int:...>`, у других нет

- `new_topic/` — без параметра; темы принадлежат пользователю в целом.
- `new_entry/<int:topic_id>/` — сам URL кодирует, к какой теме относится запись. Вью читает `topic_id` и привязывает запись к теме через `new_entry.topic = topic`.
- `edit_entry/<int:entry_id>/` — URL идентифицирует, какую запись загрузить и обновить.

#### Зачем вообще класть ID в URL

Дизайн книги **встраивает ID ресурса в URL**, а не в данные формы:

- URL становятся **закладочными / шарабельными**: `/edit_entry/7/` — стабильный адрес записи.
- Хорошо ложится на проверки `Http404` во вью — ID есть до любых действий с БД.
- Это **REST-соглашение**, к которому Django подталкивает.

#### Примеры реверсивного разрешения

Эти имена используются в шаблонах и вью:

| Код | Резолвится в |
|---|---|
| `{% url 'learning_logs:new_topic' %}` | `/new_topic/` |
| `{% url 'learning_logs:new_entry' topic.id %}` | `/new_entry/3/` |
| `{% url 'learning_logs:edit_entry' entry.id %}` | `/edit_entry/12/` |
| `redirect('learning_logs:topic', topic_id=5)` | `/topics/5/` |

### Использованные методы / концепции

- **Добавление маршрутов** через `urlpatterns`.
- **Преобразователи URL `<int:topic_id>`** → аргументы функции-вью.
- **REST-стиль URL** — ID в пути.
- **Именованные URL** для кросс-шаблонных/вью ссылок.
