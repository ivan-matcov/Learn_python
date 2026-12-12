players = ['charles', 'martina', 'michael', 'florence', 'eli']

x=23
x=57
x=x+1
print(x)
# Change first_n (1–10) to show that many players; the message matches automatically.
NUMBER_WORDS = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
first_n = 2

if len(players) == len(NUMBER_WORDS):
    print(f"Counts match: {len(players)} players and {len(NUMBER_WORDS)} number words.")
else:
    print(
        f"Counts differ: {len(players)} players vs {len(NUMBER_WORDS)} number words "
        "(that is OK — NUMBER_WORDS supports first_n up to 10, not team size)."
    )

print(f"\nHere are the first {NUMBER_WORDS[first_n - 1]} players on my team:")
print("--------------------------------------------------")
for player in players[:first_n]:
  
    print(player.title())

    print()
