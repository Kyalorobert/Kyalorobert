
import numpy as np 
import pandas as pd

steps = np.array([9200, 10500, 8800, 11000, 7600, 9400, 10200])
print("steps array:", steps)
print("type:", type(steps))
print("dtype:", steps.dtype)
print("shape:", steps.shape)


# Zeros and ones
print("\nnp.zeros(5):", np.zeros(5))
print("np.ones(5):", np.ones(5))

# Range of numbers
print("np.arange(1, 8):", np.arange(1, 8))

# Evenly spaced
print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))
print("np.linspace(10, 14, 5):", np.linspace(10, 14, 5))
print("np.linspace(1, 4, 10):", np.linspace(1, 4, 10))

#Vectorized steps
data = [9200, 10500, 8800, 11000, 7600, 9400, 10200]
steps = np.array(data)
goal = 10000

deficit = steps - goal
print("Steps vs 10k goal:", deficit)

pct = (steps / goal * 100).round(1)
print("Percentage in goal hit:", pct)

hit = steps >= goal
print("Hit goal:", hit)
print("Hitting the goal:", steps[hit])

steps_28 = np.array([
    9200, 10500, 8800, 11000, 7600, 9400, 10200,
    8900, 10800, 9100, 11200, 7900, 10000, 9700,
    9500, 10300, 8600, 11500, 8200, 9800, 10600,
    9000, 10100, 8400, 10900, 7500, 9600, 10400
])

print(f"28-day step analysis")
print(f" Mean:         {np.mean(steps_28):,.0f}")
print("Mean:",          np.mean(steps_28).round(0))
print(f"  Days 10k+:   {np.sum(steps_28 >= 10000)}/28")

import numpy as np

steps = np.array([9200, 10500, 8800, 11000, 7600, 9400, 10200])
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

print("First 3 days:", steps[:3])
print("Last 2 days:", steps[-2:])
print("Weekend:", steps[5:])

first_10k = np.argmax(steps >= 10000)   # index of first True
print(f"First 10k+ day: {days[first_10k]} with {steps[first_10k]:,} steps")

sorted_steps = np.sort(steps)
print("Steps sorted low to high:", sorted_steps)

df = pd.DataFrame({
    "day":      ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "steps":    [9200, 10500, 8800, 11000, 7600, 9400, 10200],
    "sleep_hr": [7.5, 8.0, 6.5, 7.0, 9.0, 7.5, 8.0],
})

# Pull a column as a NumPy array
steps_arr = df["steps"].to_numpy()
print("NumPy array from pandas column:", steps_arr)
print("Type:", type(steps_arr))

df["steps_norm"] = (df["steps"] - df["steps"].min()) / (df["steps"].max() - df["steps"].min())