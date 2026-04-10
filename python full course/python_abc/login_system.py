""" Project: Simple Login System
    Goal: Create a program that Checks if the username and password entered by the user are correct.
"""
#print a Welcome message
print("Welcome to the Login System")

# Create stored Username and password
username    = input("Enter Username ")
password    = int(input("Enter Password "))



if username == "Tina" and password == 12345:
   print("Login successful")
elif  username == "Tina" and password != 12345:
   print("Incorrect password")
elif    username != "Tina" and password == 12345:
   print("Incorrect password")
else:
    print("Login failed")