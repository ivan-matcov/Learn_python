
def get_formatted_name(first_name, last_name, middle_name=''):
    """Return a full name, neatly formatted."""
    if middle_name: #if middle_name is provided, use it in the full name
        full_name = f"{first_name} {middle_name} {last_name}"
    else: #if middle_name is not provided, use only first and last name
        full_name = f"{first_name} {last_name}"
    return full_name.title().split()


musician = get_formatted_name('   jimi', 'hendrix')
print(musician)
musician = get_formatted_name('john', 'hooker', '        lee')
print(musician)