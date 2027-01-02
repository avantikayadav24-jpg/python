```python
# Student Marks List Analyzer

# Creating a list of student marks
marks = [85, 92, 78, 95, 88, 76, 90]

# Finding the length of the list
print("Student Marks:", marks)
print("Total Students:", len(marks))

# Accessing items using positive indexing
print("First Student Marks:", marks[0])
print("Third Student Marks:", marks[2])

# Accessing items using negative indexing
print("Last Student Marks:", marks[-1])
print("Second Last Student Marks:", marks[-2])

# Accessing items using slicing
print("First Three Marks:", marks[0:3])
print("Middle Marks:", marks[2:5])

# Calculating summary using a for loop
total = 0
smallest = marks[0]
largest = marks[0]

for mark in marks:
    total += mark

    if mark < smallest:
        smallest = mark

    if mark > largest:
        largest = mark

average = total / len(marks)

# Displaying the final summary
print("\n----- Marks Summary -----")
print("Total Marks:", total)
print("Average Marks:", average)
print("Smallest Marks:", smallest)
print("Largest Marks:", largest)
