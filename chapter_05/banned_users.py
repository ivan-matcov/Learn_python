banned_users = ['andrew', 'carolina', 'david']
user = 'ANDREW'

if user.lower() not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
else:
    print(f"{user.title()}, you are banned from posting a response.")