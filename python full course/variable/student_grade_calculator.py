# Goal: find the average score and decide pass or fail
print("\nStudent Grade Calculator")
name = input("Enter student name: ")
score1 = float(input("Enter first score: "))
score2 = float(input("Enter second score: "))
score3 = float(input("Enter third score: "))

total = score1 + score2 + score3
average = total / 3

print(f"The average score for {name} is {average}")
if average >= 50 :
    print("Congratulation! You passed.")

else:
    print("Sorry, you failed")