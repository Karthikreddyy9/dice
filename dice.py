import random
def roll():
    return random.randint(1,6)
points = roll()
pointer = roll()
rolls = []
roller = []
while points > 0:
    if sum(rolls) <= 50 and sum(roller) <= 50: #this is the checking for both computer and human
        response = input("wish to go (y/n) ")
        if response == "y":
            points = roll()
            rolls.append(points)
            print ("you rolled", rolls,"total is = ", sum(rolls))
            pointer = roll()
            roller.append(pointer)
            print ("computer rolled", roller,"total is = ", sum(roller))         
    elif sum(roller) > 50 and sum(rolls) > 50:
        print("Its a tie")
        break 
    elif sum(roller) > 50:
        print("computer lost", roller,"total is = ", sum(roller))
        print("You win!")
        break
    else:
        print ("you lost", rolls,"total is = ", sum(rolls))
        break

