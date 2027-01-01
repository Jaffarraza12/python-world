# Practise JSON with a real file. Keep students.json open beside this file and watch it change.
# Run it from the python-world folder: python files/json_practice.py
# Put the sample data back with: git restore files/students.json
import json
from pathlib import Path

STUDENTS_FILE = Path(__file__).parent / "students.json"


# 1. json.load: file -> Python data
with open(STUDENTS_FILE, encoding="utf-8") as file:
    students = json.load(file)

print("1. Students in the file:", len(students))
print("   First student:", students[0]["name"])


# 2. Append a new student to the list
students.append({"name": "Bilal", "age": 22, "skills": ["python"], "active": True})
print("2. Students after append:", len(students))


# 3. Add a new key to one student (a dictionary)
students[0]["city"] = "Karachi"
print("3. Sara now:", students[0])


# 4. Append to a list that is inside a dictionary
students[0]["skills"].append("python")
print("4. Sara's skills:", students[0]["skills"])


# 5. Change a value
students[1]["active"] = True
print("5. Is Omar active?", students[1]["active"])


# 6. json.dump: Python data -> file. Until this step, the file has not changed.
with open(STUDENTS_FILE, "w", encoding="utf-8") as file:
    json.dump(students, file, indent=2, ensure_ascii=False)
print("6. Saved. Look at students.json now.")


# 7. json.dumps: Python data -> text (the "s" means string)
text = json.dumps({"name": "Maya", "active": True, "city": None})
print("7. JSON text:", text)


# 8. json.loads: text -> Python data
maya = json.loads(text)
print("8. Python data:", maya)


# Your turn. Write each one below, then run the file again.
# a) Append yourself to the list and save the file.
# b) Print the names of the students who know python.
# c) Remove the key "city" from Sara and save the file.
# d) Print the average age of all the students.
