import random
def roll():
    return random.randint(1,6)
points = roll()
rolls = []
while points > 0:
    if sum(rolls) <= 20:
        response = input("wish to go (y/n) ")
        if response == "y":
            points = roll()
            rolls.append(points)
            print ("you rolled", rolls,"total is = ", sum(rolls))
        else:
            print("game over", rolls,"total is = ", sum(rolls))
            break
    else:    
        print("game over", rolls,"total is = ", sum(rolls))
        break

