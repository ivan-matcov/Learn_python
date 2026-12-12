# test_survey.py

## Section 1: English explanation

### Code

```python
import pytest
from survey import AnonymousSurvey


@pytest.fixture
def language_survey():
    """A survey that will be available to all test functions."""
    question = "What language did you first learn to speak?"
    language_survey = AnonymousSurvey(question)
    return language_survey

def test_store_single_response(language_survey):
    """Test that a single response is stored properly."""
    language_survey.store_response('English')
    assert 'English' in language_survey.responses

def test_store_three_responses(language_survey):
    """Test that three individual responses are stored properly."""
    responses = ['English', 'Spanish', 'Mandarin']
    for response in responses:
        language_survey.store_response(response)

    for response in responses:
        assert response in language_survey.responses
```

### Explanation

This file introduces a powerful pytest feature: **fixtures**. Fixtures eliminate setup duplication across tests.

#### The problem fixtures solve

Without fixtures, every test function would need to repeat:

```python
def test_xxx():
    question = "What language did you first learn to speak?"
    survey = AnonymousSurvey(question)
    # ... actual test ...
```

That's noisy and error-prone. Worse, if the construction logic changes, you must update it in every test.

#### How a fixture works

```python
@pytest.fixture
def language_survey():
    """A survey that will be available to all test functions."""
    ...
    return language_survey
```

- The decorator **`@pytest.fixture`** registers the function as a fixture named `language_survey`.
- The fixture body builds up whatever resource the tests need (here, a fresh `AnonymousSurvey`) and **`return`s it**.
- Any test function that **declares the fixture name as a parameter** automatically receives the prepared object.
- Pytest calls the fixture **once per test** by default, so each test gets its own clean instance — tests don't pollute one another.

#### The two tests

| Test | What it checks |
|---|---|
| `test_store_single_response(language_survey)` | After storing `'English'`, that string appears in `language_survey.responses`. |
| `test_store_three_responses(language_survey)` | After storing three languages, all three appear in `language_survey.responses`. Note the inner `for` loop with `assert` — every iteration is its own check. |

The **`in` operator** on a list returns `True` if the value is present, so it's a clean way to verify that `store_response` actually appended to the list.

#### Running the tests

```
pytest
```

If both pass:

```
test_survey.py ..                          [100%]

=============== 2 passed in 0.01s ===============
```

#### Real-world fixture uses

- A connected database session.
- A pre-loaded sample data file.
- A logged-in user.
- An HTTP test client.

For more complex setup/teardown, fixtures can use `yield` instead of `return` to run cleanup code afterwards — but that's beyond this introductory chapter.

### Methods / Concepts used

- **`@pytest.fixture`** decorator.
- Fixture **dependency injection** by parameter name.
- **`assert <value> in <list>`** for membership checks.

---

## Раздел 2: Русский перевод

### Код

```python
import pytest
from survey import AnonymousSurvey


@pytest.fixture
def language_survey():
    """A survey that will be available to all test functions."""
    question = "What language did you first learn to speak?"
    language_survey = AnonymousSurvey(question)
    return language_survey

def test_store_single_response(language_survey):
    """Test that a single response is stored properly."""
    language_survey.store_response('English')
    assert 'English' in language_survey.responses

def test_store_three_responses(language_survey):
    """Test that three individual responses are stored properly."""
    responses = ['English', 'Spanish', 'Mandarin']
    for response in responses:
        language_survey.store_response(response)

    for response in responses:
        assert response in language_survey.responses
```

### Объяснение

Этот файл вводит мощную возможность pytest — **fixture (фикстуры)**. Фикстуры устраняют дублирование подготовительного кода между тестами.

#### Какую проблему решают фикстуры

Без фикстур каждая тестовая функция повторяла бы:

```python
def test_xxx():
    question = "What language did you first learn to speak?"
    survey = AnonymousSurvey(question)
    # ... сам тест ...
```

Это шумно и подвержено ошибкам. Хуже того, при изменении логики создания пришлось бы править каждый тест.

#### Как работает фикстура

```python
@pytest.fixture
def language_survey():
    """A survey that will be available to all test functions."""
    ...
    return language_survey
```

- Декоратор **`@pytest.fixture`** регистрирует функцию как фикстуру с именем `language_survey`.
- Тело фикстуры готовит ресурс, нужный тестам (здесь — свежий `AnonymousSurvey`), и **`return`-ит** его.
- Любая тестовая функция, **указывающая имя фикстуры в параметрах**, автоматически получает подготовленный объект.
- По умолчанию pytest вызывает фикстуру **один раз на каждый тест**, так что каждому тесту достаётся свой чистый экземпляр — тесты не «загрязняют» друг друга.

#### Два теста

| Тест | Что проверяет |
|---|---|
| `test_store_single_response(language_survey)` | После сохранения `'English'` эта строка есть в `language_survey.responses`. |
| `test_store_three_responses(language_survey)` | После сохранения трёх языков все три есть в `language_survey.responses`. Обратите внимание на внутренний `for` с `assert` — каждая итерация — отдельная проверка. |

Оператор **`in`** для списка возвращает `True`, если значение присутствует, — это чистый способ убедиться, что `store_response` действительно добавил элемент в список.

#### Запуск тестов

```
pytest
```

Если оба прошли:

```
test_survey.py ..                          [100%]

=============== 2 passed in 0.01s ===============
```

#### Реальные применения фикстур

- Подключённая сессия БД.
- Преднастроенный файл с тестовыми данными.
- Залогиненный пользователь.
- HTTP-клиент для тестов.

Для более сложного setup/teardown фикстуры могут использовать `yield` вместо `return`, чтобы выполнить очистку после теста — но это уже за рамками вводной главы.

### Использованные методы / концепции

- Декоратор **`@pytest.fixture`**.
- **Внедрение зависимостей** по имени параметра.
- **`assert <value> in <list>`** для проверки присутствия.
