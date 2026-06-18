#QUESTION1

# class Employee:
#     emp_name="Bhawani"
#     emp_id=31
#     salary=100000

# p1= Employee()
# print("My name is ", p1.emp_name)
# print("My ID is ", p1.emp_id)
# print("My Salary is ", p1.salary)

#QUESTION2

# class Calculator:

#     def add(self, a, b):
#         return a + b

#     def subtract(self, a, b):
#         return a - b

#     def multiply(self, a, b):
#         return a * b

#     def divide(self, a, b):
#         return a / b

# a = Calculator()

# print("Addition =", a.add(31,7))
# print("Subtraction =", a.subtract(31,7))
# print("Multiplication =", a.multiply(31,7))
# print("Division =", a.divide(31,7))

#QUESTION3

# class Book:
#     def __init__(self, title, author, price):
#       self.title=title
#       self.author=author
#       self.price=price

#     def display(self):
#       print("Title :", self.title)
#       print("Author:" , self.author)
#       print("Price:" ,self.price)

# b=Book("BSR","SONU",2000)
# b.display()   
        
#QUESTION4

# class Vehicle:
#    def display(self):
#       print("Vehicle")

# class Car(Vehicle):
#    pass

# c=Car()
# c.display()

#QUESTION5

import re
text = "Bhawani12Singh34"
a = re.findall("\d", text)

print(a)
      
    
    