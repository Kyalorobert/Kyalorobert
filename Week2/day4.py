week_log = [{"day": "Monday", "steps": 9200, "protocol": "OMAD", "cold_showe": True}, {"day": "Tuesday", "steps": 10500, "protocol": "2MAD", "cold_showe": True}, {"day": "Wednesday", "steps": 8800, "protocol": "OMAD", "cold_showe": False}, {"day": "Thursday", "steps": 11000, "protocol": "Autophagy Marathon", "cold_showe": True}, {"day": "Friday", "steps": 7600, "protocol": "OMAD", "cold_showe": True}]
print(week_log)

#Accessing Values inside nested Data
[{"day": "Monday", "steps": 9200, "protocol": "OMAD"}, {"day": "Tuesday", "steps": 10500, "protocol": "2MAD"}, {"day": "Wednesday", "steps": 8800, "protocol": "OMAD"}]
#first day's step count
print("Monday steps:", week_log[0]["steps"])

#Third day's protocol
print("Wednesday protocol:", week_log[2]["protocol"])

#Second day all details
print("Tuesday log:", week_log[1])

#LOOPING THRU' A DICTIONARY
week_log = [{"day": "Monday", "steps": 9200, "protocol": "OMAD",}, {"day": "Tuesday", "steps": 10500, "protocol": "2MAD"}, {"day": "Wednesday", "steps": 8800, "protocol": "OMAD"}, {"day": "Thursday", "steps": 11000, "protocol": "Autophagy Marathon"}, {"day": "Friday", "steps": 7600, "protocol": "OMAD",}]

for log in week_log:
    status = "Goal hit" if log["steps"] >= 8000 else "Below goal"
    print(log["day"], "-", status)

week_log = [{"day": "Monday", "steps": 9200, "protocol": "OMAD", "cold_shower": True}, {"day": "Tuesday", "steps": 10500, "protocol": "2MAD", "cold_shower": True}, {"day": "Wednesday", "steps": 8800, "protocol": "OMAD", "cold_shower": False}, {"day": "Thursday", "steps": 11000, "protocol": "Autophagy Marathon", "cold_shower": True}, {"day": "Friday", "steps": 7600, "protocol": "OMAD", "cold_shower": True}]

for log in week_log:
    status = "Cold shower done" if log["cold_shower"]==True else "Cold shower not done"
    print(log["day"], "-", status)

# A dictionary with a list as a value
weekly_summary = {"week": 1, "steps": [9200,10500, 8800, 11000, 7600, 9400, 10200], "protocols": ["OMAD", "2MAD", "OMAD", "Autophagy Marathon", "OMAD", "2MAD", "OMAD"], "cold_showers":6}
print("Week:", weekly_summary["week"])
print("Total days tracked:", len(weekly_summary["steps"]))
print("First day steps:", weekly_summary["steps"][0])
print("Average steps:", sum(weekly_summary["steps"])//len(weekly_summary["steps"]))

#NB sum()adds up all numbers in a list. Combine it with len() to calculate average without writing a loop.

clients = [{"name": "James", "goal": "fat loss", "bench_press_kg": 80, "weekly_sessions": 4},
           {"name": "Mwangi", "goal": "muscle gain", "bench_press_kg": 100, "weekly_sessions": 5},
           {"name": "Sandra", "goal": "enduarance", "bench_press_kg": 50, "weekly_sessions": 3},
           {"name": "Patrick", "goal": "fat loss", "bench_press_kg": 70, "weekly_sessions": 4}
]
print("Fat loss clients:")
for client in clients:
    if client["goal"] == "fat loss":
        print("-", client["name"], "| Bench:", client["bench_press_kg"], "kg | Sessions:", client["weekly_sessions"])

#EXERCISE

week_log = [{"day": "Monday", "steps": 9200, "protocol": "OMAD",}, {"day": "Tuesday", "steps": 10500, "protocol": "2MAD"}, {"day": "Wednesday", "steps": 8800, "protocol": "OMAD"}, {"day": "Thursday", "steps": 11000, "protocol": "Autophagy Marathon"}, {"day": "Friday", "steps": 7600, "protocol": "OMAD",}]

total = 0
for log in week_log:
    print(log["day"], "|", log["steps"], "|", log["protocol"])
    total += log["steps"]
average = total//len(week_log)
print()
print("Average steps:", average)