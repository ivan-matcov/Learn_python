# ll_project/settings.py — Chapter 20 (production-aware)

## Section 1: English explanation

### Key changes from Chapter 19

```python
INSTALLED_APPS = [
    # My apps.
    'learning_logs',
    'accounts',

    # Third party apps.                  ← NEW
    'django_bootstrap5',

    # Default django apps.
    'django.contrib.admin',
    ...
]

TEMPLATES = [
    {
        ...
        'DIRS': [BASE_DIR / 'templates'],   ← project-level template dir
        ...
    },
]

# Platform.sh settings.                                         ← ENTIRE NEW BLOCK
from platformshconfig import Config

config = Config()
if config.is_valid_platform():
    ALLOWED_HOSTS.append('.platformsh.site')
    DEBUG = False

    if config.appDir:
        STATIC_ROOT = Path(config.appDir) / 'static'
    if config.projectEntropy:
        SECRET_KEY = config.projectEntropy

    if not config.in_build():
        db_settings = config.credentials('database')
        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.postgresql',
                'NAME': db_settings['path'],
                'USER': db_settings['username'],
                'PASSWORD': db_settings['password'],
                'HOST': db_settings['host'],
                'PORT': db_settings['port'],
            },
        }
```

### Explanation

The `settings.py` file becomes **environment-aware**: the same code runs locally with sensible dev defaults, *and* on the production host (Platform.sh) with secure, production-grade settings — without manual editing.

#### 1. `'django_bootstrap5'` in `INSTALLED_APPS`

A **third-party** package that gives templates the `{% bootstrap_form form %}` and `{% bootstrap_button %}` template tags. Forms are rendered with proper Bootstrap 5 classes (validation states, layout) without you writing any HTML manually.

The chapter splits the list with comments — *my apps*, *third party apps*, *default django apps*. Pure convention; helps you scan the list at a glance.

#### 2. `'DIRS': [BASE_DIR / 'templates']`

In Chapter 18 this was `'DIRS': []`. Chapter 20 adds the **project-level templates directory** so files like `templates/base.html` (the global Bootstrap layout) are picked up. App templates (under `learning_logs/templates/...`) still work because `'APP_DIRS': True` is set.

#### 3. The Platform.sh block — the heart of Chapter 20's deployment lesson

```python
from platformshconfig import Config

config = Config()
if config.is_valid_platform():
    ...
```

`platformshconfig` is a Python helper that **detects whether the code is running on Platform.sh's servers**. It checks the presence of specific environment variables.

- **Locally**: `is_valid_platform()` returns `False` → the block is skipped → defaults from above (DEBUG=True, SQLite, etc.) apply.
- **On Platform.sh**: returns `True` → production overrides kick in.

This **single-file conditional** approach is a clean alternative to maintaining two separate settings files (`settings_dev.py` and `settings_prod.py`).

#### 4. Production overrides — what changes when deployed

| Setting | Local | Production |
|---|---|---|
| `DEBUG` | `True` | `False` (no error tracebacks shown to users) |
| `ALLOWED_HOSTS` | `[]` | adds `'.platformsh.site'` (the deployed domain) |
| `SECRET_KEY` | hard-coded dev key | `config.projectEntropy` (random per-project secret) |
| `STATIC_ROOT` | not set | `<app_dir>/static` (where `collectstatic` writes) |
| `DATABASES` | SQLite file | PostgreSQL via injected credentials |

Each of these is **critical for production**:

- `DEBUG=False` prevents leaking stack traces and source paths.
- `ALLOWED_HOSTS` blocks Host-header attacks.
- `SECRET_KEY` from environment ensures a **unique, random** secret per deployment — never the dev key.
- `STATIC_ROOT` lets `python manage.py collectstatic` gather all static assets (CSS/JS/images) into one directory the web server can serve.
- PostgreSQL replaces SQLite because production needs **concurrency, durability, and proper ACID guarantees** that single-file SQLite can't provide reliably.

#### 5. `if not config.in_build():`

Platform.sh runs your code in two phases — a **build** phase and a **deploy/run** phase. The database isn't available during build (only during deploy). This guard prevents `config.credentials('database')` from crashing during `collectstatic` or other build-time commands.

#### 6. Why `from platformshconfig import Config` at the bottom?

By convention, **environment-detection code goes last** in `settings.py` so all defaults are defined before being conditionally overridden. The block reads "*here are the defaults; if we're in production, replace selected ones*."

### Methods / Concepts used

