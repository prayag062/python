word=input("Enter a number: ")
s_word= word.lower()
l=0
r=len(word)-1
palindrome=True

while l<r:

    if(s_word[l] != s_word[r]):
        palindrome=False
    l=l+1
    r=r-1
print(palindrome)
