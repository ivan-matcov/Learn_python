height = int(input("How tall are you, in inches? "))
# height = int(height)

if height >= 48:
    print("\nYou're tall enough to ride!")
elif height < 48 and height > 45:
    print("You're almost tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older.")