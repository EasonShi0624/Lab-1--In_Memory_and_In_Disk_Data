"""Challenge Extension (Fast Finishers)
Pick 1–4 challenges. Do as many as you can.

Hints:
- An index is just a dictionary built for a purpose.
- Constraints are just rules you enforce in code.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 30},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# Challenge 1: Build a school index: school -> list of student rows
# TODO
school_index = {}
for student in students:
    school = student["school"]
    if school not in school_index:
        school_index[school] = []
    school_index[school].append(student)
print(school_index)

# Challenge 2: Enforce unique ids on insert
# Write insert_student(students, index_by_id, new_row) that rejects duplicate id
# TODO
def insert_student(students, index_by_id, new_row):
    student_id = new_row["id"]
    if student_id in index_by_id:
        print(f"Error: Student with id {student_id} already exists.")
        return False
    students.append(new_row)
    index_by_id[student_id] = new_row
    return True

# Challenge 3: Mini query function:
# query(rows, school=None, min_credits=None) -> list of matching rows
# TODO
def query(rows, school=None, min_credits=None):
    results = []
    for row in rows:
        if (school is None or row["school"] == school) and (min_credits is None or row["credits"] >= min_credits):
            results.append(row)
    return results
print(query(students, school="GSAS", min_credits=35))

# Challenge 4 (optional): Persist to disk as TSV using the csv module
# TODO
import csv
with open('students.tsv', 'w', newline='') as tsvfile:
    writer = csv.DictWriter(tsvfile, fieldnames=["id", "name", "school", "credits"], delimiter='\t')
    writer.writeheader()
    for student in students:
        writer.writerow(student)
# Check by reading it back
with open('students.tsv', 'r', newline='') as tsvfile:
    reader = csv.DictReader(tsvfile, delimiter='\t')
    for row in reader:
        print(row)

