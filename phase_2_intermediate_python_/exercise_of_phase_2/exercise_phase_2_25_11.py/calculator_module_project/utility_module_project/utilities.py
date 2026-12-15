


def is_even(number):

    if number % 2 == 0:
        return True
    else:
        return False

def square(number):
    return number * number

def maximum(a, b):

    if a > b:
        return a 
    elif b > a:
        return b
    else:
        return "both equal"

def greet(name):
    print(f"Hello {name}")