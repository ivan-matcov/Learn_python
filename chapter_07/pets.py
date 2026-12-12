pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print('Pets with cat:', pets)

while 'cat' in pets:
    pets.remove('cat')

print('Pets without cat:', pets)