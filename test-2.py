import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Input student data
students = []
num_students = int(input("Enter number of students: "))

for i in range(num_students):
    name = input(f"\nEnter name of student {i+1}: ")
    professional_life = int(input(f"Enter Professional Life score for {name}: "))
    general_english = int(input(f"Enter General English score for {name}: "))
    english_it = int(input(f"Enter English for IT Environment score for {name}: "))
    web_design = int(input(f"Enter Web Design score for {name}: "))
    algorithm = int(input(f"Enter Algorithm score for {name}: "))
    esd = int(input(f"Enter ESD score for {name}: "))
    
    students.append({
        "Name": name,
        "Professional Life": professional_life,
        "General English": general_english,
        "English for IT Environment": english_it,
        "Web Design": web_design,
        "Algorithm": algorithm,
        "ESD": esd
    })

# Step 2: Convert to DataFrame
df = pd.DataFrame(students)

# Step 3: Calculate total and average
subject_columns = ["Professional Life", "General English", "English for IT Environment", 
                   "Web Design", "Algorithm", "ESD"]
df["Total"] = df[subject_columns].sum(axis=1)
df["Average"] = df["Total"] / len(subject_columns)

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
plt.figure(figsize=(10,5))
plt.bar(df["Name"], df["Average"], color="skyblue")
plt.title("Average Score per Student")
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()
