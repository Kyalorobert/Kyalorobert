#Conditional Logic

steps = 9200
if steps >= 8000:
    print("Step target hit.")
print("Daily check complete.")

steps = 5000
if steps >= 8000:
    print("Step target hit.")
print("Daily check complete.")

#IF + ELSE 
steps = 7200
if steps >= 8000:
    print("Target hit. Well done.")
else:
    print(f"Target Missed {8000 - steps} more steps.")

steps = 9000
if steps >= 8000:
    print("Target hit. Well done.")
else:
    print(f"Target missed {8000-steps} more steps.")

#IF + ELIF + ELSE
steps = 8600
if steps >= 10000:
    print("Excellent. 10,000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8,000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5,000. Today was sedentary.")


steps = 11000
if steps >= 10000:
    print("Excellent. 10000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8,0000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5,000. Today was sedentary.")


steps = 9500
if steps >= 10000:
    print("Excellent. 10000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8,0000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5,000. Today was sedentary.")    


steps = 6000
if steps >= 10000:
    print("Excellent. 10000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8,0000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5,000. Today was sedentary.")

steps = 3000
if steps >= 10000:
    print("Excellent. 10,000 steps exceeded.")
elif steps >= 8000:
    print("On target. 8000 steps hit.")
elif steps >= 5000:
    print("Halfway. Below target but moving.")
else:
    print("Below 5000. Today wa sedentary.")

#COMBINING CONDITIONS USING and / or
steps = 9200
water_glasses = 8
cold_shower = True
sleep_hours = 7

if steps >= 8000 and water_glasses >= 8:
    print("Steps and water: both on target.")
else:
    print("Steps or water: below target.")

if sleep_hours >= 7 and cold_shower:
    print("Sleep and cold shower: both done.")
else:
    print("Sleep or cold shower missed.")

steps = 9200
water_glasses = 8
cold_shower = False
sleep_hours = 7

if steps >= 8000 and water_glasses >= 8:
    print("Steps and water: both on target.")
else:
    print("Steps or water: below target.")

if sleep_hours >= 7 and cold_shower:
    print("Sleep and cold shower: both done.")
else:
    print("Sleep or cold shower missed.")

#NESTED CONDITIONS
workout_done = True
weight_lifted_kg = 5200
personal_best_kg = 5000

if workout_done:
    print("Workout logged.")
    if weight_lifted_kg > personal_best_kg:
        print("New personal best! Previous:", personal_best_kg, "kg")
        print(f"New record {weight_lifted_kg} kg")
    else:
        print("Solid session. No new record today.")
else:
    print("Rest day. No workout logged.") 

workout_done = False
weight_lifted_kg = 5200
personal_best_kg = 5000

if workout_done:
    print("Workout logged.")
    if weight_lifted_kg > personal_best_kg:
        print("New personal best! Previous:", personal_best_kg, "kg")
        print(f"New record {weight_lifted_kg} kg")
    else:
        print("Solid session. No new record today.")
else:
    print("Rest day. No workout logged.") 


#EXERCISE
#DAILY DISCIPLINE GRADER

steps = 7500
sleep_hours = 6
water_glasses = 5
cold_shower = False
pages_read = 15

if steps >= 10000:
    print("Excellent to hit 10000 steps.")
elif steps >= 7500:
    print("Good to hit 7,500 steps.")
else:
    print("Needs to achieve the target.")

if sleep_hours >= 7 and water_glasses >=8:
    print("Sleep and water: both good.")
else:
    print("Sleep or water: both low")

if cold_shower:
    print("Completed the shower.")
else:
    print("Skipped the shower.")

if pages_read >=10:
    print("Good to read more than 10 pages.")
else:
    print("Low to read less than 10 pages.")


#Summary
print(f'I did hit more than {steps} steps yet my {sleep_hours} hours sleep pattern and my {water_glasses} glass intake of water was low. Unfortunately, I did skip {cold_shower} but achieved to read {pages_read} more pages.')