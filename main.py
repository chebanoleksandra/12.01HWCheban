import pandas as pd
import numpy as np

# 1
print("1.")
temps = pd.Series(
    [2, -1, 3, 0, 4],
    index=["Mon", "Tue", "Wed", "Thu", "Fri"],
    name="temperature"
)
print(temps)
print("1.1")
print("Wednesday temperature:", temps["Wed"])
print("1.2")
print("Mean:", temps.mean())
print("Min temperature:", temps.min())
print("Max temperature:", temps.max())

# 2
prices = pd.Series([100, 250, 80, 300, 120], name="prices")
print("2.")
print(prices)
print("2.1. Prices >= 120:")
prices_filtered = prices[prices >= 120]
print(prices_filtered)
print("2.2. Prices +10%:")
prices_up = prices + (prices / 10)
print(prices_up)

# 3, 4
students = pd.DataFrame({
    "name": ["Oleh", "Ira", "Maksym", "Anna"],
    "age": [19, 20, 18, 21],
    "score": [88, 91, 76, 95]
})
print("3.")
print(students)
print("3.1. Dtypes:")
print(students.dtypes)
print("3.2")
print(students[["name", "score"]])

# 4
print("4.1. Second row (iloc):")
print(students.iloc[1])
students_with_name_index = students.set_index("name")
print("4.2. Row for Ira (loc):")
print(students_with_name_index.loc["Ira"])

# 5
bonus = students["score"] * 0.05
print("5.1. Bonus series:")
print(bonus)
print("5.2. Add bonus:")
students["bonus"] = bonus
print(students)
print("5.3. Students with score >= 90:")
print(students[students["score"] >= 90])
