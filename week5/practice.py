import pandas as pd
data = {
    "day":        ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "eggs":       [312, 298, 320, 305, 290, 315, 308],
    "feed_kg":    [18.5, 18.0, 19.2, 18.8, 17.5, 18.6, 19.0],
    "deaths":     [0, 1, 0, 0, 2, 0, 0],
    "pen":        ["A", "A", "A", "B", "B", "B", "A"],
}

df = pd.DataFrame(data)
print(df.to_string())

print("\nShape:", df.shape)
print("\nSummary in Statistics:",)
print(df[["eggs", "feed_kg", "deaths"]].describe().round(1).to_string)