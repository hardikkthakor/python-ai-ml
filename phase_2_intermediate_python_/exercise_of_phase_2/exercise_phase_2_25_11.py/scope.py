


""" Scope """


#Exercise 1 — Local Variables

# def first_function():
#     name = "Hardik"
#     print(name)

#     def second_function():
#         name = "Rahul"
#         print(name)
    
#     second_function()

# first_function()


#Exercise 2 — Global Counter

# count = 0

# def increase_count():

#     global count

#     count += 1
#     print(count)

# increase_count()
# increase_count()
# increase_count()
# increase_count()
# increase_count()


#Exercise 3 — Global Bank Balance

# balance = 5000

# def deposit(amount):
#     global balance
#     balance += amount
#     print("Crnt Balance:", balance)

#     def withdraw(amount):
#         global balance
#         balance -= amount
#         print("Avl Balance:", balance)
#     withdraw(500)

# deposit(1000)


#Exercise 4 — Nested Counter

# def counter():
#     count = 0

#     def increase():
#         nonlocal count
#         count += 1
#         print(count)
#     increase()
#     increase()
#     increase()
# counter()


#Exercise 5 — Scope Analyzer
"""LEGB"""

# global_var = "I am global variable"
# def outer():
#     enclosing_var = "I am enclosing variable"

#     def inner():
#         local_var = "I am local variable"

#         print(f"Local : {local_var}")
#         print(f"Enclosing: {enclosing_var}")
#         print(f"Global: {global_var}")

#         print(f"len: {len(local_var)}")
#     inner()

# outer()
