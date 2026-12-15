


#Exercise 1 — Countdown

# def countdown(n):
#     if n <= 0:
#         return
    
#     print(n)
#     countdown(n - 1)
# num = int(input("Enter Number: "))
# countdown(num)


#Exercise 2 — Sum of numbers

# def sum_numbers(n):

#     if n == 1:
#         return 1
#     else:
#         return n + sum_numbers(n - 1)
# num = int(input("Enter Number: "))
# print(sum_numbers(num))


#Exercise 3 — Factorial

# def factorial(n):

#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n - 1)
# num = int(input("Enter Number: "))
# result = factorial(num)
# print(result)


#Exercise 4 — Sum of digits

# def sum_digits(n):
#     if n == 0:
#         return 0
#     else:
#         return (n % 10) + sum_digits(n // 10)
    
# print(sum_digits(1234))

#Exercise 5 — Number Analyzer

# def num_of_digits(n):
#     n = abs(n)

#     if n < 10:
#         return 1

#     return 1 + num_of_digits(n // 10)

# def sum_of_number(n):
#     n = abs(n)

#     if n < 10:
#         return n
    
#     return (n % 10) + sum_of_number(n // 10)

# def largest_digit(n):
#     n = abs(n)

#     if n < 10:
#         return n
    
#     last_digit = n % 10
#     max_in_rest = largest_digit(n // 10)

#     return max(last_digit, max_in_rest)

# num = int(input("Enter Numbers: "))

# print(f"Number of digits: {num_of_digits(num)}")
# print(f"Sum of digits: {sum_of_number(num)}")
# print(f"Largest digit: {largest_digit(num)}")