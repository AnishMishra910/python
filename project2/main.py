import random
n = random.randint(1, 100)
a = None
guess = 0
while a!= n:
    guess += 1
    a = int(input('Enter your guess: '))
    if a>n:
        print('Your guess is greater than the number')
    elif a<n:
        print('Your guess is less than the number')
print(f'You guessed the number in {guess} guesses')
