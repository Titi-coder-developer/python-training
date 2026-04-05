# variable = A container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains

# A string is a serial of character, they carry code number but we treat then as characters
first_name = "Bro"
food = "Pizza"
email = "Bro123@fake.com"
print(first_name)

# printing use format string 
print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is: {email}\n")

# An integers is an whole number, example of this is someone age, quantity. integer should not be in quote
age = 25
quantity = 3
number_of_student = 30

print(f"You are {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {number_of_student} students\n")

# A float is a number that contain decimal number. example of float

price = 10.99
gpa = 3.2
distance = 5.5

print(f"The price is ${price}")
print(f"Your gpa is: {gpa}")
print(f"You ran {distance}km\n")

# A Boolean is it true or false. true start will capital T. it has only two option true or false
is_student = False
for_sale =False
is_online = True

if is_online:
    print("You are online")
else:
    print("You are offline")