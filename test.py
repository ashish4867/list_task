student = {
    "name": "Ram",
    "age": 20,
    "course": "BCA"
}

# 1. Add a new item
student["city"] = "Kathmandu"

# 2. Update an existing item
student.update({"age": 21})

# 3. Remove an item
student.pop("course")

# 4. Get a value
print("Student Name:", student.get("name"))

# Display the complete dictionary
print("Student Details:", student)