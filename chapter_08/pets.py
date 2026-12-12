def describe_pet_dog(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

def describe_pet_cat(pet_name, animal_type='cat'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")    

describe_pet_dog(pet_name='Willie')

describe_pet_cat(pet_name='Mashka')

help(describe_pet_cat)