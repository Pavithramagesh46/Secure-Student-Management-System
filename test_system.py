import sqlite3
import unittest

from database import create_database
from auth import register_user, login_user, hash_password, verify_password
from services import (
    add_student, list_students, search_student, grade_for,
    student_report, add_task, list_tasks, complete_task
)

class CompleteSystemTests(unittest.TestCase):
    def setUp(self):
        self.conn = create_database(":memory:")

    def tearDown(self):
        self.conn.close()

    def test_register_and_login(self):
        register_user(self.conn, "student1", "StrongPass1")
        self.assertEqual(login_user(self.conn, "student1", "StrongPass1"), "Login successful")

    def test_password_is_not_stored_as_plain_text(self):
        stored = hash_password("StrongPass1")
        self.assertNotEqual(stored, "StrongPass1")
        self.assertTrue(verify_password("StrongPass1", stored))
        self.assertFalse(verify_password("wrong", stored))

    def test_weak_password_rejected(self):
        with self.assertRaises(ValueError):
            register_user(self.conn, "student1", "weak")

    def test_add_and_list_student(self):
        add_student(self.conn, "Anu", "A01", 85)
        self.assertEqual(len(list_students(self.conn)), 1)

    def test_duplicate_roll_number_rejected(self):
        add_student(self.conn, "Anu", "A01", 85)
        with self.assertRaises(ValueError):
            add_student(self.conn, "Bala", "A01", 70)

    def test_invalid_marks_rejected(self):
        with self.assertRaises(ValueError):
            add_student(self.conn, "Anu", "A01", 120)

    def test_search_student(self):
        add_student(self.conn, "Anu", "A01", 85)
        self.assertEqual(len(search_student(self.conn, "Anu")), 1)

    def test_grade_boundary(self):
        self.assertEqual(grade_for(40), "D")
        self.assertEqual(grade_for(39), "F")

    def test_student_report(self):
        add_student(self.conn, "Anu", "A01", 90)
        add_student(self.conn, "Bala", "A02", 30)
        report = student_report(self.conn)
        self.assertEqual(report["average"], 60.0)
        self.assertEqual(report["passed"], 1)
        self.assertEqual(report["failed"], 1)

    def test_task_add_and_complete(self):
        add_task(self.conn, "Prepare project demo")
        task_id = list_tasks(self.conn)[0][0]
        self.assertTrue(complete_task(self.conn, task_id))
        self.assertFalse(complete_task(self.conn, task_id))

    def test_empty_report(self):
        self.assertEqual(student_report(self.conn)["average"], 0.0)

if __name__ == "__main__":
    unittest.main()
