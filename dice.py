import random
def roll():
    return random.randint(1,6)
points = roll()
while points > 0:
    if points > 10:
        print("game over, total points ",points)
        break
    else:    
        print ("you rolled", points)
        response = input("do you wish to continue (y/n) ")
        if response == "y":
            points = points + roll()
        else:
            print("game over, total points ",points)
            break
            None

