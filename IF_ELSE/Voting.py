country=input("Enter your country: ")
a=int(input("Enter your age: "))

if(a<18 or a>100 or country!="Nepal" and country!="nepal" and country!="NEPAL"):
    print("You are not eligible to vote")

else:
    print("You can vote")

# if(18<a<100 and  country=="Nepal" or country=="nepal" or country=="NEPAL"):
#     print("You can vote")
# else:
#     print("You are not eligible to vote")