


#List-Set-Dictionary Comprehension


#Exercise 1 — Create a list of squares

# numbers = [1,2,3,4,5,6,7,8,9,10]

# square = [num ** 2 for num in numbers]
# print(square)


#Exercise 2 — Create a list of cubes

# cube = [num ** 3 for num in range(1,6)]
# print(cube)

#Exercise 3 — Convert numbers to strings

# numbers = [10, 20, 30, 40, 50]

# str_num = [str(num) for num in numbers]
# print(str_num)

#Exercise 4 — Even numbers

# even_num = [num for num in range(1,51) if num % 2 == 0]
# print(even_num)

#Exercise 5 — Numbers greater than 100

# numbers = [25, 50, 100, 125, 150, 200, 250]
# big_num = [num for num in numbers if num > 100]
# print(big_num)


#Exercise 6 — Filter names

# names = ["Hardik", "Bhoomi", "Anjali", "Neha", "Neel", "Krish", "Zeel", "Krushi"]

# name = [name for name in names if len(name) > 5]
# print(name)


#Exercise 7 — Filter positive numbers

# numbers = [-10, 5, -3, 20, 0, 15, -8, 25]
# pos_num = [num for num in numbers if num > 0]
# print(pos_num)


#Exercise 8 — Even or odd labels

# numbers = ["Even" if num % 2 == 0 else "Odd" for num in range(1,21)]
# print(numbers)


#Exercise 9 — Replace negative numbers

# numbers = [10, -5, 20, -15, 30, -25, 40]

# pos_num = [0 if num < 0 else num for num in numbers]
# print(pos_num)


#Exercise 10 — Student pass/fail

# marks = [85, 32, 76, 45, 20, 90, 39, 60]

# pass_fail = ["Pass" if mark > 40 else "Fail" for mark in marks]
# print(pass_fail)


#Exercise 11 — Unique squares

# numbers = [2, 2, 3, 3, 4, 4, 5, 5]
# square = {num ** 2 for num in numbers}
# print(square)


#Exercise 12 — Unique first letters

# fruits = ["Apple", "Avocado", "Banana", "Blueberry", "Mango", "Melon"]

# f_letter = {name[0] for name in fruits}
# print(f_letter)


#Exercise 13 — Number and square dictionary

# number = {num:num ** 2 for num in range(1,11)}
# print(number)


#Exercise 14 — Name lengths

# names = ["Hardik", "Bhoomi", "Anjali", "Neha", "Neel"]

# n = {name: len(name) for name in names}
# print(n)


#Exercise 15 — Filter passing students

# students = {
#     "Hardik":98,
#     "Bhoomi":55,
#     "Anjali":75,
#     "Neha":35,
#     "Neel":21,
#     "Krushi":18
# }

# s = {name: mark for name,mark in students.items() if mark > 40}
# print(s)


#Exercise 16 — Temperature conversion

# celsius = [0, 10, 20, 25, 30, 40]

# f = [(c * 9/5) + 32 for c in celsius]
# print(f)


#Exercise 17 — Extract vowels

# sentence = "Python Comprehensions"

# vowels = [s for s in sentence if s in "aeiouAEIOU"]
# print(vowels)

#Exercise 18 — Flatten a nested list

# numbers = [[1, 2, 3], [4, 5], [6, 7, 8]]

# nums = [num for group in numbers for num in group]
# print(nums)


#Student Data Analyzer

students = [
    {"name": "Hardik", "marks": 85},
    {"name": "Rahul", "marks": 32},
    {"name": "Amit", "marks": 72},
    {"name": "Jay", "marks": 25},
    {"name": "Karan", "marks": 90},
    {"name": "Meera", "marks": 45}
]

#name
names = [s["name"] for s in students]
print(names)

#marks
marks = [s["marks"] for s in students]
print(marks)

#passing students
pass_students = [s for s in students if s["marks"] >= 40]
print(pass_students)

#Failed students
failed_students = [s for s in students if s["marks"] < 40]
print(failed_students)

#Student results
result = {s["name"]: "Pass" if s["marks"] >= 40 else "Fail" for s in students}
print(result)

#Student grade labels
grade = ["A" if s["marks"] >= 80 else "B" if s["marks"] >= 60 else "C" if s["marks"] >= 40 else "Fail" for s in students]
print(grade)

#High-performing students
scored = {s["name"]: s["marks"] for s in students if s["marks"] >= 80}
print(scored)