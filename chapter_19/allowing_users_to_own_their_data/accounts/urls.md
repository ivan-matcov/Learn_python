# accounts/urls.py — NEW in Chapter 19

## Section 1: English explanation

### Code

```python
"""Defines URL patterns for accounts."""

from django.urls import path, include

from . import views


app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    # Registration page.
    path('register/', views.register, name='register'),
]
```

### Explanation

A tiny file with **enormous power** — one `include()` line gives you the entire login/logout/password-reset URL surface.

#### `path('', include('django.contrib.auth.urls'))`

This single line includes Django's **pre-defined auth URL config**. Out of the box, you instantly get all of these routes (mounted under `/accounts/` because that's how `ll_project/urls.py` mounted this whole app):

| URL | Built-in view | Page |
|---|---|---|
| `/accounts/login/` | `LoginView` | Sign in form. |
| `/accounts/logout/` | `LogoutView` | Logout endpoint. |
| `/accounts/password_change/` | `PasswordChangeView` | Change own password. |
| `/accounts/password_change/done/` | `PasswordChangeDoneView` | Confirmation. |
| `/accounts/password_reset/` | `PasswordResetView` | Forgot-password form (sends email). |
| `/accounts/password_reset/done/` | — | Confirmation. |
| `/accounts/reset/<uidb64>/<token>/` | `PasswordResetConfirmView` | Set new password from emailed link. |
| `/accounts/reset/done/` | — | Confirmation. |

You don't write any of those views. You only need to **provide templates** at the convention paths (`templates/registration/login.html`, `templates/registration/logged_out.html`, etc.) — and the chapter writes only `login.html` and `logout.html`.

#### `path('register/', views.register, name='register')`

The one URL Django doesn't provide — your custom registration page. Maps `/accounts/register/` to the `register` view from `accounts/views.py`.

#### `app_name = 'accounts'`

Same namespacing as in `learning_logs/urls.py`. Templates use `{% url 'accounts:register' %}`.

#### How `include()` interacts with `app_name`

`django.contrib.auth.urls` already declares `app_name` internally — but the names live in the namespace where you include them. After this `include()`, you can write:

- `{% url 'login' %}` — provided by the auth URLs.
- `{% url 'logout' %}` — provided by the auth URLs.
- `{% url 'accounts:register' %}` — your custom one.

The book's templates use `{% url 'accounts:login' %}` and similar, working because Django's auth URL names get **inherited into the parent namespace** when included.

### Methods / Concepts used

- **`include('django.contrib.auth.urls')`** — pre-built auth URL config.
- **`app_name`** for namespacing custom routes.
- **Mixing inherited (auth) and custom routes** in one URLconf.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Крошечный файл с **огромной силой** — одна строка `include()` даёт всю поверхность URL для логина/логаута/восстановления пароля.

#### `path('', include('django.contrib.auth.urls'))`

Эта строка подключает **готовую URL-конфигурацию аутентификации Django**. Из коробки вы сразу получаете все эти маршруты (под префиксом `/accounts/`, потому что так это приложение подмонтировано в `ll_project/urls.py`):

| URL | Готовая вью | Страница |
|---|---|---|
| `/accounts/login/` | `LoginView` | Форма входа. |
| `/accounts/logout/` | `LogoutView` | Эндпоинт логаута. |
| `/accounts/password_change/` | `PasswordChangeView` | Смена своего пароля. |
| `/accounts/password_change/done/` | — | Подтверждение. |
| `/accounts/password_reset/` | `PasswordResetView` | Форма «забыл пароль» (отправляет email). |
| `/accounts/password_reset/done/` | — | Подтверждение. |
| `/accounts/reset/<uidb64>/<token>/` | `PasswordResetConfirmView` | Задание нового пароля по ссылке из письма. |
| `/accounts/reset/done/` | — | Подтверждение. |

Ни одну из этих вью писать не нужно. Достаточно **дать шаблоны** по конвенциональным путям (`templates/registration/login.html`, `templates/registration/logged_out.html` и т.д.) — глава пишет только `login.html` и `logout.html`.

#### `path('register/', views.register, name='register')`

Единственный URL, который Django не предоставляет, — ваша кастомная страница регистрации. `/accounts/register/` → вью `register` из `accounts/views.py`.

#### `app_name = 'accounts'`

То же неймспейсинг, что в `learning_logs/urls.py`. В шаблонах используйте `{% url 'accounts:register' %}`.

#### Как `include()` взаимодействует с `app_name`

`django.contrib.auth.urls` сам объявляет `app_name` внутри — но имена живут в неймспейсе, куда вы их `include()`-ите. После этого `include()` можно писать:

- `{% url 'login' %}` — из auth-URL.
- `{% url 'logout' %}` — из auth-URL.
- `{% url 'accounts:register' %}` — ваша кастомная.

Шаблоны книги используют `{% url 'accounts:login' %}` и т.п. — это работает, потому что имена auth-URL **наследуются в родительский неймспейс** при `include()`.

### Использованные методы / концепции

- **`include('django.contrib.auth.urls')`** — готовая URL-конфигурация auth.
- **`app_name`** для неймспейсинга кастомных маршрутов.
- **Смешение наследуемых (auth) и собственных маршрутов** в одной URL-конфигурации.
