def get_status(steps):
    if steps >= 10000:
        return "Exceeded"
    elif steps >= 8000:
        return "Hit"
    else:
        return "Missed"

result = get_status(9200)
print(result)

weekly_steps = [9200, 10500, 8800, 11000,7600,9400, 10200]

for i, step in enumerate(weekly_steps):
    print(f"Day {i+1}: {weekly_steps[i]} steps - {get_status(step)}")