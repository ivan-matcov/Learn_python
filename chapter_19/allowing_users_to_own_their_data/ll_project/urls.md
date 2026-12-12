# ll_project/urls.py — Chapter 19 (adds accounts include)

## Section 1: English explanation

### Code

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('learning_logs.urls')),
]
```

### Explanation

Same project URL configuration as Chapter 18, with **one new line** added in the middle:

```python
path('accounts/', include('accounts.urls')),
```

#### What changed?

We mounted the new `accounts` app at the prefix `/accounts/`. This means:

| URL prefix | Routed to |
|---|---|
| `/admin/...` | Django admin (unchanged). |
| `/accounts/...` | `accounts/urls.py` — login, logout, register, password reset, etc. |
| `everything else` | `learning_logs/urls.py` — index, topics, etc. |

#### Why prefix order matters

Django checks `urlpatterns` top-to-bottom and uses the first match. The `path('', include('learning_logs.urls'))` sits **last** because its empty prefix `''` matches everything. If it came first, requests for `/accounts/login/` would be intercepted by `learning_logs.urls` and likely 404.

Rule of thumb: **the most specific (longest, most-restrictive) prefixes go first**, the catch-all last.

#### Why `/accounts/` and not `/auth/` or `/users/`?

`/accounts/` is the **Django default** that the built-in auth views (`LOGIN_URL`, password-reset emails, etc.) expect. Using a different prefix would require adjusting `LOGIN_URL` and re-checking everywhere Django generates auth-related URLs.

The chapter follows the convention to keep things simple.

### Methods / Concepts used

- **`include()`** — delegating to a sub-app's URL config.
- **Order-sensitive `urlpatterns`** — specific prefixes first, catch-all last.
- **Convention**: Django expects auth at `/accounts/`.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Та же URL-конфигурация уровня проекта, что в главе 18, плюс **одна новая строка** посередине:

```python
path('accounts/', include('accounts.urls')),
```

#### Что изменилось

Мы подмонтировали новое приложение `accounts` под префиксом `/accounts/`. Это значит:

| Префикс URL | Маршрутизируется в |
|---|---|
| `/admin/...` | Админ Django (без изменений). |
| `/accounts/...` | `accounts/urls.py` — логин, логаут, регистрация, сброс пароля и т.д. |
| `всё остальное` | `learning_logs/urls.py` — индекс, темы и т.д. |

#### Почему важен порядок префиксов

Django проверяет `urlpatterns` сверху вниз и использует первое совпадение. `path('', include('learning_logs.urls'))` стоит **последним**, потому что пустой префикс `''` совпадает со всем. Поставив его первым, вы бы перехватывали `/accounts/login/` приложением `learning_logs.urls` и получали 404.

Правило: **самые специфичные (длинные, строгие) префиксы идут первыми**, catch-all — в конце.

#### Почему именно `/accounts/`, а не `/auth/` или `/users/`

`/accounts/` — **дефолт Django**, который ожидают встроенные auth-вью (`LOGIN_URL`, письма сброса пароля и т.д.). Другой префикс потребует править `LOGIN_URL` и перепроверять каждое место, где Django генерирует auth-URL.

Глава следует конвенции, чтобы не усложнять.

### Использованные методы / концепции

- **`include()`** — делегирование в URL-конфигурацию суб-приложения.
- **Зависимое от порядка `urlpatterns`** — конкретные префиксы первыми, catch-all в конце.
- **Соглашение**: Django ожидает auth на `/accounts/`.
