import random
playing = True
number = str(random.randint(0,9))
print(number)
print("I will generate a random number from 1 to 9 and you will have to guess the number!")
print("The game ends when you get 1 hero!")
while playing:
    guess = input("Give me the your guess \n")
    if number == guess:
        print("You win the game!")
        print("The number was",number)
        break
    else:
        print("Wrong.\n")
    