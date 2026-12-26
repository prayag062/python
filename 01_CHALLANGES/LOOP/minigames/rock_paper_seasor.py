import random
win=0
loose=0

while True:
    print(win, loose)
    if(loose<3 and win<3):
        bot= random.randint(1,3)
        player=input("What do you want to choose, Rock, Paper or seissor: ")

        #if bot chooses rock
        if(bot==1):
            bot="rock"
            print(f"Bot= {bot}")
            print(f"Player= {player}")

            if(player.lower()=="paper"):
                win+=1
                print(f"Your score={win} Bot's score={loose}")

            elif(player.lower()=="rock"):
                print("Draw")
                print(f"Your score={win} Bot's score={loose}")

            elif(player.lower()=="seissor"):
                loose+=1
                print(f"Your score={win} Bot's score={loose}")

            else:
                print("invalid input check your spelling and enter again")
                    

        #If bot chooses paper  
        if(bot==2):

            bot="paper"
            print(f"Bot= {bot}")
            print(f"Player= {player}")
            if(player.lower()=="seissor"):
                win+=1
                print(f"Your score={win} Bot's score={loose}")
            
            elif(player.lower()=="paper"):
                print("Draw")
                print(f"Your score={win} Bot's score={loose}")
            
            elif(player.lower()=="rock"):
                loose+=1
                print(f"Your score={win} Bot's score={loose}")

            else:
                print("invalid input check your spelling and enter again")
                
            
        #if bot chooses seissor
        if(bot==3):
            bot="seissor"
            print(f"Bot= {bot}")
            print(f"Player= {player}")

            if(player.lower()=="rock"):
                win+=1
                print(f"Your score={win} Bot's score={loose}")
                        
            elif(player.lower()=="seissor"):
                print("Draw")
                print(f"Your score={win} Bot's score={loose}")
                        
            elif(player.lower()=="paper"):
                loose+=1
                print(f"Your score={win} Bot's score={loose}")

            else:
                print("invalid input check your spelling and enter again")

    elif(win==3):
        print("You win")
        break
    elif(loose==3):
        print("You lost")
        break

    else:
        break
