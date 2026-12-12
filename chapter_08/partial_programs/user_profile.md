# user_profile.py (partial_programs)

## Section 1: English explanation

### Code

```python
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)
```

### Explanation

Identical to the chapter's main `user_profile.py`. Demonstrates **`**kwargs`** — collecting arbitrary keyword arguments into a dictionary inside the function.

- The caller passes `location='princeton'` and `field='physics'`; both end up in `user_info`.
- The function then adds `first_name` and `last_name`, and returns the merged dictionary.

### Methods / Concepts used

- **`**kwargs`**, docstring, `return`.

---

## Раздел 2: Русский перевод

### Код

```python
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)
```

### Объяснение

Идентичен основному `user_profile.py` главы. Демонстрирует **`**kwargs`** — сбор произвольных именованных аргументов в словарь внутри функции.

- Вызывающий передаёт `location='princeton'` и `field='physics'`; оба попадают в `user_info`.
- Функция добавляет `first_name` и `last_name` и возвращает объединённый словарь.

### Использованные методы / концепции

- **`**kwargs`**, docstring, `return`.
