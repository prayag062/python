n1= input("Enter your surnme: ")
n2=input("Enter your name: ")
x=0

while True:
    print("before switching: ")
    print(n1)
    print(n2)
    x=n1
    n1=n2
    n2=x
    print("After switching: ")
    print(n1)
    print(n2)
    break