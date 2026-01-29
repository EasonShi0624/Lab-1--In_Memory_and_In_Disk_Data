"""Part 3: Tuples as Records
A tuple is immutable. In databases, 'tuple' can also mean a row/record.
"""

students = [
    (1, "Alice", "GSAS", 32),
    (2, "Bob", "Tandon", 28),
    (3, "Carol", "GSAS", 40)
]
# columns: (id, name, school, credits)

# TODO 1: Print the name for each record
for student in students:
    print(student[1])
# TODO 2: Try to change Bob’s credits directly (observe the error)
# students[1][3] = 30
# Error: TypeError: 'tuple' object does not support item assignment

# TODO 3: Create a new tuple for Bob with credits=30 and replace the old record in the list
new_students = []
for student in students:
    if student[1] == "Bob":
        new_students.append((student[0], student[1], student[2], 30))
    else:
        new_students.append(student)
students = new_students
print(students)
# Reflection (answer in a comment):
# TODO: Why might immutability be good for data integrity?
# Immutability ensures that once a record is created, it cannot be accidentally modified. This prevents bugs where data might be changed unintentionally, and it makes the code more predictable and easier to reason about.
# It also allows for safer concurrent access to data, as multiple parts of a program can read the same data without worrying about it being changed by another part.