"""Part 2: Dictionaries as Rows
Each row is a dict: {"id": ..., "name": ..., ...}
Schema becomes explicit and safer to access.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 28},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# TODO 1: Print all student names
for student in students:
    print(student["name"])

# TODO 2: Print only GSAS students (name + credits)
for student in students:
    if student["school"] == "GSAS":
        print(student["name"], student["credits"])

# TODO 3: Add a new field to each row:
#   status='full-time' if credits >= 30 else 'part-time'
for student in students:
    if student["credits"] >= 30:
        student["status"] = "full-time"
    else:
        student["status"] = "part-time"
for student in students:
    print(student["status"])  # Print status of all students to check

# TODO 4: Update Bob’s credits to 30 AND ensure his status updates correctly
for student in students:
    if student["name"] == "Bob":
        student["credits"] = 30
        if student["credits"] >= 30:
            student["status"] = "full-time"
        else:
            student["status"] = "part-time"

def get_students_by_school(rows, school):
    """Return a list of rows where row['school'] == school."""
    # TODO 5: implement
    results = []
    for row in rows:
        if row["school"] == school:
            results.append(row)
    return results

# TODO 6: Call get_students_by_school(students, "GSAS") and print results
print(get_students_by_school(students, "GSAS"))

# Reflection (answer in a comment):
# TODO: Why is dict-based code safer than index-based list code?
# Because in dictionaries, we access values by keys, which makes the code more readable.
