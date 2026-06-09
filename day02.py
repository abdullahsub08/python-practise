# Day 2: 30 Days of python programming
first_name = "Abdullah"
last_name = "Subhani"
full_name = first_name + " " + last_name
country = "UK"
city = "Bristol"
age = 18
year = 2026
is_married = False
is_true = True
is_light_on = True

# Check data types
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

# Length of first name
print(len(first_name))

# Compare lengths
print(len(first_name) > len(last_name))
print(len(first_name) < len(last_name))
print(len(first_name) == len(last_name))

# Numbers
num_one = 5
num_two = 4

# Calculations
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

print(total)
print(diff)
print(product)
print(division)
print(remainder)
print(exp)
print(floor_division)

#Circle 
radius = 30
pi = 3.14

area_of_circle = pi * radius ** 2
circum_of_circle = 2 * pi * radius

print(area_of_circle)
print(circum_of_circle)

# User input for radius
radius = float(input("Enter radius: "))
area = pi * radius ** 2
print("Area =", area)

# User input details
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
country = input("Enter country: ")
age = input("Enter age: ")

# Python keywords
help('keywords')