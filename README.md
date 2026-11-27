# Secure Student Management System

## Project overview
A menu-driven Python application that combines student record management, marks analysis and a simple task manager. It also demonstrates debugging safeguards, automated tests, performance-conscious data processing, secure login and Continuous Integration.

## Features
- User registration and login
- Password hashing with PBKDF2-HMAC-SHA256 and random salt
- Parameterised SQLite queries
- Three failed login attempts trigger a temporary lock for the current application run
- Add, list, search and CSV-import student records
- Validate marks and skip invalid CSV rows
- Calculate average, pass/fail totals, grade distribution and top three students
- Add, list and complete tasks
- Automated unit tests
- GitHub Actions workflow for Python 3.10, 3.11 and 3.12

## Requirements
Python 3.10 or newer. The application itself uses only Python standard-library modules.

## Run in Visual Studio Code
1. Extract the project ZIP.
2. Open the `Secure_Student_Management_System` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run `python main.py` (Windows users can also try `py main.py`).
5. Register an account. Password must have at least 8 characters, uppercase and lowercase letters, and a number.
6. Log in and use the menus.

## Import sample CSV
Choose Student management > Import students from CSV and enter `sample_students.csv`.
CSV headings must be: `roll_number,name,marks`.

## Run tests
From the project root:
`python -m unittest discover -s tests -v`

## Run lint
`pip install -r requirements-dev.txt`
`flake8 .`

## GitHub Actions
The workflow is already located at `.github/workflows/ci.yml`. Push the project to a GitHub repository's `main` branch to run the checks automatically.

## How the six internship topics are included
1. Application design: menu-driven modules and task management.
2. Debugging: input checks, CSV row validation, exception handling and logging.
3. Automated testing: unit tests in `tests/test_system.py`.
4. Performance: Counter for grade distribution and efficient sorting/query operations.
5. Security: password hashing, parameterised SQL, validation and login attempt limit.
6. Continuous Integration: GitHub Actions workflow, flake8 and unittest.

## Important note
This is one integrated demonstration project designed from the six task areas described in the internship report. It is not claimed to be the exact original source code submitted separately for each weekly task.
