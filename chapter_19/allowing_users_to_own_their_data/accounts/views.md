# accounts/views.py — NEW in Chapter 19

## Section 1: English explanation

### Code

```python
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    """Register a new user."""
    if request.method != 'POST':
        # Display blank registration form.
        form = UserCreationForm()
    else:
        # Process completed form.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log the user in and then redirect to home page.
            login(request, new_user)
            return redirect('learning_logs:index')

    # Display a blank or invalid form.
    context = {'form': form}
    return render(request, 'registration/register.html', context)
```

### Explanation

The **only custom view** in the entire `accounts` app — and even this one is barely "custom" because it leans heavily on Django's pre-built `UserCreationForm`.

#### What does this app cover?

Login, logout, password change, password reset — all those pages — are provided **for free** by `django.contrib.auth.urls` (see `accounts/urls.py`). The **one** auth flow Django doesn't ship a default view for is **registration**, because every project has different signup requirements.

So this `accounts/views.py` exists only to add the missing piece: a registration view.

#### `UserCreationForm` — the pre-built signup form

```python
from django.contrib.auth.forms import UserCreationForm
```

This is one of several auth-related forms Django ships with. `UserCreationForm` produces three fields:

- **Username** — must be unique.
- **Password** — runs through the validators in `AUTH_PASSWORD_VALIDATORS` (length, common-password check, etc.).
- **Password confirmation** — must match.

`form.is_valid()` automatically:
- Checks the username is unused.
- Verifies password meets policy.
- Hashes the password before saving (you never store plaintext).

#### `form.save()` — creates the user

```python
new_user = form.save()
```

For `UserCreationForm`, `.save()` returns the freshly created `User` object (already persisted to the DB).

#### `login(request, new_user)` — auto-login after registration

```python
from django.contrib.auth import login
...
login(request, new_user)
```

Without this line, after registering, the user would have to **log in again separately**. That's a bad experience.

`login()` writes the auth cookie/session for `new_user` so the very next request is already authenticated. Combined with the redirect, the new user lands on the home page already logged in.

#### `redirect('learning_logs:index')`

Standard PRG: after a successful POST, redirect to a GET URL.

#### The template path: `'registration/register.html'`

Note the directory: **`registration/`**, not `accounts/`. This matches **Django's auth-template convention**: the built-in auth views (login, logout, password reset, etc.) all expect their templates under `templates/registration/`. Using the same directory keeps your custom register page next to the others, and styles can apply uniformly.

### Methods / Concepts used

- **`django.contrib.auth.forms.UserCreationForm`** — the pre-built signup form.
- **POST/GET form pattern** (same idea as `learning_logs/views.py`).
- **`login(request, user)`** — set the auth cookie immediately after registration.
- **`redirect(name)`** — Post/Redirect/Get.
- **Convention**: registration templates live under `templates/registration/`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

**Единственная** кастомная вью во всём приложении `accounts` — и даже она едва ли «кастомная», ведь сильно опирается на готовую `UserCreationForm` Django.

#### Что покрывает это приложение?

Логин, логаут, смена пароля, восстановление пароля — все эти страницы — поставляются **бесплатно** через `django.contrib.auth.urls` (см. `accounts/urls.py`). **Единственный** auth-сценарий, для которого Django не даёт готовой вью, — это **регистрация**, потому что у каждого проекта свои требования.

Поэтому `accounts/views.py` существует только ради недостающего кусочка: вью регистрации.

#### `UserCreationForm` — готовая форма регистрации

```python
from django.contrib.auth.forms import UserCreationForm
```

Это одна из нескольких auth-форм, поставляемых Django. `UserCreationForm` создаёт три поля:

- **Username** — должен быть уникален.
- **Пароль** — прогоняется через валидаторы `AUTH_PASSWORD_VALIDATORS` (длина, проверка популярных паролей и т.д.).
- **Подтверждение пароля** — должно совпасть.

`form.is_valid()` автоматически:
- Проверяет, что username свободен.
- Удостоверяется, что пароль соответствует политике.
- Хэширует пароль перед сохранением (plaintext в БД не хранится).

#### `form.save()` — создаёт пользователя

```python
new_user = form.save()
```

Для `UserCreationForm` `.save()` возвращает только что созданный объект `User` (уже сохранённый в БД).

#### `login(request, new_user)` — автологин после регистрации

```python
from django.contrib.auth import login
...
login(request, new_user)
```

Без этой строки после регистрации пользователь должен был бы **залогиниваться отдельно**. Плохой UX.

`login()` пишет auth-куку/сессию для `new_user`, так что уже следующий запрос аутентифицирован. Вместе с редиректом новый пользователь оказывается на главной уже залогиненным.

#### `redirect('learning_logs:index')`

Стандартный PRG: после удачного POST — редирект на GET-URL.

#### Путь шаблона: `'registration/register.html'`

Обратите внимание: директория **`registration/`**, а не `accounts/`. Это **соглашение auth-шаблонов Django**: встроенные auth-вью (login, logout, восстановление пароля и т.д.) ожидают свои шаблоны в `templates/registration/`. Та же папка хранит вашу страницу регистрации рядом с остальными, и стили применяются единообразно.

### Использованные методы / концепции

- **`django.contrib.auth.forms.UserCreationForm`** — готовая форма регистрации.
- **Паттерн POST/GET** (как в `learning_logs/views.py`).
- **`login(request, user)`** — выставление auth-куки сразу после регистрации.
- **`redirect(name)`** — Post/Redirect/Get.
- **Соглашение**: шаблоны регистрации лежат в `templates/registration/`.
