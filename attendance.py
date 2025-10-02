from pymongo import MongoClient
from datetime import datetime

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017")

# Database
db = client["sample_db"]

# Collections
students_col = db["students"]
attendance_col = db["attendance"]

# Add a new student
def add_student(name, roll):
    student = {"name": name, "roll_number": roll}
    students_col.insert_one(student)
    print(f"Student {name} added.")

# View all students
def view_students():
    for student in students_col.find():
        print(student)

# Mark attendance
def mark_attendance(roll, status):
    student = students_col.find_one({"roll_number": roll})
    if student:
        attendance = {
            "roll_number": roll,
            "name": student["name"],
            "date": datetime.today().strftime("%Y-%m-%d"),
            "status": status
        }
        attendance_col.insert_one(attendance)
        print(f"Attendance marked for {student['name']} as {status}")
    else:
        print("Student not found.")

# View attendance
def view_attendance():
    for record in attendance_col.find().sort("date", -1):
        print(record)

# Delete a student
def delete_student(roll):
    students_col.delete_one({"roll_number": roll})
    attendance_col.delete_many({"roll_number": roll})
    print(f"Deleted student and all their attendance records.")

def menu():
    while True:
        print("\n--- Student Attendance System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Attendance")
        print("4. View Attendance")
        print("5. Delete Student")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Student Name: ")
            roll = input("Roll Number: ")
            add_student(name, roll)
        elif choice == "2":
            view_students()
        elif choice == "3":
            roll = input("Roll Number: ")
            status = input("Status (Present/Absent): ")
            mark_attendance(roll, status)
        elif choice == "4":
            view_attendance()
        elif choice == "5":
            roll = input("Roll Number to delete: ")
            delete_student(roll)
        elif choice == "0":
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()
