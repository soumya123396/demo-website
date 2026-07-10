# src/app.py - VULNERABLE CODE

import sqlite3
import os
import subprocess
import random

# 🔴 VULNERABILITY 1: Hardcoded Secret (CRITICAL)
API_KEY = "sk-1234567890abcdef"
SECRET_TOKEN = "mysecret123"

# 🔴 VULNERABILITY 2: SQL Injection (CRITICAL)
def get_user(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # WARNING: SQL Injection!
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)
    return cursor.fetchall()

# 🔴 VULNERABILITY 3: Command Injection (HIGH)
def list_files(directory):
    # WARNING: Command Injection!
    result = subprocess.check_output(f"ls {directory}", shell=True)
    return result

# 🔴 VULNERABILITY 4: XSS (HIGH)
def display_name(name):
    # WARNING: XSS vulnerability!
    return f"<div innerHTML='{name}'></div>"

# 🔴 VULNERABILITY 5: Weak Password (MEDIUM)
def check_password(password):
    # WARNING: Password too short!
    if len(password) < 6:
        return False
    return True

# 🔴 VULNERABILITY 6: Insecure Random (MEDIUM)
def generate_otp():
    # WARNING: Insecure random!
    return random.randint(1000, 9999)

# 🔴 VULNERABILITY 7: Hardcoded Password (CRITICAL)
ADMIN_PASSWORD = "admin123"