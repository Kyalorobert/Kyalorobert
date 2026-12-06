#LOOPS
for day in range (5):
    print("Steps goal: 8,000 steps")

for day in range (5):
    print("Day:", day, "Step goal: 8,000 steps")

for day in range (1, 11):
    print("Day:", day, "Steps goal: 8,000 steps")

#WHILE LOOP - keep repeating a block of code for as long as this condition is true.
glasses = 0
while glasses < 8:
    glasses = glasses + 1
    print("Glass", glasses, "done")

daily_steps = [3200, 7100,9800, 10500,6400,11200]
target = 10000
for steps in daily_steps:
    print(f"Checking {steps} steps")
    if steps >= target:
        print(f"Target hit on this day: {steps} steps. Stopping search.")
        break

daily_steps = [3200, 7100, 9800, 4100, 10500, 6400]
minimum = 7000
total = 0
valid_days = 0

for steps in daily_steps:
    if steps < minimum:
        print(f"Skipping {steps} (below minimum)")
        continue
    #Skip this day, go to the next
    total += steps
    valid_days +=1
print(f"\nValid days: {valid_days}")
print(f"Total steps (valid days): {total}")
print(f"Average: {total// valid_days}")

#Exercise day 5
daily_steps = [8200, 5100, 11300, 6800, 9400, 4200, 10100]
target = 8000

for steps in daily_steps:
    if steps >= target:
            print(f"Day: {steps} Hit target")
    else:
        print(f'Day: {steps} Missed target')

total = 0
valid_days = 0

for steps in daily_steps:
    if steps <5000:
        continue
    total += steps
    valid_days +=1

average = total // valid_days
print(f"Total (valid days): {total}")
print(f"Average: {average}")
print(f"\nValid days: {valid_days}")
day = 0
consecutive = 0
while True:
      if daily_steps[day] >= target:
        consecutive += 1
        day += 1
      else:
         break
print(f"Consecutive days hitting target from start: {consecutive}")


print(f"In my execution there were {valid_days} valid days, tallying {total} steps and {consecutive} consecutive days.")