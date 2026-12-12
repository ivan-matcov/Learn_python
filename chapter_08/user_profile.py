def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return {
        'first_name': first,
        'last_name': last,
        **user_info
        }

user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics',
                             hobby='reading')
print(user_profile)