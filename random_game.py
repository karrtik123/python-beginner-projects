import random
#generate random number
secret_number = random.randint(1,100)
attempts = 0
print("========NUMBER GUESING GAME==========")
print("i have selected a number between 1 and 100.")
print("can you guess it?")
#main concept
while True:
    guess = int(input("\nenter your guess:"))
    attempts += 1
    if guess <secret_number:
        print("too Low! try a higher number:")
    elif guess > secret_number:
        print("Too high! try smaller number.")
    else:
        print("\ncongratulation!!!! you guessed the correct number.")
        print("secret number was:",secret_number)
        print("total attemptes:",attempts)
        break
print("========Game over========")
print("========Thanks for playing=========")
