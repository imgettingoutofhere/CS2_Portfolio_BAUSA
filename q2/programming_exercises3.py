# Problem 1: Science Club Supply Orgnaizer

print("Science Club Supply Organizer")
supplies = ["Glue", "Scissors", "Paper"]

print("Original Supplies:")
print(supplies)
supplies.append("Tape")

print("After Adding Tape:")
print(supplies)
supplies.insert(1, "Markers")

print("After Inserting Markers:")
print(supplies)
supplies.remove("Glue")

print("After Removing Glue:")
print(supplies)
print("Total Supplies:", len(supplies))

# Problem 2: Classroom Attendance Counter

print("Classroom Attendance Counter")

attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]

for i in range(len(attendance)):
    print(f"Student {i + 1}: {attendance[i]}")

present_count = attendance.count("Present")
absent_count = attendance.count("Absent")

total_students = len(attendance)

print("\nAttendance Summary")
print("Total Students:", total_students)
print("Present:", present_count)
print("Absent:", absent_count)
