# ll_project/settings.py — Chapter 19 (auth additions)

## Section 1: English explanation

### Key changes from Chapter 18

```python
INSTALLED_APPS = [
    # My apps.
    'learning_logs',
    'accounts',          # ← NEW
    ...
]

# My settings.                                     ← NEW BLOCK at the end
LOGIN_REDIRECT_URL = 'learning_logs:index'
LOGOUT_REDIRECT_URL = 'learning_logs:index'
LOGIN_URL = 'accounts:login'
```

Everything else is identical to Chapter 18 (`BASE_DIR`, `SECRET_KEY`, `DEBUG`, `DATABASES`, etc. — see Chapter 18's `settings.md` for those).

### Explanation

#### `'accounts'` added to `INSTALLED_APPS`

Same reason as adding `'learning_logs'` in Chapter 18: Django needs to **know** about each of your apps so it can:

- Run migrations.
- Discover the app's templates (`accounts/templates/...`).
- Wire up signals and management commands.

Without this entry, the new `accounts` app would silently do nothing.

#### `LOGIN_URL = 'accounts:login'`

This is the URL Django redirects unauthenticated users to when they hit a `@login_required` view. The value is a **URL name**, resolved via `reverse()`. After the redirect, Django adds a `?next=` query parameter:

```
/accounts/login/?next=/topics/
```

After successful login, Django reads `next` and sends the user to where they were trying to go.

Default value of `LOGIN_URL` is `/accounts/login/` (a hard-coded path). The chapter explicitly sets it to the URL **name** for robustness — if you ever change the path, the name still resolves.

#### `LOGIN_REDIRECT_URL = 'learning_logs:index'`

Where Django sends users **after a successful login** if no `?next=...` parameter was supplied (e.g., they typed `/accounts/login/` directly). Without this, Django defaults to `/accounts/profile/` — a path you almost never have.

#### `LOGOUT_REDIRECT_URL = 'learning_logs:index'`

Where Django sends users after they click logout. Without this, the user lands on a "you have been logged out" page (Django's `logged_out.html` template) — which the chapter customizes anyway, but providing the redirect URL gives a cleaner UX (back to the home page).

#### Why these are URL names, not paths

`'learning_logs:index'` and `'accounts:login'` are passed through Django's `reverse()` system. Benefits over hard-coded paths like `/topics/`:

- **Refactoring-safe**: change a path in `urls.py`, all references still work.
- **Namespace-safe**: explicit `app_name:url_name` avoids collisions.

#### What's *not* changed

`AUTH_PASSWORD_VALIDATORS` (already present from Chapter 18) is what enforces minimum password length, similarity-to-username checks, and common-password rejection during registration. You see it in action when `UserCreationForm.is_valid()` calls these validators.

### Methods / Concepts used

- **`INSTALLED_APPS`** registration of every app.
- **`LOGIN_URL`**, **`LOGIN_REDIRECT_URL`**, **`LOGOUT_REDIRECT_URL`** — auth navigation settings.
- **URL names** preferred over hard-coded paths in settings.
- **`AUTH_PASSWORD_VALIDATORS`** as the source of password policy.

---

## Раздел 2: Русский перевод

### Ключевые изменения относительно главы 18

```python
INSTALLED_APPS = [
    # My apps.
    'learning_logs',
    'accounts',          # ← НОВОЕ
    ...
]

# My settings.                                     ← НОВЫЙ блок в конце
LOGIN_REDIRECT_URL = 'learning_logs:index'
LOGOUT_REDIRECT_URL = 'learning_logs:index'
LOGIN_URL = 'accounts:login'
```

Остальное идентично главе 18 (`BASE_DIR`, `SECRET_KEY`, `DEBUG`, `DATABASES` и т.д. — см. `settings.md` главы 18).

### Объяснение

#### `'accounts'` добавлено в `INSTALLED_APPS`

Та же причина, что и при добавлении `'learning_logs'` в главе 18: Django должен **знать** о каждом приложении, чтобы:

- Запускать миграции.
- Находить шаблоны приложения (`accounts/templates/...`).
- Подключать сигналы и management-команды.

Без этой записи новое приложение `accounts` тихо ничего не делало бы.

#### `LOGIN_URL = 'accounts:login'`

URL, на который Django делает редирект анонимным пользователям при попадании на `@login_required`-вью. Значение — **имя URL**, разрешаемое через `reverse()`. После редиректа Django добавляет query-параметр `?next=`:

```
/accounts/login/?next=/topics/
```

После успешного логина Django читает `next` и отправляет пользователя туда, куда он шёл.

Дефолт `LOGIN_URL` — `/accounts/login/` (жёсткий путь). Глава явно ставит **имя** URL для устойчивости — путь поменяется, имя продолжит резолвиться.

#### `LOGIN_REDIRECT_URL = 'learning_logs:index'`

Куда Django отправляет пользователя **после успешного логина**, если параметра `?next=...` не было (например, открыл `/accounts/login/` напрямую). Без этой настройки Django по умолчанию идёт на `/accounts/profile/` — путь, которого у вас почти всегда нет.

#### `LOGOUT_REDIRECT_URL = 'learning_logs:index'`

Куда уходит пользователь после клика на logout. Без этого он окажется на странице «вы вышли из системы» (шаблон Django `logged_out.html`) — глава его тоже кастомизирует, но указание URL редиректа даёт чище UX (возврат на главную).

#### Почему это имена URL, а не пути

`'learning_logs:index'` и `'accounts:login'` проходят через систему `reverse()` Django. Плюсы по сравнению с жёсткими путями вроде `/topics/`:

- **Безопасно при рефакторинге**: меняете путь в `urls.py` — все ссылки работают.
- **Безопасно неймспейсами**: явное `app_name:url_name` исключает коллизии.

#### Что *не* меняется

`AUTH_PASSWORD_VALIDATORS` (уже был в главе 18) обеспечивает минимальную длину пароля, проверку схожести с именем и запрет популярных паролей при регистрации. Они вызываются внутри `UserCreationForm.is_valid()`.

### Использованные методы / концепции

- **`INSTALLED_APPS`** — регистрация каждого приложения.
- **`LOGIN_URL`**, **`LOGIN_REDIRECT_URL`**, **`LOGOUT_REDIRECT_URL`** — настройки навигации auth.
- **Имена URL** предпочтительнее жёстких путей в настройках.
- **`AUTH_PASSWORD_VALIDATORS`** — источник политики паролей.
