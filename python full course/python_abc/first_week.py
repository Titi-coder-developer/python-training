# Age Validator

#create a Variable and ask the user their age
age  = int(input("what is your age? "))

# Check  if they are Minor, adult or senior.
if age < 18:
    print("You are Minor")
elif age <= 60:
    print("You are Adult")
else:
    print("You are Senior")