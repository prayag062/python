# RANGE DATATYPE
number = range(1,10,2)
print(type(number))

#BOOLEAN DATATYPE
a, b = True, False
print(type(a), type(b))

#STRING DATATYPE
name= "Prayag Mishra"
print(type(name))

#LIST DATATYPE (changable / mutable)
fruit_list=["apple", "banana", "mango"]
print(type(fruit_list))

#TOUPLE DATATYPE (unchangable / immutable)
programming_languages=("Python", "Java", "C++")
print(type(programming_languages))

#DICTIONARY DATATYPE {KEY: VALUE}
user1={
    'name': 'Prayag Mishra',
    'age': 15,
    'role': 'Software Developer'
}
print(user1['name'], user1['age'], user1['role'])
print(type(user1))

#COORDINATE DATATYPE (latitude, longitude)
coordinate = (12.2333, 234.44)
print(type(coordinate))


