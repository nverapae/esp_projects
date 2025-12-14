import random
a = random.randint(0, 10)

for i in range(3):
    guess = int(input("Enter your guess:"))
    if guess == a:
        print("You win!")
        break
    elif i == 2:
        print("You lose!")
    else:
        pass