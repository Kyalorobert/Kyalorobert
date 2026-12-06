daily_log = {"steps": 9200, "water_glasses": 8, "cold_shower": True, "fasting_protocol": "OMAD", "sleep_hour": 7.5}
print(daily_log)
print("Steps today:", daily_log["steps"])
print("Cold shower:", daily_log["cold_shower"])
print("protocols:", daily_log["fasting_protocol"])

#You can use .get("key") to access value safely. if the key doesn't exist. It returns none instead of an error.
daily_log.get("water_glasses") 
daily_log.get("workout")

daily_log = {"steps": 9200, "water_glasses": 8, "cold_shower": True, "fasting_protocol": "OMAD", "sleep_hour": 7.5}
daily_log["pages_read"] = 30 #adding a new key
print("After adding pages_read:", daily_log) 
daily_log["steps"] = 10400
print("After updating steps:", daily_log)

#Deleting a Key- use del to remove a key and its value from a dictionary
daily_log = {"steps": 9200, "water_glasses": 8, "cold_shower": True, "fasting_protocol": "OMAD", "junk_entry": "delete me"}
del daily_log["junk_entry"]
print(daily_log)

#Checking if a key exists
daily_log = {"steps": 9200, "water_glasses": 8, "cold_shower": True, "fasting_protocol": "OMAD"}
if "steps" in daily_log:
    print("steps recorded:", daily_log["steps"])

if "sleep_hours" in daily_log:
    print("Sleep hours not logged yet.")

#loop thru' keys and values together for key, value
daily_log = {"steps": 9200, "water_glasses": 8, "cold_shower": True, "fasting_protocol": "OMAD", "sleep_hour": 7.5}
for key, value in daily_log.items():
    print(key, ":", value)


#Practical dictionary
client = {"name": "James", "weight_kg": 84.5, "goal": "fat loss", "fasting_protocal": "2MAD", "bench_press_kg": 80, "weekly_sessions": 4}
print("Client profile:")
for key, value in client.items():
    print(f" {key}: {value}")
print()

if client["bench_press_kg"] >= 80:
    print("Bench press goal reached.")

#EXERCISE
my_log = {"steps": 7200, "water_glasses": 7, "cold_shower": True, "fasting_protocol": "OMAD", "sleep_hour": 8}
for key, value in my_log.items():
    print(key, ":", value)
print()

if my_log["steps"] >= 8000:
    print("Steps goal hit.")
else:
    print("Steps goal missed.")