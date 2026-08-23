import time
import winsound
my_time = int(input("Please enter the time in seconds: "))
for i in range(0, my_time):
    seconds = (my_time - i) % 60
    minutes = (my_time - i) // 60
    hours = (my_time - i) // 3600
    print(f"Time left: {hours:02d}:{minutes:02d}:{seconds:02d}")
    time.sleep(1)
print("Hello, World!")
winsound.Beep(1000, 1500)  
