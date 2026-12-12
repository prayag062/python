raw_fruit_list=input("Enter your favorite fruits separated by commas(,): ")
print(raw_fruit_list)

proper_fruit_list= [item.strip() for item in raw_fruit_list.split(",")]
print(proper_fruit_list)