import os
import subprocess
import hashlib
import random
import pickle
import sys
from flask import Flask, request

app = Flask(__name__)

PASSWORD = "admin123"  # Hardcoded secret
API_KEY = "12345-SECRET-KEY"  # Hardcoded API key


# 1. SQL Injection vulnerability
def get_user(username):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    print("Executing query:", query)
    return query


# 2. Command Injection vulnerability
def ping_host(host):
    os.system("ping -c 1 " + host)


# 3. Use of weak hash (MD5)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# 4. Insecure random
def generate_token():
    return str(random.random())


# 5. Deserialization vulnerability
def load_data(data):
    return pickle.loads(data)


# 6. Dead code
def unused_function():
    print("This function is never used")


# 7. Duplicate code
def duplicate_one(a, b):
    if a > b:
        return a - b
    else:
        return b - a


def duplicate_two(a, b):
    if a > b:
        return a - b
    else:
        return b - a


# 8. High cognitive complexity
def complex_function(x):
    if x > 0:
        if x % 2 == 0:
            if x > 10:
                if x < 100:
                    if x != 50:
                        print("Complex!")
                    else:
                        print("Edge case")
                else:
                    print("Too big")
            else:
                print("Small even")
        else:
            print("Odd number")
    else:
        print("Negative")


# 9. Resource leak
def read_file():
    f = open("test.txt", "r")
    data = f.read()
    return data  # File never closed


# 10. Hardcoded credentials in web route
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        return "Welcome admin"
    return "Invalid credentials"


# 11. Debug mode enabled
if __name__ == "__main__":
    app.run(debug=True)
