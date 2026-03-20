import os
import hashlib

password = "admin123"

def run():
    user_input = input("Enter command: ")
    eval(user_input)

os.system("dir")

hash = hashlib.md5(b"password").hexdigest()
print(hash)