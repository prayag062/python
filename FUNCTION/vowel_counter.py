
def vowel_counter(string):
    count=0
    for char in string:
        if char.lower() in "aeiou":
            count=count+1
    return count


        
string=input("Enter your massage: ")
print(vowel_counter(string))