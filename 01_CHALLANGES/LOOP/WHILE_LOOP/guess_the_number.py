# import random
# secret_num= random.randint(1,100)

# attempt=0
# max_attempt=10

# while True:
#     if(attempt<=max_attempt):
#         guess=int(input("Enter your number for guessing: "))
#         if(guess==secret_num):
#             print("you win")
#             break
#         else:
#             attempt=attempt+1
#             print(max_attempt-attempt,"Attempts left")
#             if(guess<secret_num):
#                 print("Too low")

#             elif(guess>secret_num):
#                 print("Too high")
#     else:
#         print("You loose")
#         break



import random
secret=random.randint(1,100)
attempt=0
max_attempt=5

while True:
    guess=int(input("Enter your number to guess: "))
    attempt+=1
    if(guess==secret):
        print(f"You win, The number is {secret}")
    
    elif(guess<secret):
        print(f"Too low. {max_attempt-attempt} attempt left")

    elif(guess>secret):
        print(f"Too high  {max_attempt-attempt} attempt left")

    if(attempt>=max_attempt):
        print("You loose, All attempt chance used")
        break         