def calculate_average(marks):
    average = sum(marks) / len(marks)
    return average


passing = 0
passing_students = []

highest_average = 0
lowest_average = 100
highest_name = ""
lowest_name = ""

students = {
    "Ali": [75, 82, 90],
    "Sara": [92, 88, 95],
    "Ahmed": [60, 72, 68],
    "Hina": [85, 91, 89],
    "Usman": [45, 55, 48]
}

for name, marks in students.items():

    average = calculate_average(marks)

    print(name, "- Average:", round(average, 2))

    if average > highest_average:
        highest_average = average
        highest_name = name

    if average < lowest_average:
        lowest_average = average
        lowest_name = name

    if average >= 70:
        passing += 1
        passing_students.append(name)

print()
print("Highest Average:", highest_name)
print("Lowest Average:", lowest_name)
print("Passing Students:", passing)

print()
print("Passing Students:")
for name in passing_students:
    print(name)