#WORKING WITH JSON
import json
daily_log = {
    "steps": 9200,
    "water_glasses": 8,
    "cold_shower": True,
    "fasting_protocol": "OMAD",
    "sleep_hours": 7.5
}

#Convert to JSON string
json_text = json.dumps(daily_log)
print("Type:", type(json_text))
print("JSON:", json_text)

#pretty print with indentation
pretty = json.dumps(daily_log, indent=2)
print("\nPretty JSON:")
print(pretty)

#indent=2 adds line breaks and indentation to make the output readable.

#json.loads(): JSON Text to Python
import json
#an API response might look like
api_response = '{"steps": 9200, "water_glasses": 8, "cold_shower": true, "protocol": "OMAD"}'
#Convert JSON string to python dictionary
data = json.loads(api_response) 

print("Type:", type(data))
print("Steps:", data["steps"])
print("Cold shower:", data["cold_shower"])
print("Protocol:", data["protocol"])

#Working with Json Files
with open("log.json", "w") as f:
    json.dump(daily_log, f, indent=2)
#Reading JSON from a file( use in Vs code):
with open("log.json", "r") as f:
    data = json.load(f)
import json
#Simulate writing
daily_log = {
    "steps": 9200,
    "water_glasses": 8,
    "cold_shower": True,
    "fasting_protocol": "OMAD",
    "sleep_hours": 7.5
}
json_string = json.dumps(daily_log, indent=2)
print("Saved JSON:")
print(json_string)
#Simulate reading it back
loaded_data = json.loads(json_string)
print("\nRead back as Python dict:")
for key, value in loaded_data.items():
    print(f" {key}: {value}")

#Navigating Nested JSON
#Real API responses often have nested data: dictionaries inside dictionaries or lists inside dictionaries.
#Navigate them by chaining square brackets.
import json
#Simulated API response with nested data
api_json ='''
{"client": "James Omondi",
"week" : 1,
"daily_logs": [
    {"day": "Monday", "steps": 9200, "protocol": "OMAD"},
    {"day": "Tuesday", "steps": 10500, "protocol": "2MAD"},
    {"day": "Wednesday", "steps": 8800, "protocol": "OMAD"},
    {"day": "Thursday", "steps":11000, "protocol": "Autophagy Marathon"},
    {"day": "Friday", "steps":7600, "protocol": "OMAD"},
    {"day": "Saturday", "steps": 5500, "protocol": "2MAD"}
]
}'''
data = json.loads(api_json)

print("Client:", data["client"])
print("Week:", data["week"])
print()

for log in data["daily_logs"]:
    status = "OK" if log["steps"] >= 8000 else "low"
    print(f" {log['day']}: {log['steps']} steps ({status})")

#JSON IN REAL BUSINESS
import json
#A welding workshop stores job records as json
# A welding workshop stores job records as JSON
job_json = '''
{
  "workshop": "Kamau Metalworks",
  "location": "Gikomba, Nairobi",
  "jobs": [
    {"client": "Wanjiru",  "item": "gate",        "material": "mild steel", "quote_kes": 28000, "paid": true},
    {"client": "Otieno",   "item": "window grills","material": "angle iron", "quote_kes": 14500, "paid": false},
    {"client": "Mwangi",   "item": "door frame",   "material": "hollow tube","quote_kes": 9800,  "paid": true},
    {"client": "Nzomo",    "item": "wheelbarow repair", "material": "square tube", "quote_kes": 4000, "paid": false}
  ]
}
'''

data = json.loads(job_json)
print("Workshop:", data["workshop"])
print("Location:", data["location"])
print()

total = 0
paid = 0
for job in data["jobs"]:
    status = "PAID" if job["paid"] else "PENDING"
    print(f"  {job['client']}: {job['item']} - KES {job['quote_kes']:,} [{status}]")
    total += job["quote_kes"]
    if job["paid"]:
        paid += job["quote_kes"]

print(f"\nTotal quoted: KES {total:,}")
print(f"Collected:    KES {paid:,}")
print(f"Outstanding:  KES {total - paid:,}")

#JSON and Error Handling
#Always wrap JSON parsing in a try-except block. If the JSON string is malformed, Python raises a json.JSONDecodeError.
import json
responses = [
    '{"steps": 9200, "protocol": "OMAD"}',
    'not valid json at all',
    '{"steps": 10500, "protocol": "2MAD"}'
]

for r in responses:
    try:
        data = json.loads(r)
        print(f"Parsed OK: {data['steps']} steps")
    except json.JSONDecodeError:
        print(f"Invalid JSON: {r[:30]}...")

#Exercise
#Create a Python dictionary called week_report that contains your name, a list of 5 daily step counts, 
#and the fasting protocols used each day. Convert it to a JSON string and print it. 
#Then load it back and compute the average steps from the list inside the JSON.

import json

week_report = {
    "name": "Robert",
    "steps": [9200, 10500, 8800, 11000, 7600],
    "protocols": ["OMAD", "2MAD", "OMAD", "Autophagy Marathon", "OMAD"]
}
print(type(week_report))
# Convert to JSON
json_str = json.dumps(week_report, indent=2)
print("JSON output:")
print(json_str)

# Load back and calculate average
loaded = json.loads(json_str)
avg = sum(loaded["steps"]) / len(loaded["steps"])
print(f"\nAverage steps for {loaded['name']}: {round(avg)}")