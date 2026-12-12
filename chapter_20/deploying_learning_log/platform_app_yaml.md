# .platform.app.yaml — Platform.sh deployment config

## Section 1: English explanation

### Code

```yaml
name: "ll_project"
type: "python:3.10"

relationships:
    database: "db:postgresql"

# The configuration of the app when it's exposed to the web.
web:
    upstream:
        socket_family: unix
    commands:
        start: "gunicorn -w 4 -b unix:$SOCKET ll_project.wsgi:application"
    locations:
        "/":
            passthru: true
        "/static":
            root: "static"
            expires: 1h
            allow: true

# The size of the persistent disk of the application (in MB).
disk: 512

# Set a local read/write mount for logs.
mounts:
    "logs":
        source: local
        source_path: logs

# The hooks executed at various points in the lifecycle of the application.
hooks:
    build: |
        pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
        
        mkdir logs
        python manage.py collectstatic
        rm -rf logs
    deploy: |
        python manage.py migrate
```

### Explanation

This file is the **complete production blueprint** for the *Learning Log* app on Platform.sh. It tells the platform: which runtime to use, which other services to attach, how to start the web server, what to do during build and deploy, and how to expose URLs.

It is **YAML**, a human-readable config format using indentation for hierarchy and `:` for key-value pairs. Lists use `-` indentation; multi-line strings use `|`.

#### Top-level fields

```yaml
name: "ll_project"
type: "python:3.10"
```

- `name`: an identifier for this app within the platform.
- `type`: which runtime stack — `python:3.10` means Python 3.10. Platform.sh provides the interpreter pre-installed; you don't have to manage it.

#### `relationships:` — service wiring

```yaml
relationships:
    database: "db:postgresql"
```

This declares that the app needs a service called `db` (configured in a separate `services.yaml` file) and exposes it inside the app under the alias `database`. That's the alias used by `config.credentials('database')` in `settings.py`. The platform injects host, port, username, password automatically — **no plaintext secrets in the repo**.

#### `web:` — how the app is served to the internet

```yaml
web:
    upstream:
        socket_family: unix
    commands:
        start: "gunicorn -w 4 -b unix:$SOCKET ll_project.wsgi:application"
```

The platform's reverse proxy talks to your app over a **Unix socket** (faster than TCP for local IPC). Your app binds to the socket whose path is in `$SOCKET`. The `start` command launches gunicorn with 4 workers serving the WSGI callable from `wsgi.py`.

```yaml
locations:
    "/":
        passthru: true
    "/static":
        root: "static"
        expires: 1h
        allow: true
```

URL routing **at the platform layer** (before Django even sees the request):

- `/` is **passed through** to the gunicorn process — that's where Django's URLconf takes over.
- `/static/...` is served **directly from the `static/` directory** by Platform.sh's edge — no Django involved. Massive performance win: static files don't waste WSGI worker time. `expires: 1h` sets a browser cache header.

#### `disk: 512`

The app gets a 512 MB persistent disk on the host. Used for the `logs/` mount and any other writable storage.

#### `mounts:` — writable directories

```yaml
mounts:
    "logs":
        source: local
        source_path: logs
```

By default, the app filesystem on Platform.sh is **read-only** at runtime — a security and immutability win. But certain directories must be writable (logs, user uploads, caches). `mounts` declares them.

#### `hooks:` — lifecycle scripts

```yaml
hooks:
    build: |
        pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
        
        mkdir logs
        python manage.py collectstatic
        rm -rf logs
    deploy: |
        python manage.py migrate
```

Two phases:

| Phase | When | What happens |
|---|---|---|
| `build` | Before deploy; **no DB access**; output is cached. | Install Python deps, run `collectstatic` to gather all CSS/JS into one place. The `mkdir logs` / `rm -rf logs` dance is a workaround because Django's logging may try to write a file but the real `logs/` mount doesn't exist yet during build. |
| `deploy` | After build; **has DB access**; runs every deploy. | Run database migrations so the schema matches the new code. |

This split is key: anything that depends on dynamic state (database, real `mounts`) goes in `deploy`. Anything that only needs the source code (installs, asset bundling) goes in `build` — and gets cached for fast subsequent deploys.

#### Why YAML, not Python?

YAML is **declarative**: it describes the desired state. Platform.sh reads it and provisions the matching environment. A Python config file would be procedural — harder to validate, harder to diff. Same reasoning as Docker's `Dockerfile`, GitHub's workflow YAMLs, Kubernetes manifests, etc.

### Methods / Concepts used

- **YAML** declarative configuration.
- **Runtime declaration** (`type: python:3.10`).
- **Relationships** for service injection (PostgreSQL).
- **Unix-socket WSGI** with gunicorn.
- **Edge static-file serving** (`/static` location).
- **Build vs deploy hook split** based on what's available in each phase.
- **Read-only root + writable mounts** for security.
- **`collectstatic`** + **`migrate`** as the two essential Django deploy commands.

