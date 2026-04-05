# while loop  = execute some code WHILE some condition remain true

#name = input("Enter your name: ")
#age = int(input("Enter your age: "))
#food = input("Enter a food you like (q to quit): ")
num =  int(input("Enter a # between 1 - 10: "))

# continue prompt user to type their user while until it is true
#while name == "":

#while age < 0:

#while not food == "q":
    #print(F"You like {food}")    
    
    #food = input("Enter another food you like (q to quit): ")
 
#print("bye")

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a # between 1 - 10: "))

print(f"Your number is {num}")