- **Environment detection** with `platformshconfig` (or `os.environ` for other platforms).
- **Conditional overrides** for production-critical settings.
- **`DEBUG=False` + `ALLOWED_HOSTS`** — the bare-minimum production hardening.
- **Project-secret injection** via `config.projectEntropy`.
- **Database swap** SQLite → PostgreSQL through a credentials dict.
- **`STATIC_ROOT`** — the destination for `collectstatic`.
- **Build vs. deploy phases** of a managed platform.
- **Project-level templates dir** + **third-party app integration** (`django_bootstrap5`).

---

## Раздел 2: Русский перевод

### Ключевые изменения относительно главы 19

См. английскую секцию.

### Объяснение

Файл `settings.py` становится **зависимым от окружения**: один и тот же код работает локально с разумными dev-дефолтами и на продакшен-хосте (Platform.sh) с безопасными production-настройками — без ручной правки.

#### 1. `'django_bootstrap5'` в `INSTALLED_APPS`

**Стороннее** приложение, дающее шаблонам теги `{% bootstrap_form form %}` и `{% bootstrap_button %}`. Формы рендерятся с правильными Bootstrap-5-классами (стили валидации, раскладка) без ручного HTML.

Глава разбивает список комментариями — *мои приложения*, *сторонние*, *дефолтные*. Чистая конвенция; помогает быстро сканировать список.

#### 2. `'DIRS': [BASE_DIR / 'templates']`

В главе 18 было `'DIRS': []`. Глава 20 добавляет **директорию шаблонов уровня проекта**, чтобы файлы вроде `templates/base.html` (глобальный Bootstrap-лейаут) подхватывались. Шаблоны приложений (`learning_logs/templates/...`) продолжают работать благодаря `'APP_DIRS': True`.

#### 3. Блок Platform.sh — ядро урока главы 20 по деплою

```python
from platformshconfig import Config

config = Config()
if config.is_valid_platform():
    ...
```

`platformshconfig` — Python-хелпер, который **определяет, выполняется ли код на серверах Platform.sh**. Проверяет наличие специфичных переменных окружения.

- **Локально**: `is_valid_platform()` возвращает `False` → блок пропускается → действуют дефолты выше (DEBUG=True, SQLite и т.д.).
- **На Platform.sh**: возвращает `True` → включаются production-переопределения.

Этот **однофайловый условный** подход — чистая альтернатива двум разным settings-файлам (`settings_dev.py` и `settings_prod.py`).

#### 4. Production-переопределения — что меняется при деплое

| Настройка | Локально | Production |
|---|---|---|
| `DEBUG` | `True` | `False` (трейсбеки пользователю не показываются) |
| `ALLOWED_HOSTS` | `[]` | добавляется `'.platformsh.site'` (домен деплоя) |
| `SECRET_KEY` | жёстко вписанный dev-ключ | `config.projectEntropy` (случайный per-project секрет) |
| `STATIC_ROOT` | не задан | `<app_dir>/static` (куда пишет `collectstatic`) |
| `DATABASES` | SQLite-файл | PostgreSQL через инъекцию учётных данных |

Каждое — **критично для продакшена**:

- `DEBUG=False` предотвращает утечку трейсбеков и путей к исходникам.
- `ALLOWED_HOSTS` блокирует атаки через Host-заголовок.
- `SECRET_KEY` из окружения гарантирует **уникальный, случайный** секрет на деплой — никогда не dev-ключ.
- `STATIC_ROOT` позволяет `python manage.py collectstatic` собрать все статические ассеты (CSS/JS/изображения) в одну директорию для веб-сервера.
- PostgreSQL заменяет SQLite, потому что в продакшене нужны **конкурентность, надёжность и полноценные ACID-гарантии**, чего однофайловая SQLite надёжно не даёт.

#### 5. `if not config.in_build():`

Platform.sh запускает ваш код в две фазы — **build** и **deploy/run**. БД недоступна во время build (только во время deploy). Этот guard не даёт `config.credentials('database')` упасть на `collectstatic` или других build-командах.

#### 6. Почему `from platformshconfig import Config` стоит внизу

По соглашению **код определения окружения идёт последним** в `settings.py`, чтобы все дефолты были определены до условных переопределений. Блок читается как «*вот дефолты; если мы в production — замени выборочные из них*».

### Использованные методы / концепции

- **Определение окружения** через `platformshconfig` (или `os.environ` для других платформ).
- **Условные переопределения** для критичных production-настроек.
- **`DEBUG=False` + `ALLOWED_HOSTS`** — минимальное хардненение продакшена.
- **Инъекция секрета проекта** через `config.projectEntropy`.
- **Подмена БД** SQLite → PostgreSQL через словарь учётных данных.
- **`STATIC_ROOT`** — место назначения `collectstatic`.
- **Фазы build vs deploy** управляемой платформы.
- **Шаблонная директория уровня проекта** + интеграция стороннего приложения (`django_bootstrap5`).
