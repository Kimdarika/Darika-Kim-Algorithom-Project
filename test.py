import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Input student data
students = []
num_students = int(input("Enter number of students: "))

for i in range(num_students):
    name = input(f"\nEnter name of student {i+1}: ")
    math = int(input(f"Enter Math score for {name}: "))
    science = int(input(f"Enter Science score for {name}: "))
    english = int(input(f"Enter English score for {name}: "))
    
    students.append({
        "Name": name,
        "Math": math,
        "Science": science,
        "English": english
    })

# Step 2: Convert to DataFrame
df = pd.DataFrame(students)

# Step 3: Calculate total and average
df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)
df["Average"] = df["Total"] / 3

# Step 4: Identify best and worst performers
best_student = df.loc[df["Average"].idxmax()]
worst_student = df.loc[df["Average"].idxmin()]

# Step 5: Display results
print("\n📊 Student Performance:")
print(df)

print("\n🏆 Best Student:")
print(best_student)

print("\n😔 Lowest Performing Student:")
print(worst_student)

# Step 6: Visualization
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Average"], color="skyblue")
plt.title("Average Score per Student")
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()
