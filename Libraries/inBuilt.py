"""
import random
print("Random number between 1 and 10:", random.randint(1,10))
n=random.random()
print("Random decimal between 0 and 1:", round(10*n,0))
list=[1 ,6,4,8,12,3,5,7,9,10]
random.shuffle(list)
print("Randomly shuffled list:", list)
print("ur no is:", random.choice(list))

"""

import datetime
now=datetime.datetime.now()
print("Current date and time:", now)
lastDay=now-datetime.timedelta(days=1,hours=2,minutes=30)
print("Last day was:", lastDay)

formatDate=now.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date and time:", formatDate)