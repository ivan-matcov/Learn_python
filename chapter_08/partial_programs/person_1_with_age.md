# person_1_with_age.py

## Section 1: English explanation

### Code

```python
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)
```

### Explanation

Final step of the book's `person` series — identical to the chapter's main `person.py`. Demonstrates an **optional argument with a `None` default**, plus a **truthiness check** to add a key only when a value is given.

Note: `if age:` is a truthiness check — it skips the body for `0`, `None`, or `''`. If `0` is a valid age, prefer `if age is not None:`.

### Methods / Concepts used

- **Default parameter** = `None`.
- **Truthiness vs `is None`**.
- **Returning a dictionary** from a function.

---

## Раздел 2: Русский перевод

### Код

```python
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person

musician = build_person('jimi', 'hendrix', age=27)
print(musician)
```

### Объяснение

Финальный шаг книжной серии `person` — идентичен основному `person.py` главы. Демонстрирует **необязательный аргумент со значением `None` по умолчанию** и проверку **истинности** для добавления ключа только при наличии значения.

Замечание: `if age:` — проверка истинности; пропускает тело при `0`, `None` или `''`. Если `0` — валидный возраст, лучше `if age is not None:`.

### Использованные методы / концепции

- **Параметр по умолчанию** = `None`.
- **Истинность vs `is None`**.
- **Возврат словаря** из функции.
