def average(speeds, limit):

    sum = 0
    above_limit = []

    for i in speeds:
        sum = sum + i

    avg = sum/len(speeds)

    for i in speeds:
        if i > limit:
         above_limit.append(i)

    return avg, above_limit

# speed_value = False
# limit_value = False

# speed = input('Enter speed: ')
# speed_list = speed.split()

# if speed == "":
#    print('No speed entered\nPlease enter the speed')
# else:
#     try:
#       speeds = list(map(float, speed_list))
#       speed_value = True
#     except ValueError:
#        print('Please enter valid input')
#        speed_value = False

# if speed_value:
#     limit = input('Enter limit: ')

#     if limit == "":
#        print('No limit entered\nPlease enter the limit')

#     else:
#        try:
#         limit = float(limit)
#         limit_value = True
#        except ValueError:
#           print('Please enter valid input') 
#           limit_value = False

# else:
#    print('Try Again')

# if speed_value and limit_value:
#   print(average(speeds, limit))

assert average([10, 20, 30], 15) == (20, [20, 30])
assert average([5, 28, 48, 30, 39], 30) == (30, [48, 39])
assert average([1, 2, 3, 4, 5, 6, 7, 8, 9], 4) == (5, [5,6,7,8,9])

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("speed_readings.csv")

x = df['Time']
y = df['Speed']

plt.plot(x,y)

plt.xlabel("Time(in mins)")
plt.ylabel("Speed(in m/s)")
plt.title("Speed vs Time")

plt.show()