# views.py

## Section 1: English explanation

### Code

```python
from django.shortcuts import render

from .models import Topic


def index(request):
    """The home page for Learning Log."""
    return render(request, 'learning_logs/index.html')

def topics(request):
    """Show all topics."""
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)
```

### Explanation

The **C in MVC** (well, the V in Django's MVT — Model, View, Template). Each function here handles one URL pattern: a user's request comes in, the function does some database work, and returns a rendered HTML page.

#### The shape of a Django view

A function-based view is **just a Python function** that:
1. Takes a `request` as its first argument (Django's `HttpRequest` object — the user's incoming request).
2. May take **additional arguments** captured from the URL (here `topic_id` from `<int:topic_id>` in the URL pattern).
3. Returns an **`HttpResponse`** — usually built via the `render()` shortcut.

#### `render(request, template_name, context=None)`

Django's go-to shortcut. It:

1. Loads the template file (e.g. `learning_logs/topics.html`).
2. Substitutes the `context` dict's keys into the template.
3. Wraps the result in an `HttpResponse` and returns it.

Templates live under each app's `templates/<app_name>/` directory by convention — so `learning_logs/templates/learning_logs/topics.html`.

#### View 1 — `index`

```python
def index(request):
    return render(request, 'learning_logs/index.html')
```

The simplest possible view: a static page with no data. The home page.

#### View 2 — `topics`

```python
def topics(request):
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)
```

This view fetches **all topics** from the database, ordered by date added.

`Topic.objects` is the **manager** Django attaches to every model — it's the gateway to the database. Common queries:

| Query | Returns |
|---|---|
| `Model.objects.all()` | All rows. |
| `Model.objects.filter(field=value)` | Filtered rows (a `QuerySet`). |
| `Model.objects.order_by('field')` | Sorted ascending. `'-field'` is descending. |
| `Model.objects.get(id=1)` | Exactly one row, or raises `DoesNotExist`. |

The `context` dict is what gets passed to the template — the keys become template variables. So `topics.html` can write `{% for topic in topics %} {{ topic.text }} {% endfor %}`.

#### View 3 — `topic` (with a URL parameter)

```python
def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)
```

Two new things:

1. **The `topic_id` parameter** comes from the URL pattern `topics/<int:topic_id>/` — Django parses the integer out of the URL and passes it as a function argument.

2. **`topic.entry_set.order_by('-date_added')`** uses the **reverse accessor** that `ForeignKey` automatically created in `models.py`. It returns all `Entry` rows whose `topic` field points to this topic. The leading `-` reverses the order — newest entries first.

This view shows the power of Django's ORM: with about 4 lines, we go from "user clicked on topic 3" to "render an HTML page with that topic and all its entries, newest first."

#### Why function-based views?

Django supports **two view styles**: function-based (FBVs, like here) and class-based (CBVs). FBVs are simpler to start with — *Python Crash Course* uses them throughout. CBVs offer more reuse via inheritance/mixins; you'll meet them in larger Django projects.

### Methods / Concepts used

- **`from django.shortcuts import render`** — the response shortcut.
- **Function-based views** — `request → response`.
- **URL-captured parameters** in the function signature.
- **Django ORM**: `Model.objects.all()`, `.order_by()`, `.get()`, reverse accessors (`topic.entry_set`).
- **`context` dict** to pass variables to templates.
- **Templates path convention**: `<app>/templates/<app>/file.html`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

**С в MVC** (точнее, V в Django-овском MVT — Model, View, Template). Каждая функция здесь обрабатывает один URL-паттерн: приходит запрос пользователя, функция делает работу с БД и возвращает отрисованную HTML-страницу.

#### Форма Django-вью

Функциональная вью — **просто функция Python**, которая:
1. Принимает `request` как первый аргумент (`HttpRequest` Django — входящий запрос).
2. Может принимать **дополнительные аргументы**, захваченные из URL (здесь `topic_id` из `<int:topic_id>` в шаблоне URL).
3. Возвращает **`HttpResponse`** — обычно через шорткат `render()`.

#### `render(request, template_name, context=None)`

Стандартный шорткат Django. Он:

1. Загружает файл шаблона (например, `learning_logs/topics.html`).
2. Подставляет ключи словаря `context` в шаблон.
3. Оборачивает результат в `HttpResponse` и возвращает.

Шаблоны по соглашению лежат под `templates/<app_name>/` каждого приложения — то есть `learning_logs/templates/learning_logs/topics.html`.

#### Вью 1 — `index`

```python
def index(request):
    return render(request, 'learning_logs/index.html')
```

Простейшая вью: статичная страница без данных. Главная.

#### Вью 2 — `topics`

```python
def topics(request):
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)
```

Эта вью получает **все темы** из БД, отсортированные по дате добавления.

`Topic.objects` — **менеджер**, который Django прикрепляет к каждой модели. Это шлюз в БД. Часто используемые запросы:

| Запрос | Возвращает |
|---|---|
| `Model.objects.all()` | Все строки. |
| `Model.objects.filter(field=value)` | Отфильтрованные (QuerySet). |
| `Model.objects.order_by('field')` | Сортировка по возрастанию. `'-field'` — по убыванию. |
| `Model.objects.get(id=1)` | Ровно одну строку или `DoesNotExist`. |

Словарь `context` передаётся в шаблон — ключи становятся переменными шаблона. Так что `topics.html` может писать `{% for topic in topics %} {{ topic.text }} {% endfor %}`.

#### Вью 3 — `topic` (с параметром URL)

```python
def topic(request, topic_id):
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)
```

Две новые вещи:

1. **Параметр `topic_id`** приходит из шаблона URL `topics/<int:topic_id>/` — Django извлекает целое число из URL и передаёт его функции.

2. **`topic.entry_set.order_by('-date_added')`** использует **обратный аксессор**, автоматически созданный `ForeignKey` в `models.py`. Возвращает все `Entry`, чьё поле `topic` указывает на эту тему. Минус в начале меняет порядок — новые записи сверху.

Эта вью показывает мощь ORM Django: ~4 строки превращают «пользователь кликнул на тему 3» в «отрисовать HTML-страницу с этой темой и всеми её записями, новейшие сверху».

#### Почему функциональные вью

Django поддерживает **два стиля вью**: функциональные (FBV, как здесь) и классовые (CBV). FBV проще начинать — *Python Crash Course* использует только их. CBV дают больше переиспользования через наследование/миксины; вы встретите их в больших Django-проектах.

### Использованные методы / концепции

- **`from django.shortcuts import render`** — шорткат ответа.
- **Функциональные вью** — `request → response`.
- **Параметры из URL** в сигнатуре функции.
- **ORM Django**: `Model.objects.all()`, `.order_by()`, `.get()`, обратные аксессоры (`topic.entry_set`).
- Словарь **`context`** для передачи переменных в шаблон.
- Соглашение о пути шаблонов: `<app>/templates/<app>/file.html`.
