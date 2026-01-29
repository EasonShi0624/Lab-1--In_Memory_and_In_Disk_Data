"""Part 4: Indexing with a Dictionary (id -> row)
This mimics a database index for fast lookups.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 30},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# Build an index: id -> student row
index_by_id = {}
for row in students:
    index_by_id[row["id"]] = row

# TODO 1: Use index_by_id to print the record for id=3
print(index_by_id[3])

def find_by_id(index, student_id):
    """Return the row for student_id, or None if missing."""
    # TODO 2: implement
    if student_id in index:
        return index[student_id]
    return None

# TODO 3: Insert a new student into BOTH students and index_by_id
#   Example: {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
new_data = {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
students.append(new_data)
index_by_id[new_data["id"]] = new_data
print(index_by_id[5])

# TODO 4: Update a student’s credits using the index (show list reflects it too)
# e.g update Bob’s credits to 35
index_by_id[2]["credits"] = 35
print(index_by_id[2])

# Reflection (answer in a comment):
# TODO: Why is dict lookup conceptually faster than scanning a list?
# Because dictionary lookup is O(1), but scanning a list is O(n).