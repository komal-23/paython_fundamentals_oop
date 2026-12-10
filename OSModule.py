import os

folder = "DemoOsModule"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "student.txt")

with open(file_path, "w") as file:
    file.write("Student Name: Komal")