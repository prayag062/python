import random
bot= random.randint(1,100)

while True:
    player=int(input("Enter any number for guessing between 1 to 100: "))

    if(player==bot):
        print(f"You win! the number was {bot}")
        break

    elif(bot<player):
        print(f"{player} is high try entering lower number\n")

    elif(bot>player):
        print(f"{player} is low try entering higher number\n")