import time

my_time = int(input("Enter the time in seconds: "))
# to count backward
for x in range(my_time, 0, -1):
#for x in range(0, my_time):
    # let calculate seconds and minute and hours
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("Time's up!")
