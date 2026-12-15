


""" iterator """


#Exercise 1 — Manual Iterator

# numbers = [10,20,30,40,50]

# iterator = iter(numbers)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


#Exercise 2 — Iterator with Strings

# word = "Python"

# iterator = iter(word)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


#Exercise 3 — Iterator with a Loop

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel"]

# iterator = iter(names)

# for name in iterator:
#     print(name)


#Exercise 4 — Iterator Exhaustion

# numbers = [10,20,30]

# iterator = iter(numbers)

# try:
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
# except StopIteration:
#     print("Stop iterator")


#Exercise 5 — Custom Number Iterator

# class MyIterator:

#     def __init__(self):
#         self.count = 1

#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.count <= 5:
#             num = self.count
#             self.count += 1
#             return num
#         else:
#             raise StopIteration

# numbers = MyIterator()

# for num in numbers:
#     print(num)

