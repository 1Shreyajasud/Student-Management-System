# Student details
roll = input("Enter Roll Number: ")
name = input("Enter Student Name: ")
m1 = int(input("Enter Marks 1: "))
m2 = int(input("Enter Marks 2: "))
m3 = int(input("Enter Marks 3: "))

print("Roll Number:", roll)
print("Name:", name)
print("Marks:", m1, m2, m3)

# Display menu
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add Student")

    elif choice == "2":
        print("View Students")

    elif choice == "3":
        print("Search Student")

    elif choice == "4":
        print("Report")

    elif choice == "5":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")

# Store student records
students = []

# Create student details
student = {
    "roll": "1",
    "name": "Amit",
    "m1": 80,
    "m2": 70,
    "m3": 90
}

# Add student to list
students.append(student)

# Display student records
print(students)

# Calculate total and percentage
total = student["m1"] + student["m2"] + student["m3"]
percentage = total / 3

print("Total Marks:", total)
print("Percentage:", percentage)

# Check Pass or Fail
if percentage >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")

# Save student records
file = open("students.txt", "w")

file.write(student["roll"] + "," + student["name"] + "," +
           str(student["m1"]) + "," +
           str(student["m2"]) + "," +
           str(student["m3"]))

file.close()

print("Records saved successfully")

# Load student records
file = open("students.txt", "r")

data = file.read()
print(data)

file.close()