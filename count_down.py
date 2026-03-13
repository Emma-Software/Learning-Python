import time

#  How many seconds for the count down

the_time = int(input("Enter the time in seconds: "))

#  Looping over each second and displaying it in 
#  form of a digital clock

for i in range(the_time, 0, -1):
    seconds = i % 60
    minutes = int(i / 60) % 60
    hours = int(i / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

# Display messaage once timer is up 

print("TIME'S UP MAN")
