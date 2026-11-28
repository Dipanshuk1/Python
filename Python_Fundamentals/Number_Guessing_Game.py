import random
num=random.randint(1, 100)

guess_num=int(input("Guess a number between 1 and 100: "))
while guess_num!=num:
    if guess_num<num:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
    guess_num=int(input("Guess again: "))
print("Congratulations! You guessed the correct number.")   