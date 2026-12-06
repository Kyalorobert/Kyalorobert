#Arithmetic Operations
morning_steps = 4200
afternoon_steps = 5000
total_steps = morning_steps + afternoon_steps
print(f"Total steps: {total_steps}")

steps_remaining = 10000 - total_steps
print(f"steps to reach 10000: {steps_remaining}")

weekly_target = 8000 * 7
print(f"Weekly step target: {weekly_target}")

daily_average = 65000/7
print(f"Daily average this week: {daily_average}")

#Interger Division
total_steps = 65000
days = 7

daily_average = total_steps // days
print(f"Daily Average: {daily_average} steps")

#Sets of 1000 steps in 65000
full_thousands = total_steps // 1000
print(f"Full thousands: {full_thousands}")

#Powe(**) How many steps in 2 weeks squared?
print(F"8000 to the power of 2: {8000 ** 2}")

#Storing Calculations in Variables
bench_press = 5
reps_per_set = 12
weight_per_rep = 80

total_reps = bench_press * reps_per_set
total_volume_kg = total_reps * weight_per_rep
reps_per_minute = total_reps // 4

print("===BENCH PRESS SESSION===")
print(f"Total Reps: {total_reps}")
print(f"Sets: {bench_press} sets")
print(f"Total Volume Lifted: {total_volume_kg} kg")
print(F"Reps per minute: {reps_per_minute} reps")

#COMPARISON OPERATORS IN ACTION(==, !=, <=, >=, >, <)
steps = 9200
water_glasses = 6
sleep_hours = 7
fasting = "OMAD"

#Did I hit my step target?
print(steps >= 8000)
#Did I drink exactly 8 glasses?
print(water_glasses==8)
#Did I sleep under 6 hours?
print(sleep_hours<=6)
#Am I on a fasting protocol?
print(fasting != "None")

#STRING OPERATIONS( + This operator joins two strings together.)
first_name = "Amerix"
greeting = "Welcome, " + first_name + "."
print(greeting)

skill = "Welding"
message = "Today's skill is " + skill + "."
print(message)

#Execise 
#Client's tracker
number_of_exercise = 6
sets_per_exercise = 4
reps_per_set = 10
average_weight_per_rep = 60
session_duration_in_minute = 45

total_sets = number_of_exercise * sets_per_exercise
total_reps = total_sets * reps_per_set
total_volume = total_reps * average_weight_per_rep
reps_per_minute = total_reps// session_duration_in_minute

print(f"Total Reps: {total_sets}")
print(F"Total Reps: {total_reps}")
print(f"Total Volume: {total_volume} kg lifted")
print(f"Reps per minute: {reps_per_minute}")
print(f'Exceeds 10000 kg target: {total_volume>=1000}')