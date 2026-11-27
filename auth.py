import hashlib
import hmac
import os
import re

ITERATIONS = 200_000
MAX_FAILED_ATTEMPTS = 3
_failed_attempts = {}

def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"{salt.hex()}${digest.hex()}"

def verify_password(password, stored_hash):
    salt_hex, expected = stored_hash.split("$")
    actual = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), ITERATIONS
    ).hex()
    return hmac.compare_digest(actual, expected)

def register_user(conn, username, password):
    if not isinstance(username, str) or not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        raise ValueError("Username must contain 3-20 letters, numbers or underscores.")
    if (not isinstance(password, str) or len(password) < 8
            or not re.search(r"[A-Z]", password)
            or not re.search(r"[a-z]", password)
            or not re.search(r"[0-9]", password)):
        raise ValueError("Password needs at least 8 characters, uppercase, lowercase and a number.")
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hash_password(password))
        )
        conn.commit()
    except Exception as error:
        if "UNIQUE" in str(error).upper():
            raise ValueError("That username already exists.") from None
        raise

def login_user(conn, username, password):
    if _failed_attempts.get(username, 0) >= MAX_FAILED_ATTEMPTS:
        return "Account temporarily locked after 3 failed attempts."
    row = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    if row and isinstance(password, str) and verify_password(password, row[0]):
        _failed_attempts.pop(username, None)
        return "Login successful"
    _failed_attempts[username] = _failed_attempts.get(username, 0) + 1
    return "Invalid username or password."
