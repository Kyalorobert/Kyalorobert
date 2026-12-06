#FUNCTION
# A function is a reusable block of code with a name.
# You create it using def followed by name followed by parentheses.

def show_daily_goal():
    print("Steps goal: 8,000 steps")

def check_steps(steps):
    if steps >= 100000:
        print(steps, "Steps - Goal exceeded")
    elif steps >= 8000:
        print(steps, "steps - Goal hit")
    else:
        print(steps, "steps - Below goal")

#Call different values
check_steps(9200)
check_steps(7500)
check_steps(11000)

def log_day(day, steps, protocol):
    print(f'{day}: {steps} steps | Protocal: {protocol}')
log_day("Monday", 9200, "OMAD")
log_day("Tuesday", 10500, "2MAD")
log_day("Wednesday", 8800, "Autophagy Marathon")

#Return  exits the function and sends a value back to the caller.

def calculate_average_steps(steps_list):
    total = sum(steps_list)
    average = total/ len(steps_list)
    return average
weekly_steps = [9200, 10500, 8800, 11000,7600,9400, 10200]
avg = calculate_average_steps(weekly_steps)
print('Average steps this week:', avg)

weekly_steps = [9200, 10500, 8800, 11000,7600,9400, 10200]
def get_status(steps):
    if steps >= 10000:
        return "Exceeded"
    elif steps >= 8000:
        return "Hit"
    else:
        print(steps, "steps - Missed")
    return "Missed"
my_steps = 9200
result = get_status(my_steps)
print(result)
for steps in weekly_steps:
    print(f"{steps} steps: {get_status(steps)}")


def print_client(client):
    print(f"Name    : {client['name']}")
    print(f"Goal    : {client['goal']} per kg")
    print(f"Sessions: {client['weekly_sessions']} per week")
    print()
clients = [{"name": "James", "goal": "fat loss", "bench_press_kg": 80, "weekly_sessions": 4},
           {"name": "Mwangi", "goal": "muscle gain", "bench_press_kg": 100, "weekly_sessions": 5},
           {"name": "Sandra", "goal": "enduarance", "bench_press_kg": 50, "weekly_sessions": 3},
           {"name": "Patrick", "goal": "fat loss", "bench_press_kg": 70, "weekly_sessions": 4}
]

for client in clients:
    print_client(client)

#EXERCISE
def day_report(steps, water, protocal):
    print("===Daily Report===")
    print(f"Steps   :{steps}")
    print(f"Water   :{water} glasses")
    print(f"Protoal :{protocal}")
    print()
def hit_goal(steps):
    return steps >= 8000
day_report(9200, 8, "OMAD")
day_report(7600, 6, "2MAD")
day_report(11000, 9, "Autophagy Marathon")

print("Goal hit(9200)?", hit_goal(9200))
print("Goal hit (7600)?", hit_goal(7600))