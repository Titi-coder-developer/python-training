# for loop = execute a block of code a fixed number of times. 
#             You can interest over a range, string, sequence, etc.

credits_card = "1234-5678-9012-3456"
# example if we are ask to count in 10. we use range
#for x in range(1, 11):
#    print(x)
#    print("HAPPY NEW YEAR!")

# To count back. we use reversed
#for x in reversed(range(1, 11)):
#    print(x)

#print("HAPPY NEW YEAR!")

# To count by 2
#for x in range(1, 11, 3):
   # print(x)

# Let create a credit card number
for x in credits_card:
   print(x)

for x in range(1, 21):
   if x == 13:
      #continue
      break
   else:
      print(x)