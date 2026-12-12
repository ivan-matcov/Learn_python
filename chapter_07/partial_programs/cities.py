import time

prompt = "\nPlease enter the name of a city you have visited or \n(Enter 'quit' when you are finished.):  "

while True:
    city = input(prompt)

    if city == 'quit':
        break

    print(f"I'd love to go to {city.title()}!")
    time.sleep(3)
    print ('in 3 seconds, the program will exit')
    time.sleep(3)
    break
 