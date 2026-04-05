# Logical Operator = evaluate multiple condition (or, and, not)
# Or = at least one condition must be True
# And = both condition must be True
# Not  = inverts the condition (not, False, not True)

temp = 25
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled")

else:
    print("The outdoor event is still scheduled")