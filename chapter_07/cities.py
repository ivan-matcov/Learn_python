prompt = "\nPlease enter the name of a city you have visited"
prompt += "\nor Enter 'quit' when you are finished: "

while True:
    city = input(prompt)

    if city == 'quit':
        print("Thank you for sharing your favorite cities with me!")
        break
    
    else:
        print(f"I'd love to go to {city.title()}!")
        print ('Please, try again:')
    
