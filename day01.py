# Exercise Level 1
# python version 
import sys 
print (sys.version)

# Operations with 3 and 6

print(3+6)
print(3-6)
print(3*6)
print(3/6)
print(3%6)
print(3**6)
print(3//6)

# String
print ("Abdullah")
print ("Subhani")
print ("Beal Sixth Form")
print ("I love python")

# Data Types 
print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4-4j))
print(type(['Abdullah','Python','Pakistan']))
print(type("Abdullah"))
print(type("Subhani"))
print(type("United Kingdom"))

# Exercise Level 3
integer_num = 10 
float_num = 9.8
complex_num = 4-4j
string = "Hello Py"
boolean = True 
list_data = ["Python,","Java","C++"]
tuple_data = {1,2,3,4}
dictionary_data = {
    "name":"Abdullah",
    "age": 18,
    "country":"UK"
}
set_data = {1,2,3,4}
print(type(integer_num))
print(type(float_num))
print(type(complex_num))
print(type(string))
print(type(boolean))
print(type(list_data))
print(type(tuple_data))
print(type(set_data))
print(type(dictionary_data))
# Euclidean distance
import math

x1, y1 = 100, 200
x2, y2 = 300, 400

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("Euclidean distance is:", distance)s