students = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]

students.append("Karan")
students.insert(2, "Neha")

students.remove("Amit")

students.pop(1)
students.sort()
students.reverse()

print("Sorted in Reverse:")
print(students)

print("First 3 Elements:")
print(students[:3])