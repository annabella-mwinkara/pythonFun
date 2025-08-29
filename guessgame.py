import random
secret = random.randint(0,100)
guess = None 
try:
    while guess !=secret:
        guess = int(input('Guess a number from 0 to 100'))
        if guess>100 or guess<0:
            print('Number not in range')
        elif guess<secret:
         print('Too low step up')
        elif guess>secret:
                print('Too high, a bit lower I might suggest')
        else:
                print('Yayy! Good guess')
        
except ValueError:
    print('Off radar')
        
# This is a guess the number game.
import random
secretNumber = random.randint(1, 20)
print('I am thinking of a number between 1 and 20.')
# Ask the player to guess 6 times.
for guessesTaken in range(1, 7):
    print('Take a guess.')
    guess = int(input())
    if guess < secretNumber:
        print('Your guess is too low.')
    elif guess > secretNumber:
        print('Your guess is too high.')
    else:
        break
# This condition is the correct guess!
if guess == secretNumber:
   print('Good job! You guessed my number in ' + str(guessesTaken) + ' guesses!')
else:
   print('Nope. The number I was thinking of was ' + str(secretNumber))