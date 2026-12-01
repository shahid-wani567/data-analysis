import matplotlib.pyplot as plt

# Student dataset
students = ["Aamir", "Shahid", "Zoya", "Umar", "Sara"]

math = [85, 92, 78, 65, 95]
physics = [80, 88, 82, 70, 91]
chemistry = [90, 85, 75, 68, 89]

# Calculate total and average
totals = []
averages = []
grades = []

for i in range(len(students)):
    total = math[i] + physics[i] + chemistry[i]
    average = total / 3

    totals.append(total)
    averages.append(average)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    grades.append(grade)

# Display report
print("\nSTUDENT PERFORMANCE REPORT")
print("-" * 65)
print(f"{'Name':<12}{'Total':<10}{'Average':<12}{'Grade'}")
print("-" * 65)

for i in range(len(students)):
    print(f"{students[i]:<12}{totals[i]:<10}{averages[i]:<12.2f}{grades[i]}")

# Class average
class_average = sum(averages) / len(averages)
print("\nClass Average:", round(class_average, 2))

# Top student
top_index = averages.index(max(averages))
print("Top Student:", students[top_index])

# Subject averages
print("\nSubject-wise Average:")
print("Math:", sum(math) / len(math))
print("Physics:", sum(physics) / len(physics))
print("Chemistry:", sum(chemistry) / len(chemistry))

# Student performance graph
plt.figure(figsize=(9, 5))
plt.bar(students, averages)
plt.title("Student Performance Analysis")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.savefig("student_performance.png")
plt.show()

# Subject performance graph
subjects = ["Math", "Physics", "Chemistry"]
subject_averages = [
    sum(math) / len(math),
    sum(physics) / len(physics),
    sum(chemistry) / len(chemistry)
]

plt.figure(figsize=(8, 5))
plt.bar(subjects, subject_averages)
plt.title("Subject-wise Performance")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.savefig("subject_performance.png")
plt.show()

print("\nProject completed successfully!")
