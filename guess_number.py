import random

secret = random.randint(1, 50)
trial = 0

while True:
  guess = int(input("Guess a number from 1 to 50: "))
  trial = trial+1

  if guess == secret:
    print(f"Correct! You guessed it in {trial} trial(s).")
    break
  elif guess < secret:
    print("Too low!")
  else:
    print("Too high!")
    

