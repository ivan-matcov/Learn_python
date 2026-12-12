chapter_08/printing_models.py

def print_models(unprinted_designs, completed_models):
    """
    Имитировать печать каждого дизайна, пока они не закончатся.
    Перемещать каждый дизайн в completed_models после печати.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Печать модели: {current_design}")
        completed_models.append(current_design)

def show_completed_models(completed_models):
    """Показать все напечатанные модели."""
    print("\nСледующие модели были напечатаны:")
    for completed_model in completed_models:
        print(completed_model)

unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)
