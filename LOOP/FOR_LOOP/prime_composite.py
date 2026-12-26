a=int(input("Enter any number: "))
c=0

for i in (1,a+1):
    if(a%i==0):
        c=c+1

if(c==2):
    print(f"{a} is prime")

else:
    print(f"{a} is composite")