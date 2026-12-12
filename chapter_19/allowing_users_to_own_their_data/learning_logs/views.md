# views.py — Chapter 19 (forms + auth + ownership)

## Section 1: English explanation

### Code

```python
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm


def index(request):
    """The home page for Learning Log."""
    return render(request, 'learning_logs/index.html')

@login_required
def topics(request):
    """Show all topics."""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)

@login_required
def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = Topic.objects.get(id=topic_id)
    # Make sure the topic belongs to the current user.
    if topic.owner != request.user:
        raise Http404

    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required    
def new_topic(request):
    """Add a new topic."""
    if request.method != 'POST':
        form = TopicForm()
    else:
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required    
def new_entry(request, topic_id):
    """Add a new entry for a particular topic."""
    topic = Topic.objects.get(id=topic_id)
    
    if request.method != 'POST':
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """Edit an existing entry."""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    if topic.owner != request.user:
        raise Http404

    if request.method != 'POST':
        form = EntryForm(instance=entry)
    else:
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)
```

### Explanation

This is the **most-changed file in chapters 18–19**. Three big additions: **forms** for adding/editing data, **`@login_required`** to protect pages, and **ownership checks** to prevent users from seeing each other's data.

#### 1. `@login_required` — the access guard

```python
@login_required
def topics(request):
    ...
```

`@login_required` is a Django **decorator** that wraps the view. The wrapped function only runs if the user is authenticated. If not, Django redirects to `LOGIN_URL` (set in `settings.py`) and remembers the original page so it can return there after login.

Compare to Chapter 18, where any visitor could see all topics. Now: log in or be redirected.

#### 2. Ownership filtering — `Topic.objects.filter(owner=request.user)`

```python
topics = Topic.objects.filter(owner=request.user).order_by('date_added')
```

`request.user` — set by Django's `AuthenticationMiddleware` — is the current `User` (or `AnonymousUser`). After `@login_required`, it's guaranteed to be a real user.

`Topic.objects.filter(owner=request.user)` is **the SQL equivalent of `WHERE owner_id = <current user>`**. Each user sees only their own topics.

#### 3. Ownership enforcement — `Http404`

```python
if topic.owner != request.user:
    raise Http404
```

Why **404 not 403**? A 404 ("not found") tells attackers that the resource doesn't exist for them — better than 403 ("forbidden"), which confirms it does exist but they can't access it. This is the **principle of least information disclosure**.

You can't rely on filtering alone in `topic()` because the user might guess a URL like `/topics/42/`. The check inside the view prevents that.

#### 4. The classic Django **POST/GET form pattern**

```python
def new_topic(request):
    if request.method != 'POST':
        form = TopicForm()             # First visit: blank form.
    else:
        form = TopicForm(data=request.POST)   # Submission: bound form.
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)
```

The same view function handles **both** the empty form (GET) and the submission (POST). This is **Django convention**:

| Step | What |
|---|---|
| 1. GET request | Build a blank form, render the template. |
| 2. POST request | Build a form bound to `request.POST` data. |
| 3. `form.is_valid()` | Run validators (max_length, required fields, etc). Returns `True`/`False`. |
| 4. Save | If valid, persist via `form.save()`. Then **redirect** (PRG pattern). |
| 5. Invalid POST | Re-render the template with the bound form — Django automatically shows error messages next to bad fields. |

#### 5. `form.save(commit=False)` — the "modify before saving" trick

```python
new_topic = form.save(commit=False)
new_topic.owner = request.user
new_topic.save()
```

By default `form.save()` immediately writes to the DB. But here we need to **set `owner` first** — and the form doesn't include `owner` (we don't want users typing their own ID).

`commit=False` returns the model instance **without saving it**. Now we set `owner = request.user` ourselves, then call `.save()` explicitly. This is the canonical pattern for **server-set fields** that the user should not control.

The same trick is used in `new_entry`: the form provides only `text`; the view attaches `topic` from the URL.

#### 6. `redirect()` — Post/Redirect/Get (PRG)

```python
return redirect('learning_logs:topics')
```

After a successful POST, **always redirect** to a GET URL. Why?

- If the user hits **refresh**, the browser would otherwise resubmit the form — duplicating data.
- The redirect "consumes" the POST and replaces it with a clean GET in the browser history.

`redirect()` accepts a URL **name** (or a model instance, or a hard-coded URL). Names are best — survive URL changes.

#### 7. `edit_entry` — pre-filling a form with `instance=`

```python
form = EntryForm(instance=entry)         # GET: pre-fill from DB.
form = EntryForm(instance=entry, data=request.POST)  # POST: update existing row.
```

`instance=` tells the `ModelForm` "you're editing this existing object," so:
- On GET, fields are pre-populated from the DB.
- On POST, `form.save()` updates the existing row instead of inserting a new one.

This is how the same form serves both **create** and **update** workflows.

### Methods / Concepts used

