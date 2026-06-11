import json
import os

# -------------------------------
# LOAD DATA
# -------------------------------
if os.path.exists("students.json"):
    with open("students.json", "r") as file:
        students = json.load(file)
else:
    students = {}

# -------------------------------
# LOGIN SYSTEM
# -------------------------------
print("===== STUDENT MANAGEMENT SYSTEM =====")

username = input("Username: ")
password = input("Password: ")

if username != "admin" or password != "1234":
    print("Invalid Login!")
    exit()

print("Login Successful!")

# -------------------------------
# SAVE FUNCTION
# -------------------------------
def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

# -------------------------------
# GRADE FUNCTION
# -------------------------------
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

# -------------------------------
# MAIN MENU
# -------------------------------
while True:

    print("\n")
    print("===== MENU =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    # ---------------------------
    # ADD STUDENT
    # ---------------------------
    if choice == "1":

        roll_no = input("Enter Roll Number: ")

        if roll_no in students:
            print("Student Already Exists!")
            continue

        name = input("Enter Name: ")
        age = input("Enter Age: ")

        marks = int(input("Enter Marks: "))
        attendance = input("Attendance (Present/Absent): ")

        grade = calculate_grade(marks)

        students[roll_no] = {
            "Name": name,
            "Age": age,
            "Marks": marks,
            "Grade": grade,
            "Attendance": attendance
        }

        save_data()
        print("Student Added Successfully!")

    # ---------------------------
    # VIEW STUDENTS
    # ---------------------------
    elif choice == "2":

        if not students:
            print("No Records Found!")
        else:

            print("\n===== STUDENT RECORDS =====")

            for roll_no, details in students.items():

                print("\n--------------------")
                print("Roll No :", roll_no)
                print("Name    :", details["Name"])
                print("Age     :", details["Age"])
                print("Marks   :", details["Marks"])
                print("Grade   :", details["Grade"])
                print("Attendance :", details["Attendance"])

    # ---------------------------
    # SEARCH STUDENT
    # ---------------------------
    elif choice == "3":

        print("1. Search by Roll Number")
        print("2. Search by Name")

        search_choice = input("Enter Choice: ")

        if search_choice == "1":

            roll_no = input("Enter Roll Number: ")

            if roll_no in students:
                print(students[roll_no])
            else:
                print("Student Not Found!")

        elif search_choice == "2":

            search_name = input("Enter Name: ")

            found = False

            for roll, details in students.items():

                if details["Name"].lower() == search_name.lower():

                    print("\nStudent Found")
                    print("Roll No :", roll)
                    print(details)

                    found = True

            if not found:
                print("Student Not Found!")

    # ---------------------------
    # UPDATE STUDENT
    # ---------------------------
    elif choice == "4":

        roll_no = input("Enter Roll Number: ")

        if roll_no in students:

            name = input("Enter New Name: ")
            age = input("Enter New Age: ")

            marks = int(input("Enter New Marks: "))
            attendance = input("Attendance (Present/Absent): ")

            grade = calculate_grade(marks)

            students[roll_no] = {
                "Name": name,
                "Age": age,
                "Marks": marks,
                "Grade": grade,
                "Attendance": attendance
            }

            save_data()

            print("Record Updated Successfully!")

        else:
            print("Student Not Found!")

    # ---------------------------
    # DELETE STUDENT
    # ---------------------------
    elif choice == "5":

        roll_no = input("Enter Roll Number to Delete: ")

        if roll_no in students:

            del students[roll_no]

            save_data()

            print("Record Deleted Successfully!")

        else:
            print("Student Not Found!")

    # ---------------------------
    # EXIT
    # ---------------------------
    elif choice == "6":

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")