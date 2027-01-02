num=int(input("Enter any numeer: "))
x=1

for i in range(2,num+1):

    
    if(num%i==0):
        x=x+1
if(x==2):
    print(f"{num} is prime")


else:
    print(f"{num} is composite")
    

    


