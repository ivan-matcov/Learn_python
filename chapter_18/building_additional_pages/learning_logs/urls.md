# learning_logs/urls.py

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

]
```

### Explanation

This is the **app-level URL configuration** for `learning_logs`. It maps URL paths inside the app to the view functions that handle them.

#### Two layers of URL configuration

Django uses a **two-tier URL system**:

1. The **project-level** `ll_project/urls.py` handles top-level routing (admin, static files, etc.) and **delegates** everything else to apps using `include('learning_logs.urls')`.
2. The **app-level** `learning_logs/urls.py` (this file) defines URLs **relative** to whatever prefix the project mounted the app at.

This separation means an app is reusable: you can mount `learning_logs` at `/`, `/log/`, `/notes/`, anywhere — the app doesn't care.

#### `app_name = 'learning_logs'` — the namespace

```python
app_name = 'learning_logs'
```

Setting `app_name` enables **namespaced URL reversing**. In templates and views, you'll refer to URLs as `'learning_logs:topics'` instead of just `'topics'`. The benefit: if two apps both define a `topics` URL, there's no conflict.

#### `urlpatterns` — the list of route definitions

```python
urlpatterns = [
    path('', views.index, name='index'),
    path('topics/', views.topics, name='topics'),
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]
```

`path(route, view, name=...)` registers one route:

| Argument | Meaning |
|---|---|
| `route` | URL pattern relative to the app's mount point. `''` is the root, `'topics/'` is `/topics/`, etc. |
| `view` | The view function to call. |
| `name` | A label used to **reverse** the URL elsewhere — `{% url 'learning_logs:topic' topic.id %}` in a template. |

#### URL converters: `<int:topic_id>`

```python
path('topics/<int:topic_id>/', views.topic, name='topic'),
```

The `<int:topic_id>` is a **URL converter**. It does three things:

1. **Matches** only digit sequences (e.g. `/topics/3/` works, `/topics/abc/` returns 404).
2. **Converts** the captured value to a Python `int`.
3. **Passes** it as the `topic_id` keyword argument to the view function.

Available converters: `int`, `str` (default), `slug`, `uuid`, `path`. You can also write your own.

#### Why named URLs?

A named URL (`name='topic'`) lets you write:

```html
<a href="{% url 'learning_logs:topic' topic.id %}">{{ topic.text }}</a>
```

…in your templates. The actual URL string `/topics/3/` lives in *only one place* — this file. If you later move the app to `/log/topics/3/`, all the templates still work without modification. This is the **DRY principle** applied to URLs.

### Methods / Concepts used

- **`django.urls.path(route, view, name=...)`** — register a URL pattern.
- **App-level vs project-level URL configs** — separation for reusability.
- **`app_name`** — URL namespace.
- **URL converters** like `<int:topic_id>` for typed parameter capture.
- **Named URLs** for DRY templates.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Это **URL-конфигурация уровня приложения** для `learning_logs`. Сопоставляет пути URL внутри приложения с функциями-вью, которые их обрабатывают.

#### Два слоя URL-конфигурации

Django использует **двухуровневую систему URL**:

1. **Уровень проекта** `ll_project/urls.py` обрабатывает верхнеуровневую маршрутизацию (админка, статика и т.д.) и **делегирует** остальное приложениям через `include('learning_logs.urls')`.
2. **Уровень приложения** `learning_logs/urls.py` (этот файл) определяет URL **относительно** префикса, по которому проект подключил приложение.

Это разделение делает приложение переиспользуемым: `learning_logs` можно подключить к `/`, `/log/`, `/notes/` — приложению всё равно.

#### `app_name = 'learning_logs'` — пространство имён

```python
app_name = 'learning_logs'
```

Установка `app_name` включает **пространство имён для реверсивного разрешения URL**. В шаблонах и вью URL обозначаются как `'learning_logs:topics'`, а не просто `'topics'`. Выгода: если два приложения определят одинаковый URL `topics`, конфликта не будет.

#### `urlpatterns` — список маршрутов

```python
urlpatterns = [
    path('', views.index, name='index'),
    path('topics/', views.topics, name='topics'),
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]
```

`path(route, view, name=...)` регистрирует один маршрут:

| Аргумент | Значение |
|---|---|
| `route` | Шаблон URL относительно точки подключения приложения. `''` — корень, `'topics/'` — `/topics/` и т.д. |
| `view` | Функция-вью для вызова. |
| `name` | Метка для **реверсивного** разрешения URL — `{% url 'learning_logs:topic' topic.id %}` в шаблоне. |

#### Преобразователи URL: `<int:topic_id>`

```python
path('topics/<int:topic_id>/', views.topic, name='topic'),
```

`<int:topic_id>` — **преобразователь URL**. Делает три вещи:

1. **Совпадает** только с цифрами (`/topics/3/` ок, `/topics/abc/` → 404).
2. **Преобразует** захваченное значение в `int` Python.
3. **Передаёт** его в функцию-вью как именованный аргумент `topic_id`.

Доступные преобразователи: `int`, `str` (по умолчанию), `slug`, `uuid`, `path`. Можно писать свои.

#### Зачем именованные URL

Именованный URL (`name='topic'`) позволяет писать:

```html
<a href="{% url 'learning_logs:topic' topic.id %}">{{ topic.text }}</a>
```

…в шаблонах. Фактическая строка URL `/topics/3/` живёт в *одном-единственном месте* — этом файле. Перенесёте приложение в `/log/topics/3/` — все шаблоны продолжат работать без правок. Это принцип **DRY** в применении к URL.

### Использованные методы / концепции

- **`django.urls.path(route, view, name=...)`** — регистрация URL-паттерна.
- **Конфигурации URL уровня проекта и приложения** — разделение ради переиспользуемости.
- **`app_name`** — пространство имён URL.
- **Преобразователи URL** вроде `<int:topic_id>` для типизированного захвата параметров.
- **Именованные URL** для DRY-шаблонов.
