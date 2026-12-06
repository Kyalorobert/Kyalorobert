import math
#square root
print("Square root of 144:", math.sqrt(144))
#Round down and round up
print("Floor of 7.9:", math.floor(7.9))
print("Ceiling of 7.1:", math.ceil(7.1))
#Pi
print("Pi:", math.pi)
#Power: 2 to the power of 10
print("2 to the 1oth:", math.pow(2, 10))

#Calculate how many full rest days fit into the training programme
total_days = 50
training_days_per_week = 5
weeks = total_days / 7

print(f"Total days: {total_days}")
print(f"Full weeks: {math.floor(weeks)}")

#Distance calculations using pythagros
walk_east = 3.0 #km
walk_north = 4.0 #km
distance = math.sqrt(walk_east**2 + walk_north**2)
print(f"Direct distance: {distance} km")

#The random Module
# random generates random numbers and makes random choice. Useful for simulations, and selecting random items.
import random

#Random integer between 1 and 10(inclusive)
print("Random number:", random.randint(1, 10))

#Random float between 0 and 1
print("Random float:", random.random())

#Random choice from a list 
skills = ["welding", "tilting", "upholstery", "phone repair", "copywriting"]
print("Today's skill focus:", random.choice(skills))

#Shuffle a list
random.shuffle(skills)
print("Shuffled:", skills)

import random
print("Stimulated step counts for this week:")
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for day in days:
    steps = random.randint(5000, 13000)
    status = "OK" if steps >= 8000 else "low"
    print(f" {day}: {steps} steps ({status})")

#The datetime Module
#datetime works with dates and times.
#You can get today's date, format it as text, and calculate the number of days between two dates.

from datetime import datetime, date

#Today's date and time
now = datetime.now()
print("Current datetime:", now)

#Just the date
today = date.today()
print("Today:", today)
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

#Days between two dates
start = date(2025, 1,1)
end = date(2025,12,31)
delta = end - start
print("Days in 2025:", delta.days)

#IMPORTING SPECIFIC FUNCTIONS
#from module import function.

from math import sqrt, floor, ceil
from random import randint, choice
#No need to write math.sqrt() or random. randint()

print("Square root of 225:", sqrt(225))
print("Floor of 9.7:", floor(9.7))

protocols = ["OMAD", "2MAD", "Autophagy Marathon"]
print("Today's protocol:", choice(protocols))
print("Random step bonus:", randint(100, 500), "steps")

#Write function generate_week() that uses random to stimulate a week 
#of a step counts(7 days, each between 6000 and 12000 steps). The 
#function should print each day's count, calculate the average using math.floor() to
# round it down, and print how many days were at or above 8000 steps.

import math
import random

def generate_week():
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    total = 0
    goal_days = 0

    for day in days:
        steps = random.randint(6000, 12000)
        total += steps
        if steps >= 8000:
            goal_days += 1
        print(f" {day}: {steps} steps")
    avg = math.floor(total/7)
    print(f"\nAverage steps : {avg}")
    print(f"Days on goal : {goal_days}/7")

generate_week()


