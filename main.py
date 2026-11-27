from database import create_database
from auth import register_user, login_user
from services import (
    add_student, list_students, search_student, import_students,
    student_report, add_task, list_tasks, complete_task
)

DB_NAME = "student_manager.db"

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def register_screen(conn):
    print("\n--- Create Account ---")
    username = input("Create username: ").strip()
    password = input("Create password: ")
    try:
        register_user(conn, username, password)
        print("Account created. You can now log in.")
    except ValueError as error:
        print("Error:", error)

def login_screen(conn):
    print("\n--- Login ---")
    username = input("Username: ").strip()
    password = input("Password: ")
    return login_user(conn, username, password)

def student_menu(conn):
    while True:
        print("""
--- STUDENT MANAGEMENT ---
1. Add student
2. View all students
3. Search student
4. Import students from CSV
5. View marks report
6. Back
""")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Student name: ").strip()
            roll = input("Roll number: ").strip()
            marks = get_int("Marks (0-100): ")
            try:
                add_student(conn, name, roll, marks)
                print("Student added successfully.")
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            rows = list_students(conn)
            if not rows:
                print("No student records found.")
            for row in rows:
                print(f"ID:{row[0]} | Roll:{row[1]} | {row[2]} | Marks:{row[3]}")
        elif choice == "3":
            keyword = input("Enter name or roll number: ").strip()
            for row in search_student(conn, keyword):
                print(f"ID:{row[0]} | Roll:{row[1]} | {row[2]} | Marks:{row[3]}")
        elif choice == "4":
            filename = input("CSV file path (example: students.csv): ").strip()
            added, skipped = import_students(conn, filename)
            print(f"Import completed. Added: {added}; skipped invalid/duplicate rows: {skipped}")
        elif choice == "5":
            report = student_report(conn)
            print("Total students:", report["total"])
            print("Average marks:", report["average"])
            print("Passed:", report["passed"], "| Failed:", report["failed"])
            print("Grade counts:", report["grades"])
            print("Top students:", report["top_students"])
        elif choice == "6":
            break
        else:
            print("Choose from 1 to 6.")

def task_menu(conn):
    while True:
        print("""
--- TASK MANAGER ---
1. Add task
2. View tasks
3. Mark task completed
4. Back
""")
        choice = input("Choose: ").strip()
        if choice == "1":
            title = input("Task title: ").strip()
            try:
                add_task(conn, title)
                print("Task added.")
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            for task in list_tasks(conn):
                status = "Completed" if task[2] else "Pending"
                print(f"{task[0]}. {task[1]} - {status}")
        elif choice == "3":
            task_id = get_int("Task ID: ")
            if complete_task(conn, task_id):
                print("Task marked as completed.")
            else:
                print("Task not found or already completed.")
        elif choice == "4":
            break
        else:
            print("Choose from 1 to 4.")

def main():
    conn = create_database(DB_NAME)
    print("====================================")
    print(" SECURE STUDENT MANAGEMENT SYSTEM")
    print("====================================")
    while True:
        print("\n1. Register  2. Login  3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            register_screen(conn)
        elif choice == "2":
            username = input("Username: ").strip()
            password = input("Password: ")
            result = login_user(conn, username, password)
            print(result)
            if result == "Login successful":
                while True:
                    print("""
====== MAIN MENU ======
1. Student management
2. Task manager
3. Logout
""")
                    option = input("Choose: ").strip()
                    if option == "1":
                        student_menu(conn)
                    elif option == "2":
                        task_menu(conn)
                    elif option == "3":
                        print("Logged out.")
                        break
                    else:
                        print("Choose from 1 to 3.")
        elif choice == "3":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice.")
    conn.close()

if __name__ == "__main__":
    main()
