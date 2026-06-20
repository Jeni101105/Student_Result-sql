import sqlite3

# Database Connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    name TEXT,
    mark1 INTEGER,
    mark2 INTEGER,
    mark3 INTEGER,
    total INTEGER,
    percentage REAL,
    grade TEXT
)
""")

conn.commit()


# Add Student
def add_student():

    name = input("Enter Student Name: ")

    try:
        mark1 = int(input("Enter Mark 1: "))
        mark2 = int(input("Enter Mark 2: "))
        mark3 = int(input("Enter Mark 3: "))

    except ValueError:
        print("Invalid Marks")
        return

    total = mark1 + mark2 + mark3
    percentage = total / 3

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    cursor.execute("""
    INSERT INTO students
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (name, mark1, mark2, mark3,
     total, percentage, grade))

    conn.commit()

    print("Student Added Successfully")


# View Students
def view_students():

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    if len(records) == 0:
        print("No Student Records Found")
        return

    print("\nName\tTotal\tPercentage\tGrade")
    print("-" * 50)

    for row in records:

        print(
            f"{row[0]}\t{row[4]}\t{row[5]:.2f}\t\t{row[6]}"
        )


# Search Student
def search_student():

    name = input("Enter Student Name: ")

    cursor.execute(
        "SELECT * FROM students WHERE name=?",
        (name,)
    )

    student = cursor.fetchone()

    if student:

        print("\nStudent Found")
        print("Name:", student[0])
        print("Mark 1:", student[1])
        print("Mark 2:", student[2])
        print("Mark 3:", student[3])
        print("Total:", student[4])
        print("Percentage:", student[5])
        print("Grade:", student[6])

    else:

        print("Student Not Found")


# Update Student
def update_student():

    name = input("Enter Student Name To Update: ")

    cursor.execute(
        "SELECT * FROM students WHERE name=?",
        (name,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student Not Found")
        return

    try:
        mark1 = int(input("Enter New Mark 1: "))
        mark2 = int(input("Enter New Mark 2: "))
        mark3 = int(input("Enter New Mark 3: "))

    except ValueError:
        print("Invalid Marks")
        return

    total = mark1 + mark2 + mark3
    percentage = total / 3

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"

    cursor.execute("""
    UPDATE students
    SET mark1=?, mark2=?, mark3=?,
        total=?, percentage=?, grade=?
    WHERE name=?
    """,
    (mark1, mark2, mark3,
     total, percentage, grade, name))

    conn.commit()

    print("Student Updated Successfully")


# Delete Student
def delete_student():

    name = input("Enter Student Name To Delete: ")

    cursor.execute(
        "SELECT * FROM students WHERE name=?",
        (name,)
    )

    student = cursor.fetchone()

    if not student:
        print("Student Not Found")
        return

    cursor.execute(
        "DELETE FROM students WHERE name=?",
        (name,)
    )

    conn.commit()

    print("Student Deleted Successfully")


# Main Menu
while True:

    print("\n===== STUDENT RESULT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        conn.close()
        print("Thank You")
        break

    else:
        print("Invalid Choice")