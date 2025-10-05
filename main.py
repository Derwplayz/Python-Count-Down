import time

my_time = int(input("Enter time in seconds: "))


for x in range(my_time, 0, -1):
    seconds = x % 60
    minutes = int(x/60) % 60
    hour = int(x/3600) % 24
    print(f'{hour}:{minutes:02}:{seconds:02}')
    time.sleep(1)


time.sleep(1)
print("time up")
