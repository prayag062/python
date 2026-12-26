import random
bot= random.randint(1,100)
life=5
diff=0

while True:
    player=int(input("Enter any number for guessing between 1 to 100: "))

    if(player==bot):
            print(f"You win! the number was {bot}")
            break
    
    elif(bot<player):
        print(f"{player} is high try entering lower number\n")
        life-=1
        print(f"{life} chances left")
        diff=player-bot
        if(diff<10):
             print("you are 10 numbers away")

        elif(diff<25):
             print("you are 25 numbers away")

        elif(diff<50):
             print("you are 50 numbers away")



             
        

    elif(bot>player):
        print(f"{player} is low try entering higher number\n")
        life-=1
        print(f"{life} chances left")

        diff=player-bot
        if(diff>10):
             print(" you are 10 numbers away")

        elif(diff>25):
             print(" you are 25 numbers away")

        elif(diff>50):
             print(" you are 50 numbers away")


    if(life==0 ):
         print(f"You loose the number was {bot}")
         break

