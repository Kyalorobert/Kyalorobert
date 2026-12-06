weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000,9600]
goal_days = []
for steps in weekly_steps:
    if steps >= 8000:
        goal_days.append(steps)
print(goal_days)

weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000,9600]
goal_days = [steps for steps in weekly_steps if steps >= 8000]

print(goal_days)

#Convert steps to kilometres(assuming 1.3km per 1000 steps)
weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000,9600]
#convert each step count to km
km_walked = [round(s * 1.3/ 1000,2) for s in weekly_steps]
print("Steps:", weekly_steps)
print("km :", km_walked)

#Convert steps to calories(approximately 0.04 calories per step)
weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000,9600]
calories = [round(s * 0.04, 2) for s in weekly_steps]
print("Calories Burned:", calories)

#Filtering a list of dictionaries
clients = [
    {"name": "James", "goal": "fat loss", "sessions": 4},
    {"name": "Liam", "goal": "muscle gain", "sessions": 5},
    {"name": "Sarah", "goal": "enduarance", "sessions": 3},
    {"name": "Jenny", "goal": "enduarance", "sessions": 4},
    {"name": "Victor", "goal": "fat loss", "sessions": 3},
    {"name": "Mukasa", "goal": "muscle gain", "sessions": 4}
]
#Get names of all fat loss clients
fat_loss_names = [c["name"] for c in clients if c["goal"]== "fat loss"]
print("Fat loss clients:", fat_loss_names)

#Get all clients with 4 or more sessions per week
active_clients = [c["name"] for c in clients if c["sessions"] >= 4]
print("Active clients:", active_clients)

#BUILD A STATUS LIST
weekly_steps = [9200, 7500, 10500, 8800, 6900, 11000,9600]
#Build a list of status strings for each day
statuses = ["Goal hit" if s >= 8000 else "Below goal" for s in weekly_steps]

for i, status in enumerate(statuses):
    print(f"Day {i+1}: {weekly_steps[i]} steps - {status}")

#You have a list of weekly steps counts for four different people. Use a list of
#compression to:(1) build a list of all step counts that are above 10000 from any person and
#(2) build a list of names of people whose averae steps for the week is above 9000

people =[
    {"name": "Eva", "steps": [9200, 3000, 10500, 8800, 11000, 5000, 12000]},
    {"name": "Edith", "steps":[10000, 2800,9000,7500,11000,13000, 9500]},
    {"name": "Perpetua", "steps":[8900,10000, 6400, 11150, 5000, 15000, 12500]},
    {"name": "Margaret", "steps":[7000, 9100, 12000, 9500, 6000, 11000, 7500]},
    {"name": "Lavin", "steps":[4500, 11000, 14000, 1000, 9800,5500, 10050]}
]

all_steps =[step for person in people for step in person["steps"]]
high_steps = [step for step in all_steps if step > 10000]
print("Steps above 10000:", high_steps)

#Names with average steps above 9000
high_avg_names = [person["name"] for person in people if sum(person["steps"])/ len(person["steps"]) > 9000]
print("High average performers:", high_avg_names)