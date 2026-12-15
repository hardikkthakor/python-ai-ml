
"""#Exercise 9 — Comprehension Practice

numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50]

even_num = [num for num in numbers if num % 2 == 0]
print(f"Even Numbers: {even_num}")

square_of_all = [num * num for num in numbers]
print(f"Square of all: {square_of_all}")

greater_num = [num for num in numbers if num > 25]
print(f"Greater than 25: {greater_num}")

div_by_5 = [num for num in numbers if num % 5 == 0]
print(f"Num Div by 5: {div_by_5}")

dict_list = {num: num * num for num in numbers}
print(f"Dictionary: {dict_list}")"""


"""#Exercise 10 — Functional Tools

students = [
    ("Amit", 75),
    ("Neha", 90),
    ("Raj", 45),
    ("Priya", 82),
    ("Karan", 60)
]

sorted_students = sorted(students, key=lambda x: x[1])
print(f"Sorted Student: {sorted_students}")

marks_above_60 = list(filter(lambda x: x[1] >= 60, students))
print(f"Marks above 60: {marks_above_60}")

percnt_marks = list(map(lambda x: (x[0], f"{x[1]}%"), students))
print(percnt_marks)

name = ["Hardik", "Neha", "Bhoomi","Anjali"]
marks = [98,95,97,92]
zipp = list(zip(name, marks))
print(f"Combined: {zipp}")

for index, (name, mark) in enumerate(students, start= 1):
    print(f"{index}. {name} - {mark}")"""


#Exercise 11 — Functions and Scope

"""def student_report(name, *args, **kwargs):

    college = "Gujarat University"
    print(f"Name: {name}")
    print(f"Marks: {args}")
    print(f"City: {kwargs}")
    print(f"College: {college}")


marks = [80,95,99]
extra = {"city": "Ahmedabad"}
student_report("Hardik", *marks, **extra)"""


"""#Exercise 12 — Recursion

def factorial(number):

    if number == 0:
        return 1
    
    return number * factorial(number - 1)

print(factorial(5))


#
def sum_digits(n):

    if n == 0:
        return 0
    
    return (n % 10) + sum_digits(n // 10)

print(sum_digits(1234))

#

def reverse_string(s):
    
    if len(s) <= 1:
        return s
    
    return reverse_string(s[1:]) + s[0]
print(reverse_string("Hello"))"""


"""#Exercise 13 — Iterators and Generators

num = [1,2,3,4,5]

it = iter(num)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))

def even_num(n):
    
    while n <= 20:
        if n % 2 == 0:
            yield n
        n += 1
print(list(even_num(2)))"""


#Part 3 — Object-Oriented Programming

"""#Exercise 14 — Student Class

class Student:

    college_name = "Gujarat University"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_info(self):
        print(f"{self.name} | {self.marks}")
    
    @classmethod
    def change_clg_name(cls, new_name):
        cls.college_name = new_name

    @staticmethod
    def is_mark_in_range(marks):
        return 0 <= marks <= 100


s1 = Student("Hardik",99)
print(s1.name, s1.marks, s1.college_name)

s1.change_clg_name("Khyati College")
print(s1.name, s1.marks, s1.college_name)

print(s1.is_mark_in_range(99))"""


#Exercise 15 — Employee Inheritance

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def display_info(self):
        print(f"{self.name} | {self.salary}")
    
class Developer(Employee):

    def __init__(self, prog_lang):
        super().__init__(self.name, self.salary)
        self.prog_lang = prog_lang
    
    def display(self):
        return self.prog_lang

class Manager(Employee):

    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
    
    def display(self):
        return self.department

emp1 = Employee("Hardik", 89000)
emp1.display_info()

    


