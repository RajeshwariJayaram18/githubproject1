
# Math module

import math

# 1. Square root
print(math.sqrt(64))

# 2. Power
print(math.pow(3, 2))

# 3. Factorial
print(math.factorial(4))

# 4. Ceiling
print(math.ceil(4.2))

# 5. Floor
print(math.floor(4.8))

# 6. Absolute value
print(math.fabs(-25))

# 7. Value of pi
print(math.pi)

# 8. Greatest common divisor
print(math.gcd(12, 18))

# 9. Remainder
print(math.fmod(10, 3))

# 10. Convert degrees to radians
print(math.radians(180))

# Random module

import random

# 1. Random number
print(random.random())

# 2. Random integer
print(random.randint(1, 100))

# 3. Select a random fruit
fruits = ["Apple", "Mango", "Orange", "Banana"]
print(random.choice(fruits))

# 4. Shuffle a list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)

# 5. Select multiple random items
print(random.sample(fruits, 2))

# 6. Random number between 10 and 50
print(random.randrange(10, 50))

# 7. Random floating-point number
print(random.uniform(1, 10))

# Date time module

import datetime

# 1. Today's date
today = datetime.date.today()
print(today)

# 2. Current date and time
now = datetime.datetime.now()
print(now)

# 3. Current year
print(today.year)

# 4. Current month
print(today.month)

# 5. Current day
print(today.day)

# 6. Current time
print(now.time())

# 7. Format date
print(now.strftime("%d-%m-%Y"))

# 8. Format time
print(now.strftime("%H:%M:%S"))

# 9. Find a future date
future = today + datetime.timedelta(days=10)
print(future)

# 10. Find the weekday
print(today.strftime("%A"))

# Pandas module

import pandas as pd

data = {
    "Name": ["Arun", "Ravi", "Priya", "Kumar"],
    "Age": [21, 22, 20, 23],
    "Mark": [85, 90, 95, 75]
}

df = pd.DataFrame(data)

# 1. Display complete data
print(df)

# 2. Display first two rows
print(df.head(2))

# 3. Display last two rows
print(df.tail(2))

# 4. Display column names
print(df.columns)

# 5. Display data types
print(df.dtypes)

# 6. Display statistical information
print(df.describe())

# 7. Display only Name column
print(df["Name"])

# 8. Display students with marks above 80
print(df[df["Mark"] > 80])

# 9. Calculate average marks
print(df["Mark"].mean())

# 10. Find highest mark
print(df["Mark"].max())

# Numpy module

import numpy as np

# 1. Create an array
arr = np.array([10, 20, 30, 40, 50])
print(arr)

# 2. Add values
print(arr + 10)

# 3. Subtract values
print(arr - 5)

# 4. Multiply values
print(arr * 2)

# 5. Divide values
print(arr / 2)

# 6. Find sum
print(np.sum(arr))

# 7. Find average
print(np.mean(arr))

# 8. Find maximum
print(np.max(arr))

# 9. Find minimum
print(np.min(arr))

# 10. Find standard deviation
print(np.std(arr))

# 11. Create an array of zeros
print(np.zeros(5))

# 12. Create an array of ones
print(np.ones(5))

# 13. Generate numbers from 1 to 10
print(np.arange(1, 11))

# 14. Reshape an array
numbers = np.array([1, 2, 3, 4, 5, 6])
print(numbers.reshape(2, 3))

# matplotlib module

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

plt.plot(x, y, marker="o")
plt.title("Line Graph")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()

