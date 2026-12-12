# requirements_remote.txt — production-only dependencies

## Section 1: English explanation

### Code

```text
# Requirements for live project.
gunicorn
psycopg2
```

### Explanation

A **second** requirements file with packages needed **only** on the live server. Splitting them lets your local environment stay lean: you don't need a PostgreSQL driver or a production WSGI server while developing.

#### Why two files?

| File | Purpose | Installed where |
|---|---|---|
| `requirements.txt` | The full dependency snapshot — what your app actually imports. | Locally and remotely. |
| `requirements_remote.txt` | Production-only adjuncts. | Remotely only. |

Platform.sh installs both during the build hook (see `.platform.app.yaml`):

```yaml
hooks:
    build: |
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
```

Locally you only run `pip install -r requirements.txt` — saving install time and avoiding tools that need system-level libraries you may not have (e.g. `psycopg2` requires PostgreSQL headers).

#### `gunicorn` — the production WSGI server

Locally, `python manage.py runserver` is fine — it's a single-threaded dev server with hot reload, perfect for coding but **not for production traffic**: it's slow, single-worker, and warns you on startup.

**Gunicorn** ("Green Unicorn") is a battle-tested, multi-process WSGI server. The `.platform.app.yaml` starts it like this:

```
gunicorn -w 4 -b unix:$SOCKET ll_project.wsgi:application
```

`-w 4` = 4 worker processes (each can handle requests in parallel — utilizes multi-core CPUs). `ll_project.wsgi:application` is the WSGI callable — Django generates it for you in `wsgi.py`.

#### `psycopg2` — the PostgreSQL driver

Django speaks PostgreSQL through this Python adapter. Without it, the production database settings (`'ENGINE': 'django.contrib.db.backends.postgresql'`) wouldn't work — Django would `ImportError` on `import psycopg2`.

Locally we use SQLite (built into Python — no external driver needed), so `psycopg2` is unnecessary unless you're testing PostgreSQL specifically.

(`psycopg2-binary` is a popular alternative for easier installation; `psycopg2` requires PostgreSQL development headers on the host.)

#### No version pins?

Compared to `requirements.txt` (`Django==4.1b1`), this file leaves versions floating. The chapter does this for simplicity. **For real deployments, pin these too** — `gunicorn==21.2.0`, `psycopg2==2.9.9`. Same reproducibility argument applies.

### Methods / Concepts used

- **Split requirements** for local vs remote environments.
- **Gunicorn** as a production WSGI server (vs `runserver`).
- **`psycopg2`** PostgreSQL Python driver.
- **WSGI callable**: `ll_project.wsgi:application`.

---

## Раздел 2: Русский перевод

### Код

```text
# Requirements for live project.
gunicorn
psycopg2
```

### Объяснение

**Второй** файл зависимостей — пакеты, нужные **только** на боевом сервере. Разделение оставляет локальное окружение лёгким: вам не нужен драйвер PostgreSQL или production-WSGI-сервер во время разработки.

#### Зачем два файла

| Файл | Назначение | Где ставится |
|---|---|---|
| `requirements.txt` | Полный снапшот зависимостей — то, что импортирует приложение. | Локально и удалённо. |
| `requirements_remote.txt` | Только production-надстройки. | Только удалённо. |

Platform.sh ставит оба в build-хуке (см. `.platform.app.yaml`):

```yaml
hooks:
    build: |
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
```

Локально вы запускаете только `pip install -r requirements.txt` — экономя время и избегая инструментов, требующих системных библиотек (например, `psycopg2` нуждается в заголовках PostgreSQL).

#### `gunicorn` — production-WSGI-сервер

Локально `python manage.py runserver` сойдёт — однопоточный dev-сервер с hot reload, отлично для кода, но **не для боевого трафика**: медленный, один воркер и предупреждение при старте.

**Gunicorn** («Green Unicorn») — проверенный многопроцессный WSGI-сервер. `.platform.app.yaml` запускает его так:

```
gunicorn -w 4 -b unix:$SOCKET ll_project.wsgi:application
```

`-w 4` = 4 воркер-процесса (каждый может обрабатывать запросы параллельно — задействует многоядерные CPU). `ll_project.wsgi:application` — WSGI-вызываемое; Django генерирует его в `wsgi.py`.

#### `psycopg2` — драйвер PostgreSQL

Django говорит с PostgreSQL через этот Python-адаптер. Без него production-настройки БД (`'ENGINE': 'django.contrib.db.backends.postgresql'`) не работали бы — Django упал бы с `ImportError` на `import psycopg2`.

Локально используется SQLite (встроена в Python — внешний драйвер не нужен), так что `psycopg2` не требуется, если вы не тестируете PostgreSQL отдельно.

(`psycopg2-binary` — популярная альтернатива с проще установкой; `psycopg2` требует dev-заголовки PostgreSQL на хосте.)

#### Без пиннинга версий?

В отличие от `requirements.txt` (`Django==4.1b1`), здесь версии не зафиксированы. Глава делает так ради простоты. **Для реальных деплоев пиннинг лучше тоже добавить** — `gunicorn==21.2.0`, `psycopg2==2.9.9`. Тот же аргумент про воспроизводимость.

### Использованные методы / концепции

- **Разделённые requirements** для локального и удалённого окружений.
- **Gunicorn** как production-WSGI-сервер (вместо `runserver`).
- **`psycopg2`** — драйвер PostgreSQL для Python.
- **WSGI-вызываемое**: `ll_project.wsgi:application`.
