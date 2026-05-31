print("THIS IS A NUMBER GUESSING GAME:-")
print("game will generate a random number b/w 1 to 100.")
print("Let's get started:")

username = input("Enter your name: ")
attempt = 0

import random
num = random.randint(1,100)

print("system has generated a random number,try to guess it")
print("you havea 7 attempts.")

while True:
    guess = int(input("Enter your number: "))
    attempt += 1
    
    if guess<num:
        print("too low!try again.")
        if attempt>6:
         print("It was",num)
         print("all attempts are gone.Try again")
         break

    elif guess>num:
        print("too high! try again.")
        if attempt>6:
         print("It was",num)
         print("all attempts are gone.Try again")
         break
         
    else :
     print("Congratulations!",username,"your guess was correct.")
     print("Total attempts=",attempt)
     break