- **`@login_required`** decorator + `LOGIN_URL` redirect.
- **`request.user`** — current `User` injected by `AuthenticationMiddleware`.
- **Ownership check** with `if owner != request.user: raise Http404`.
- **`Model.objects.filter()`** for per-user data.
- **POST/GET form pattern** in a single view.
- **`form.is_valid()`** — server-side validation.
- **`form.save(commit=False)`** for setting fields the user can't control.
- **`redirect(name, **kwargs)`** — Post/Redirect/Get pattern.
- **`ModelForm(instance=obj)`** for editing.
- **`Http404`** vs `PermissionDenied` (a deliberate info-disclosure choice).

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Это **самый изменённый файл между главами 18 и 19**. Три крупных дополнения: **формы** для добавления/редактирования данных, **`@login_required`** для защиты страниц и **проверки владения** — чтобы пользователи не видели чужие данные.

#### 1. `@login_required` — страж доступа

```python
@login_required
def topics(request):
    ...
```

`@login_required` — **декоратор** Django, оборачивающий вью. Обёрнутая функция выполняется только для аутентифицированных пользователей. Иначе Django делает редирект на `LOGIN_URL` (из `settings.py`) и запоминает исходную страницу, чтобы вернуться туда после логина.

В главе 18 любой посетитель мог видеть все темы. Теперь — войди или получишь редирект.

#### 2. Фильтрация по владельцу — `Topic.objects.filter(owner=request.user)`

```python
topics = Topic.objects.filter(owner=request.user).order_by('date_added')
```

`request.user` (выставляет `AuthenticationMiddleware` Django) — текущий `User` (или `AnonymousUser`). После `@login_required` гарантированно реальный пользователь.

`Topic.objects.filter(owner=request.user)` — это **SQL-эквивалент `WHERE owner_id = <текущий пользователь>`**. Каждый пользователь видит только свои темы.

#### 3. Принудительная проверка владельца — `Http404`

```python
if topic.owner != request.user:
    raise Http404
```

Почему **404, а не 403**? 404 («не найдено») сообщает атакующему, что ресурса для него *не существует*, — лучше, чем 403 («запрещено»), что подтверждает существование ресурса. Это **принцип минимального раскрытия информации**.

Одной фильтрации в `topic()` мало: пользователь может угадать URL вроде `/topics/42/`. Проверка внутри вью это пресекает.

#### 4. Классический паттерн Django **POST/GET в одной вью**

```python
def new_topic(request):
    if request.method != 'POST':
        form = TopicForm()
    else:
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)
```

Одна и та же функция обрабатывает **и** пустую форму (GET), **и** отправку (POST). Это **соглашение Django**:

| Шаг | Что |
|---|---|
| 1. GET | Создать пустую форму, отрисовать шаблон. |
| 2. POST | Создать форму, привязанную к `request.POST`. |
| 3. `form.is_valid()` | Запустить валидаторы (max_length, required и т.д.). Возвращает `True`/`False`. |
| 4. Сохранение | Если валидно — сохранить через `form.save()`. Затем **redirect** (паттерн PRG). |
| 5. Невалидный POST | Перерисовать шаблон с привязанной формой — Django сам покажет ошибки рядом с проблемными полями. |

#### 5. `form.save(commit=False)` — приём «изменить перед сохранением»

```python
new_topic = form.save(commit=False)
new_topic.owner = request.user
new_topic.save()
```

По умолчанию `form.save()` сразу пишет в БД. Но нам нужно **сначала задать `owner`** — а форма поля `owner` не содержит (мы не хотим, чтобы пользователь сам вводил свой ID).

`commit=False` возвращает экземпляр модели **без сохранения**. Мы выставляем `owner = request.user` сами, затем явно `.save()`. Канонический паттерн для **полей, задаваемых сервером**, которые пользователь контролировать не должен.

Тот же приём в `new_entry`: форма даёт только `text`, а `topic` берётся из URL.

#### 6. `redirect()` — Post/Redirect/Get (PRG)

```python
return redirect('learning_logs:topics')
```

После удачного POST **всегда делайте редирект** на GET-URL. Почему?

- При **обновлении страницы** браузер иначе отправит форму повторно — задвоится.
- Редирект «съедает» POST и заменяет его чистым GET в истории браузера.

`redirect()` принимает **имя** URL (или объект модели, или жёстко прописанный URL). Имена — лучший вариант: переживут изменение пути.

#### 7. `edit_entry` — предзаполнение формы через `instance=`

```python
form = EntryForm(instance=entry)         # GET: предзаполнить из БД.
form = EntryForm(instance=entry, data=request.POST)  # POST: обновить существующую строку.
```

`instance=` сообщает `ModelForm`-у: «ты редактируешь этот существующий объект»; поэтому:
- На GET поля заполняются значениями из БД.
- На POST `form.save()` обновляет существующую строку, а не вставляет новую.

Так одна форма обслуживает оба сценария — **создание** и **обновление**.

### Использованные методы / концепции

- Декоратор **`@login_required`** + редирект на `LOGIN_URL`.
- **`request.user`** — текущий `User` от `AuthenticationMiddleware`.
- **Проверка владения** через `if owner != request.user: raise Http404`.
- **`Model.objects.filter()`** для данных конкретного пользователя.
- **Паттерн POST/GET** в одной вью.
- **`form.is_valid()`** — серверная валидация.
- **`form.save(commit=False)`** для установки полей, которые пользователь контролировать не должен.
- **`redirect(name, **kwargs)`** — паттерн Post/Redirect/Get.
- **`ModelForm(instance=obj)`** для редактирования.
- **`Http404`** vs `PermissionDenied` (осознанный выбор по раскрытию информации).
