daily_habits = [" 8 glasses of water", "8000 steps", "cold shower", "OMAD fast", "workout"]
print(daily_habits)

print(daily_habits[0])
print(daily_habits[-1])
print("Second to last:", daily_habits[-2])

daily_habits = [" 8 glasses of water", "8000 steps", "cold shower", "OMAD fast", "workout"]
for habit in daily_habits:
    print("Habit:", habit)


weeky_steps = [9200, 10500, 8800, 11000, 7600,9400,10200]
for steps in weeky_steps:
    if steps >= 10000:
        print(steps, "steps - Goal exceeded")
    elif steps >= 8000:
        print(steps, "steps - Goal hit")
    else:
        print(steps, "steps - Below goal")

skills_learned = ["welding", "tilting", "copywriting", "phone repair"]
if "welding" in skills_learned:
    print("Welding is in the list.")
if "beekeeping" not in skills_learned:
    print("Beekeeping not found. Add it to the list.")

fasting_protocols= ["OMAD", "2MAD", "16:8", "Autophagy Marathon"]
print("Before:", fasting_protocols)

#updating the 3rd item(index2)
fasting_protocols[-2] = "Extended 72hrs"
print("After:", fasting_protocols)

#Exercise 
week_steps = [9200, 7400,10500, 8800, 6900,11000, 9600]
for steps in weeky_steps:
    if steps >= 8000:
        print(steps,"steps - Goal hit")
    else:
        print(steps, "steps - Goal not hit")

        
print("Days tracked:", len(weeky_steps))