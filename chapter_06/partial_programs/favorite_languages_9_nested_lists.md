# favorite_languages_9_nested_lists.py

## Section 1: English explanation

### Code

```python
favorite_languages = {
      'jen': ['python', 'rust'],
      'sarah': ['c'],
      'edward': ['rust', 'go'],
      'phil': ['python', 'haskell'],
      }

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
```

### Explanation

Final step of the book's `favorite_languages` series — identical to the chapter's main `favorite_languages.py`. Demonstrates a **dictionary with list values** processed by a **nested loop**.

- Outer loop: iterate over `(name, languages)` pairs from the dict.
- Inner loop: iterate over the language list for the current person.
- Both names and languages are printed title-cased.

Output:

```

Jen's favorite languages are:
	Python
	Rust

Sarah's favorite languages are:
	C

Edward's favorite languages are:
	Rust
	Go

Phil's favorite languages are:
	Python
	Haskell
```

### Methods / Concepts used

- **Dictionary with list values**.
- **Nested `for`** loops.
- **`.items()`** with unpacking.
- **f-strings** + **`.title()`**.

---

## Раздел 2: Русский перевод

### Код

```python
favorite_languages = {
      'jen': ['python', 'rust'],
      'sarah': ['c'],
      'edward': ['rust', 'go'],
      'phil': ['python', 'haskell'],
      }

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")
```

### Объяснение

Финальный шаг книжной серии `favorite_languages` — идентичен основному `favorite_languages.py` главы. Демонстрирует **словарь со списочными значениями**, обрабатываемый **вложенным циклом**.

- Внешний цикл: перебор пар `(name, languages)` из словаря.
- Внутренний цикл: перебор списка языков текущего человека.
- Имена и языки выводятся с заглавной буквы.

Вывод:

```

Jen's favorite languages are:
	Python
	Rust

Sarah's favorite languages are:
	C

Edward's favorite languages are:
	Rust
	Go

Phil's favorite languages are:
	Python
	Haskell
```

### Использованные методы / концепции

- **Словарь со списочными значениями**.
- **Вложенные циклы `for`**.
- **`.items()`** с распаковкой.
- **f-строки** + **`.title()`**.
