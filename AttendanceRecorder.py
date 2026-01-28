# List to store student names
students = []

# Dictionary to store attendance
attendance = {}

# Input number of students
n = int(input("Enter number of students: "))

# Take student names
for i in range(n):
    name = input("Enter student name: ")
    students.append(name)

# Mark attendance
for student in students:
    status = input(f"Is {student} present? (P/A): ")
    
    if status == "P" or status == "p":
        attendance[student] = "Present"
    else:
        attendance[student] = "Absent"

# Count present students
present_count = 0
for student in attendance:
    if attendance[student] == "Present":
        present_count += 1

# Calculate attendance percentage
attendance_percentage = (present_count / n) * 100

# Display summary report
print("\n<<< Attendance Summary >>>")
for student in attendance:
    print(student, ":", attendance[student])

print("Total Students:", n)
print("Present Students:", present_count)
print("Attendance Percentage:", attendance_percentage, "%")
