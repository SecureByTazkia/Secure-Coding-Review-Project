import hashlib

stored_password = hashlib.sha256("1234".encode()).hexdigest()

username = input("Enter username: ")
password = input("Enter password: ")

hashed_password = hashlib.sha256(password.encode()).hexdigest()

if username == "admin" and hashed_password == stored_password:
    print("Login Successful")
else:
    print("Access Denied")