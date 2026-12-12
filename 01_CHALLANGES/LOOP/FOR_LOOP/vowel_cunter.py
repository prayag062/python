word=input("Enter a word/ sentence: \n")
count= 0
for char in word:
  if char in "aeiou":
    count=count+1
print(count)