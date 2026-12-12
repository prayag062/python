num_1=38
num_2=int(input("Guess a number between 1 and 100: "))

while True:
    if (num_1!=num_2):
        print("wrong answer wanna try again?")
        dis=input("Type yes or no: ")
        if (dis=="yes"):
            num_2=int(input("Guess a number between 1 and 100: "))
        elif (dis=="no"):
            print("haha! you lost better luck next time")
            break
    else:
        print("You win! the number was 38")
        break
