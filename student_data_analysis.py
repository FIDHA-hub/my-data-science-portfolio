import pandas as pd

data = {
    "Name": ["Anu", "Fathima", "Amina", "Sara", "Riya"],
    "Mark": [85, 90, 75, 95, 80],
    "Age": [20, 21, 20, 22, 21]
}

df = pd.DataFrame(data)

print("Student Dataset")
print(df)

print("\nFirst 3 Students")
print(df.head(3))

print("\nAverage Mark")
print(df["Mark"].mean())

print("\nHighest Mark")
print(df["Mark"].max())

print("\nLowest Mark")
print(df["Mark"].min())