---

## Раздел 2: Русский перевод

### Код

См. английскую секцию.

### Объяснение

Этот файл — **полный production-чертёж** приложения *Learning Log* на Platform.sh. Сообщает платформе: какую среду выполнения использовать, какие сервисы прицепить, как запустить веб-сервер, что делать в build и deploy, как раздавать URL.

Формат — **YAML**, человекочитаемый конфиг с отступами для иерархии и `:` для пар ключ-значение. Списки — `-`; многострочные строки — `|`.

#### Поля верхнего уровня

```yaml
name: "ll_project"
type: "python:3.10"
```

- `name`: идентификатор приложения на платформе.
- `type`: стек среды — `python:3.10` означает Python 3.10. Интерпретатор уже предустановлен; управлять им не нужно.

#### `relationships:` — связь с сервисами

```yaml
relationships:
    database: "db:postgresql"
```

Декларирует, что приложению нужен сервис `db` (настроен в отдельном `services.yaml`) и внутри приложения доступен под алиасом `database`. Этот алиас и использует `config.credentials('database')` в `settings.py`. Платформа сама инжектит хост, порт, имя пользователя и пароль — **никаких секретов в репозитории**.

#### `web:` — как приложение отдаётся в интернет

```yaml
web:
    upstream:
        socket_family: unix
    commands:
        start: "gunicorn -w 4 -b unix:$SOCKET ll_project.wsgi:application"
```

Реверс-прокси платформы общается с приложением через **Unix-сокет** (быстрее TCP для локального IPC). Приложение биндится на сокет, путь к которому в `$SOCKET`. Команда `start` запускает gunicorn с 4 воркерами, обслуживающий WSGI-вызываемое из `wsgi.py`.

```yaml
locations:
    "/":
        passthru: true
    "/static":
        root: "static"
        expires: 1h
        allow: true
```

Маршрутизация URL **на уровне платформы** (до того, как запрос увидит Django):

- `/` **проксируется** в gunicorn — там URLconf Django берёт управление.
- `/static/...` отдаётся **напрямую из директории `static/`** edge-серверами Platform.sh — без участия Django. Большая прибавка производительности: статика не тратит время WSGI-воркеров. `expires: 1h` ставит заголовок кэша браузера.

#### `disk: 512`

Приложение получает постоянный диск на 512 МБ на хосте. Используется для mount-а `logs/` и любого другого записываемого хранилища.

#### `mounts:` — записываемые директории

```yaml
mounts:
    "logs":
        source: local
        source_path: logs
```

По умолчанию файловая система приложения на Platform.sh **только для чтения** в runtime — выигрыш в безопасности и неизменяемости. Но некоторые директории должны быть записываемыми (логи, пользовательские загрузки, кэши). `mounts` их декларирует.

#### `hooks:` — скрипты жизненного цикла

```yaml
hooks:
    build: |
        pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements_remote.txt
        
        mkdir logs
        python manage.py collectstatic
        rm -rf logs
    deploy: |
        python manage.py migrate
```

Две фазы:

| Фаза | Когда | Что происходит |
|---|---|---|
| `build` | До deploy; **нет доступа к БД**; результат кэшируется. | Установка Python-зависимостей, `collectstatic` — собирает все CSS/JS в одно место. Танец `mkdir logs` / `rm -rf logs` — обход того, что django logging может пытаться писать в файл, а настоящий mount `logs/` ещё не существует на этапе build. |
| `deploy` | После build; **есть доступ к БД**; на каждом деплое. | Запуск миграций БД, чтобы схема соответствовала новому коду. |

Разделение важно: всё, что зависит от динамики (БД, реальные `mounts`), идёт в `deploy`. То, чему нужен только исходный код (установки, бандлинг), — в `build`, и кэшируется для быстрых последующих деплоев.

#### Почему YAML, а не Python

YAML **декларативен**: описывает желаемое состояние. Platform.sh читает его и поднимает соответствующее окружение. Python-конфиг был бы процедурным — труднее валидировать, труднее диффить. Та же логика, что у `Dockerfile`, workflow YAML GitHub, манифестов Kubernetes и т.д.

### Использованные методы / концепции

- **YAML** — декларативная конфигурация.
- **Декларация рантайма** (`type: python:3.10`).
- **Relationships** для инъекции сервиса (PostgreSQL).
- **WSGI через Unix-сокет** с gunicorn.
- **Раздача статики на edge** (location `/static`).
- **Разделение build/deploy** хуков по доступности ресурсов.
- **Read-only root + writable mounts** ради безопасности.
- **`collectstatic`** + **`migrate`** — две ключевые deploy-команды Django.
