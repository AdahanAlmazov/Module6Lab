# Adahan 
# 11/13/2025
# Problem 1: Use a for statement and random.randrange to print 10 random integers between 25 and 35.

import random
import math

for i in range(10):
    num = random.randrange(25, 36)  # 36 is exclusive
    print(num)

#Problem2:

odd_num = random.randrange(1, 101, 2)  # start=1, stop=101, step=2 ensures odd numbers
print(f"Random odd integer between 0 and 100: {odd_num}")

#Problem3:

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day_selected = random.choice(days)
print(f"Randomly selected day: {day_selected}")

#Problem4:

terms = 1000000  # more terms = better approximation
approx_pi = 0
for k in range(terms):
    approx_pi += ((-1) ** k) / (2 * k + 1)
approx_pi *= 4

print(f"Approximated pi: {approx_pi}")
print(f"math.pi: {math.pi}")

#Problem5:

radians = float(input("Enter angle in radians: "))
degrees_calc = radians * 180 / math.pi
degrees_math = math.degrees(radians)

print(f"Degrees (calculated): {degrees_calc}")
print(f"Degrees (math.degrees): {degrees_math}")

#Problem6:

n = int(input("Enter a non-negative integer: "))

# Calculate factorial using for loop
fact = 1
for i in range(1, n + 1):
    fact *= i

fact_math = math.factorial(n)

print(f"Factorial (calculated using loop): {fact}")
print(f"Factorial (math.factorial): {fact_math}")