#coding practices for week 6

import pandas as pd

jobs = [
    {"client": "Kamau", "boxes_used": 30, "price_per_box": 1800},
    {"client": "Mutua", "boxes_used": 48, "price_per_box": 2100},
    {"client": "Odhiambo", "boxes_used": 20, "price_per_box": 1600},
    {"client": "Wanjiru", "boxes_used": 60, "price_per_box": 2200}
]

df = pd.DataFrame(jobs)
print("Jobs")
print(df.to_string())

total = df["boxes_used"].sum()
print("Total boxes used:", total)

revenue = df["boxes_used"]* df["price_per_box"]
print("Revenue:", revenue)
total_revenue = revenue.sum()
print("Total revenue:", total_revenue)

patients = [
    {"name": "Alice",   "bp": 155, "glucose": 130, "creatine": 0.9},
    {"name": "Brian",   "bp": 120, "glucose": 118, "creatine": 1.5},
    {"name": "carol",   "bp": 148, "glucose": 142, "creatine": 1.0},
    {"name": "David",   "bp": 130, "glucose": 110, "creatine": 0.8},
    {"name": "Eve",     "bp": 160, "glucose": 98,  "creatine": 1.1},
    {"name": "Frank",   "bp": 125, "glucose": 115, "creatine": 0.7},
]

df = pd.DataFrame(patients)
hypentension_risk = (df["bp"]>140).sum()
diabetes_risk = (df["glucose"] > 126).sum()
kidney_risk = (df["creatine"] > 1.2).sum()

print("Hypentension risk:", hypentension_risk)
print("Diabetes risk:", diabetes_risk)
print("Kidney risk:", kidney_risk)

print(df.to_string)

