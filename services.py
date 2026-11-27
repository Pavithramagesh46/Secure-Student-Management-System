import csv
import logging
from collections import Counter

logging.basicConfig(filename="application.log", level=logging.WARNING)

PASS_MARK = 40

def add_student(conn, name, roll_number, marks):
    name = name.strip() if isinstance(name, str) else ""
    roll_number = roll_number.strip() if isinstance(roll_number, str) else ""
    if not name or len(name) > 80:
        raise ValueError("Enter a student name between 1 and 80 characters.")
    if not roll_number or len(roll_number) > 20:
        raise ValueError("Enter a valid roll number.")
    if not isinstance(marks, int) or isinstance(marks, bool) or not 0 <= marks <= 100:
        raise ValueError("Marks must be a whole number from 0 to 100.")
    try:
        conn.execute(
            "INSERT INTO students (roll_number, name, marks) VALUES (?, ?, ?)",
            (roll_number, name, marks)
        )
        conn.commit()
    except Exception as error:
        if "UNIQUE" in str(error).upper():
            raise ValueError("This roll number already exists.") from None
        raise

def list_students(conn):
    return conn.execute(
        "SELECT id, roll_number, name, marks FROM students ORDER BY id"
    ).fetchall()

def search_student(conn, keyword):
    value = f"%{keyword.strip()}%"
    return conn.execute(
        "SELECT id, roll_number, name, marks FROM students "
        "WHERE name LIKE ? OR roll_number LIKE ? ORDER BY name",
        (value, value)
    ).fetchall()

def grade_for(marks):
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    if marks >= PASS_MARK:
        return "D"
    return "F"

def import_students(conn, filename):
    added = skipped = 0
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row_number, row in enumerate(reader, start=2):
                try:
                    add_student(conn, row["name"], row["roll_number"], int(row["marks"]))
                    added += 1
                except (ValueError, KeyError, TypeError) as error:
                    skipped += 1
                    logging.warning("CSV row %s skipped: %s", row_number, error)
    except FileNotFoundError:
        print("CSV file not found. Check the file path.")
    return added, skipped

def student_report(conn):
    rows = conn.execute("SELECT name, marks FROM students").fetchall()
    marks = [row[1] for row in rows]
    grades = Counter(grade_for(mark) for mark in marks)
    top = sorted(rows, key=lambda item: item[1], reverse=True)[:3]
    passed = sum(mark >= PASS_MARK for mark in marks)
    return {
        "total": len(rows),
        "average": round(sum(marks) / len(marks), 2) if marks else 0.0,
        "passed": passed,
        "failed": len(rows) - passed,
        "grades": dict(grades),
        "top_students": top
    }

def add_task(conn, title):
    title = title.strip() if isinstance(title, str) else ""
    if not title or len(title) > 100:
        raise ValueError("Task title must contain 1 to 100 characters.")
    conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()

def list_tasks(conn):
    return conn.execute("SELECT id, title, completed FROM tasks ORDER BY id").fetchall()

def complete_task(conn, task_id):
    cursor = conn.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ? AND completed = 0", (task_id,)
    )
    conn.commit()
    return cursor.rowcount == 1
