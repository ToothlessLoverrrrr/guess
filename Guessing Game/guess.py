import random

print ("This is a guessing game you will guess a number from 1-10.")

hidden_number = random.randint(1,10)
score = 0
game = True

while True:
    guess = int(input("Guess a number 1 to 10 : "))


    if guess > hidden_number:
        print ("To High")

    if guess < hidden_number:
        print ("To low")

    
    else:
        print ("Good Guess")
        score += 1 
        print ( "Score : " + str(score))


