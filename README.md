Python

- Solve complex problems in less time with fewer lines of code
- Python is multi purpose language ( data analysis, ai/ml, web apps, automation, desktop application, testing)
- High level
- Cross platform ( python code can run on windows, Linux, mac book os)
- Huge community
- Large Ecosystem ( It has many dependencies )
- Version python 2 ( legacy ) , python 3 ( future )

[ JSON (javascript object notation) is a lightweight, text-based format used to store and exchange data between systems. It is designed to be both easy for humans to read and simple for machines to process. Although it originated from JS. It is language independent and works across almost all modern programming languages.

Example :

{
  "orderId": "ORD-123",
  "customerName": "Alia Siana",
  "items": [
    {
      "dish": "Paneer Tikka",
      "quantity": 1,
      "price": 280
    },
    {
      "dish": "Garlic Naan",
      "quantity": 2,
      "price": 120
    }
  ]
}

Install Python

1. install python.org
2. check version of python by python --version


python interpreter


code for application : print("Hello World")

for run application : python test.py

extension : python


python peps (Python Enhancement Proposal) - PEPs are documents that describe proposed changes, new features, coding standards or guideines for python


Language
Implementation - Its program that understand the code and execute

In CPython, source code is compiled into bytecode, which is executed by the Python Virtual Machine.

python -> cpython -> python bytecode -> python virtual machine -> binary code

- write python source code .py
- cpython compiles it into bytecode
- the python virtual machine executes that bytecode

what is an expression?
-> It is piece of code that produces a value
ex: "*" * 4 = ****

What is Syntax error?
-> It is a kind of error that is due to bad syntax or bad grammar in the code.

What does a linter do?
-> It is a tool that checks our code for potential errors mostly in the category of syntactical Error


Fundamental of Python

Variables - Variables are containers used to store data values.

ex: student_count = 1000
rating = 2.3
is_published = True
course name = "Python programming"
print(student_count, rating, is_published, course_name)


message = """
hjvhv
hii
bjbkj
g
"""

len - return length
difference between upper() and capitalize()
-

String

course = "Python programming"
print(len(course))
print(course[0])
print(course[-1])
print(course[0:3])
print(course[0:])
print(course[:3])
print(course[:])


course1 = 'Python " programming'
course2 = "python \"programming"
course1 = 'Python \'programming'
course2 = "python \n programming"
print(course2)


first = "Pune"
last = "Maharashtra"

full = f"{first}{last}"
print(full)


print(full.upper())
print(full.lower())
print(full.title()) #captalized first word at the word
print(full.strip())
print(full.rstrip())
print(full.find("ha"))
print(full.replace("M","R"))
print("Python" in course)   # True
print(course.startswith("  Py"))
print(full.capitalize())


Number

x = 1
y = 1.1
z = 3 + 4j

print(z.real)  # 3.0
print(z.imag)  # 4.0
print(type(z))


import math

print(round(2.9))
print(abs(-2.9))

type coversion

x = input("x: ")
print(type(x))
y = int(x) + 1
print(f"x: {x}, y: {y}")


What are the primitive types in python?
->
Primitive data types are basic, built-in types that hold a single simple value directly in memory, while non-primitive data types (also called reference types or derived/composite types) hold complex data or references to objects in memory

print(bool("")) #False
print(bool("Hello")) #True
print(bool("False")) #True


conditional statement

break: Stops the loop completely.
continue: Skips the current iteration.
pass: Does nothing; used as a placeholder.

temp = 35
if temp > 30:
  print("it's warm")
  print("Drink water")
elif temp > 20:
  print("It's nice")
else:
  print("It's cold")
print("Done")

loops

for number in range(3):
    print("Attempt", number + 1, (number + 1) * ".")

nested loop

for x in range(5):
  for y in range(3):
      print(f"({x}, {y})")


Iterable

for x in "Python":
   print(x)

for x in [1,2,3,4,5]:
    print(x)

count = 0

for x in range(1, 10):
   if (x % 2) == 0:
      count += 1
      print(x)

print(f" we have count of even number is {count}")


Enumerate - Returns an index and its corresponding value

ex:
fruits = ["Apple", "Banana", "Mango"]

for index,fruit in enumerate(fruits):
    print(index, fruit)

Zip - Combines multiple iterables element by element

ex:
names = ["Alice", "Bob", "Jhon"]
ages = [25, 30, 28]

for name, age in zip(names, ages):
    print(name, age)

these are useful when processing lists of documents and their metadata.



List : Like a shopping list ( ordered items )

num = 21
has_card = True
my_list = ["Python", 33, True, num, has_card,"python","Python"]
my_list[0]
my_list.append("Nit") # add at end
my_list.remove("Nit")
my_list.insert(1, "NIT")
print(my_list[1])

print(my_list.count("python")) //Counts how many times value x appears in the list.



nums = [3,42,2,1,6,0]
nums.sort(reverse=True) //Sorts the list in place (ascending by default; supports key and reverse).
print(nums)

nums.reverse() //Reverses the order of elements in place.

print(nums)

sort and reverse is not possible in string
- sort() arranges elements in ascending or descending order.
- reverse() only reverses the current order; it does not sort elements.

used for Collections that change (shopping carts, user lists) in real world


Dictionaries :  It store data in key-value pairs. Think of them like a real dictionary where you look up a word 9key) to find its definition (value).
Real world example:
Like a phone book ( name > number )

person = {
   "name": "Alice",
    "age": 25,
    "city": "New York"
}

print(person["name"])
print(person.keys())
print(person.values())
print(person.items()) //Returns a dynamic view of (key, value) tuple pairs.
person.update({"Is_Human":False})
print(person)
person["country"] = "India"
print(person)


Tuples : Tuples are like lists, but they can't be changed once created. They're immutable (unchangeable) sequences.

example: Like coordinates ( fixed values )


empty = ()
point = (93,5)
colors = ("red", "green", "blue")


coords = (19.33,78.8)
mixed = ("python",True,44,5.5,"python",44)

single = ("hello",)
not_a_tuple=("Hello")

print(mixed[0])
print(mixed[-1])

lat, lon = coords
print(lat)
print(lon)
print(mixed.count("python"))
print(mixed.index(44))

used for Fixed data (coordinates, RGB colors, database rows) in real worlds


Sets : Sets is an unordered collection of unique items written inside curly braces {}. Sets automatically remove duplicate values.mutable

example: Like a bag of unique items


empty_set = set()

numbers = {2,3,1,33,4}

fruits = set(["apple","banana","orange"])

scores = [80,90,30,90.33]
unique_scores = set(scores)
print(unique_scores)



numbers = {2,3,122,1,33,4,4}
print(numbers)

numbers.add(2.2)
print(numbers)

numbers.remove(122)
print(numbers)

numbers.discard(4)
print(numbers)





function - Functions are reusable block of code that do specific tasks. Instead of writing the same code multiple times, you write it once as a function and call it whenever needed.

print() - It is function take inputs
greet() - It is function doesn't take inputs

Parameters - Pass data into your functions
keyword arguments - call functions using parameter name for clarity


--- function ---

print() - Displays something on the screen
return sends a value back from a function so you can reuse it.

# def greet(first, last):
#     print("hello")
#     print(f"Hello {first} {last}")

# greet("Pune","Maharashtra")

# def returnGreet(first, last):
#     return f"Hello, {first} {last}"

# message = returnGreet("Chandrapur","Maharashtra")
# print(message)

# def isEven(val):
#     if val % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# try:
#     value = int(input("Enter a number: "))
#     result = isEven(value)
#     print(result)
# except ValueError:
#     print("Invalid input! Please enter a whole number.")


# 1st way
# def sumOfList(numbers):
#     sum = 0
#     count = len(numbers)
#     for x in numbers:
#         sum = sum + x
#     return sum,sum/count


# nums = [2,3,4,5,1]
# result = sumOfList(nums)
# print(result)


# Q.1 Write a function that takes a list of numbers and returns both the total sum and the average.
# 2nd way

def sumOfList(listNum):
    total = sum(listNum)
    avg = total/len(listNum)
    return total,avg

sumNum,avgNum = sumOfList([2,3,4,5,4])
print(sumNum,avgNum)


# Q.2 Write a function that accepts a list of numbers and returns a new list containing only the even numbers.
def findEvenOdd(numbers):
    even = []
    odd = []
    for x in numbers:
        if x % 2 == 0:
            even.append(x)
        else:
            odd.append(x)
    return even,odd


evenList,oddList = findEvenOdd([3,5,2,9,8,5])
print(f"Even List:{evenList}\n Odd List:{oddList}")

# Q.3 Write a function that takes a list of numbers and returns the largest and second-largest values.

def largeSecondNum(numbers):
    uniqueList = list(set(numbers))
    return uniqueList[-1],uniqueList[-2]


large,secondLarge = largeSecondNum([4,3,2,88,1,9])
print(f"Large number is {large}, Second large is {secondLarge}")


# Q.4 write a function that removes every occurrence of a target item from a list.
def remove_all(items, target):
    cleaned = []
    for item in items:
        if item != target:
            cleaned.append(item)
    return cleaned

languages = ["python", "java", "python", "c++", "python"]
print(remove_all(languages, "python"))  # ['java', 'c++']



def get_Greeting(name):
    return f"Hii {name}"

message = get_Greeting("Rnt")

file = open("content.txt", "w")
file.write(message)


Operators in Python
Operators perform operations on variables and values.

Types of operators:
Operator type	Examples
Arithmetic	+, -, *, /, %, //, **
Comparison	==, !=, >, <, >=, <=
Logical	and, or, not
Assignment	=, +=, -=, *=
Membership	in, not in
Identity	is, is not

Example:


age = 25
salary = 30000

if age >= 18 and salary > 20000:
    print("Eligible")


print(4>9) #False
print(9==9)#True
print(7!=9)#True
print(2**2)  #4
print(5/2)  #2.5
print(7//3) #2
print(8%2) #0
print(1 in [1,2,3]) #True
print(2 in [3,4]) #False
print("String" is not type("python")) #True
print("python" is "python") #True




External Tools

python has package for everything:

web scrapping : Extract data from websites
data analysis : Process spreadsheets and databases
Al/ML : Build intelligent applications
APIs : Connect to online services
Automation : Control your computer


Module: A single python file (like math.py)
Package: A folder containing multiple modules
Function: A reusable block of code (like print() or sqrt())
Class: A blueprint for creating objects

Lambda: Small anonymous function
scope:  Where a variable can be accessed

Lambda - Lambda function is a small, anonymous(nameless) single-line function defined using the lambda keyword instead of def.
It can take any number of arguments, built it can only contain one expression.

ex:
square = lambda x: x * x
print(square(5))


add = lambda x,y: x+y
print(f"Lambda function of add : {add(3,9)}")


lambdas are most useful in sorted(), map() filter()

Use map() when you want to change or compute a new value for every element
Use filter() when you want to select a subset of the original elements based on a condition

Map - Applies a function to every element
map() is a built in python function that applies a specified function to every element of an iterable (such as a list or tuple) and returns a map iterator containing the transformed results.

ex:
numbers = [1,2,3,4]
result = list(map(lambda x: x * 2, numbers))
print(result)

filter - Selects elements based on a condition
Filter() is a built-in python function that selects elements from an iterable based on a specified condition. It returns only those elements for which the function evaluates to True.

ex:
numbers = [1,2,3,4,5,6]
result = list(filter(lambda x: x%2 == 0, numbers))
print(result)


Reduce - Combines elements into a single result.
reduce() is a function from Python's functools module that repeatedly applies a specifies function to the elements of an iterable, combining them into a single accumulated result.

ex:
from functols import reduce

numbers = [1,2,3,4]
result = reduce(lambad x,y: x+y, numbers)
print(result)


Sort() - It is a list method in Python that arranges the elements of a list in ascending or descending order. It modifies the original list rather than creating a new list.



from functools import reduce
add = lambda x,y: x+y
print(f"Lambda function of add : {add(3,9)}")

students = [
    {"name":"Anuja", "age":25},
    {"name":"Tarun", "age":29},
    {"name":"Marque", "age":21}
]

# sort list by student age
students.sort(key=lambda person:person["age"])
print(students)

numbers = [2,3,4,2,4,8]
result = list(map(lambda x: x* 3,numbers))
print(result)

numbers1 = [2,3,4,2,4,8]
result = list(map(lambda x: x%2==0,numbers1))
print(result) #[True, False, True, True, True, True]

numbers2 = [2,3,4,2,4,8]
result = list(filter(lambda x: x%2==0,numbers2))
print(result) #[2, 4, 2, 4, 8]

numbers3 = [2,3,4,2,4,8]
result = reduce(lambda x,y: x+y,numbers3)
print(result) #23

add = lambda x,y: x+y
print(f"Lambda function of add : {add(3,9)}") #12




Importing modules and building

import random
from datetime import datetime, timezone, timedelta

number = random.randint(1,10)
choice = random.choice(["apple","banana","mango","coconut","orange","maskmeloan"])

print(number)
print(choice)


utc_time = datetime.now(timezone.utc)
print(utc_time) #2026-12-10 10:17:38.150578+00:00
amsterdm = utc_time + timedelta(hours=2)
print(amsterdm)


randint() vs. choice(): randint generates a number from a range, whereas choice selects an element from a collection.timezone - sets a fixed clock offset from UTC
timedelta - represents a duration of time

# operating system
import os
current_dir = os.getcwd()
print(current_dir)



*args - Collects extra positional arguments into a tuple while
**kwargs - Collects extra keyword arguments (key=value) into a dictionary

example :

def createOrders(customer_names,*items,**details):
    print(f"Customer names:{customer_names} ")

# *args is received as a tuple
    print("Items: ", items)
    print("Order details:")
 # **kwargs is received as a dictionary
    for key, value in details.items():
        print(f"  {key}: {value}")

createOrders("Sham","Coffee","Toast","Sandwitch","Macha", payment="UPI", city="Pune",tip=20)


explain
• *args (*items): Lets you pass any number of single values ("Pizza", "Coffee", "Cake"), packed into a tuple ().
• **kwargs (**details): Lets you pass any number of named arguments (city="Mumbai", tip=50), packed into a dictionary {}.

installing packages

pip install requests
pip install pandas
pip install requests pandas matplotlib

API - Pull data from web services, An api ( application programming interface ) is like a waiter at a restaurant. You tell it what you want, and it brings you the data

example:

- connected to a real api
- worked with dates and time
- processed data with pandas
- created a visualization
- handled files and folders
- saved your results



------------ NumPy, pandas , matplotlib.pyplot  -------------------------



import requests
from datatime import datetime, timedelta
import panda as pd
import matplotlib.pyplot as plt

url = f"demo-api"

response = requests.get(url)
data = response.json()

print(data)
data.keys()

#Extract the daily data
daily_data = data['daily']

# create a dataframe
df = pd.DataFrame({
   'date': daily_data['time'],

})

#Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])
print(df)

plt.figure(figsize=(10, 6)),
plt.plot(df['date'], df['max_temp'], marker='o





-- important  ---
from scripts to program


import os

print("Current directory:", os.getcwd())

#check if our data file exists
data_path = "data/sales.csv"
if os.path.exists(data_path):
   print("Found {data_path}")
else:
   print(f" cannot find {data_path}")



--- working with files - read, process and write data files -----------


file handling - File handling allows python applications to create , read, update and delete files
# Writing
with open("data.txt", "w") as file:
    file.write("Learning Python")

# Reading
with open("data.txt", "r") as file:
    content = file.read()

print(content)

# Appending
with open("data.txt", "a") as file:
    file.write("\nLearning GenAI")



csv - spreadsheet data from excel or databases
json files - api responses and configuration data
xml files - structured data from various systems
text file - raw text for processing
parquet files - efficient data storage format


-------- Exception handling -----------
- Exception handling allows applications to handle runtime error without unexpectedly terminating the program ( try , except, else, finally, raise)

Errors -
different types of error are syntax error, TypeError, IndexError, KeyError, ImportError, reference error, etc

Example

try:
    divide = 10/0
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Calculation successful")
finally:
    print("Execution completed")


age = 15

if age < 18:
    raise ValueError("Age must be 18 or above")


try : Contains the code that might generate an exception.
except : Handles the exception if an error occurs inside the try block.
else : Executes only when no exception occurs in the try block.
finally : Executes whether an exception occurs or not. Commonly used for cleanup operations.
raise : Used to explicitly raise an exception when a particular condition occurs.

----- Classes --------

Classes - A class is a blueprint of creating objects. Create your own data types
- Attributes: what data the object stores
- Methods: what the object can do

what is object-oriented programming?
OOP is a easy to organize code by grouping related data and function together. Instead of having separate variables and functions scattered around, you bundle them into objects

without OOP: tools scattered everywhere
with OOP: Tools organized in labeled compartments

self - It refers to the current object. It's how an object keeps track of its own data

instance/object - What you create from the class ( like a cake from the recipe )

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
 
    def bark(self):
        print("Bark!!")

jerry =  Dog(name="Jerry", breed="Labrador")
jerry.breed
jerry.bark()


------ Inheritance ---------

Inheritance is an Object-Oriented Programming (OOP) concept that allows one class (child/derived class) to acquire the properties and methods of another class (parent/base class). The child class also define its own methods and attributes or override inherited methods.

example:
All dogs are animals ( dogs inherit from animals)
Dogs have everything animals have, plus dog-specified things

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

my_dog = Dog("BaaaaLi")
my_dog2 = Dog(name="maxy")

print(my_dog.bark())
print(my_dog.eat())
print(my_dog2)

Important: print(my_dog2) displays the default object representation because you haven't defined a __str__() method.

Method Overriding
Method overriding occurs when a child class provides its own implementation of a method that is already defined in its parent class.


example 2:
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"

    def sound(self):
        return f"{self.name} makes a sounds!"


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

    def sound(self):
        return "Dog barks!"

my_dog = Dog("BaaaaLi")
my_dog2 = Dog(name="maxy")

print(my_dog.bark())
print(my_dog.eat())
print(my_dog.sound())
print(my_dog2)

Remember: When you call dog.sound(), Python executes the child class method instead of the parent method.
 
Super() - It is used to access methods from the parent class without directly referring to the parent class name.

ex:
class Animal:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def eat(self):
        return f"{self.name} is eating!"



class Cat(Animal):
    def __init__(self, name, breed):
        super().__init__(name, breed)
        self.name = name
        self.breed = breed

    def display(self):
        return f"{self.name} is a {self.breed}"


cat = Cat("Tusky", "Persian")

print(cat.display())
print(cat.eat())


functional programming - using functions to transform data
example 1:
def clean_text(text):
          return text.strip().lower()

def remove_punctuation(text):
          return text.replace(".","").replace(",","")

result = remove_punctuation(clean_text("  Hello, World,  ."))


object-oriented programming - using classes to bundle data and behavior



Encapsulation : It is OOPs concept that combines data (attributes) and methods (functions) into a single class and restrict direct access to certain data to protect it from unintended modification.

real-world example: Bank Account
Imagine a bank account:
- You have an account balance.
- You can deposit money.
- You can withdraw money.
- You should not be able to modify your balance directly without following the rules.

Ex:
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   #private attribute

    def deposite(self, amount):
        if amount > 0:
            self.__balance += amount
            return "Amount deposite successfully!"

        return "Invalid amount"

    def getBalance(self):
        return self.__balance

account = BankAccount(5000)
account.deposite(3000)
print(account.getBalance())

Polymorphism : It is an OOP concept that allows the same method name or interface to perform different actions depending on the object or data type.

In simple words: One name, many forms.
Real-world example
Consider different animals:
- Dog makes a barking sound.
- Cat makes a meowing sound.
- Cow makes a mooing sound.
All animals perform the same action (sound()), but the output is different.

example:

class Dog:
    def sound(self):
        return "Dog is barks!"


class Cat:
      def sound(self):
            return "Cat is mewoing!"


class Cow:
     def sound(self):
          return "Cow is booo, moo!"

animals = [Dog(), Cat(), Cow()]

for x in animals:
     print(x.sound())


Abstraction : It is an OOP concept that hides unnecessary internal implementation details and shows only essential features to the user

Real-world example
Consider an ATM machine:
- You insert your card.
- Enter your PIN.
- Select the withdrawal amount.
- Receive cash.

Python provides the abc module to implement abstraction.

from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

# Child class
class Car(Vehicle):

    def start(self):
        return "Car starts with a key"

class Bike(Vehicle):

    def start(self):
        return "Bike starts with a button"

car = Car()
bike = Bike()

print(car.start())
print(bike.start())




Asynchronous Programming

- Asynchronous Programming allows a program to perform other work while waiting for operations such as API requests, network calls, or database responses.

Synchronouse ex:

import time

def task():
    time.sleep(2)
    print("Task completed")

task()


Asynchronouse ex:

import asyncio

async def task():
    await asyncio.sleep(2)
    print("Task completed")

asyncio.run(task())

-- Iterator and Generators ---------

Iterator - An iterator is an object in Python that allows us to access elements of a collection (such as a list, tuple, or dictionary) one at a time.

An iterator remembers its current position and returns the next elements whenever we call next()

Real-world example: Reading a large file
Suppose we have a log file containing 1 million records.

Instead of loading the entire file into memory, Python can read it line by line.

Ex:
numbers = [10,20,30,40,50]

my_iterators = iter(numbers)

print(next(my_iterators))
print(next(my_iterators))
print(next(my_iterators))
print(next(my_iterators))
print(next(my_iterators))



Generator - It allows us to generate values one at a time instead of storing all values in memory.

Generators are created using a function with the yield keyword.
- return terminates the function.
- yield pauses the function and remembers its state.
- When the next value is requested, execution resumes from where it was paused.
Real-world example: Processing large datasets
Suppose an application needs to process 1 million customer records from a database.

Instead of loading all records into memory, we can generate records in batches.

ex1:

def generate_number():
    for number in range(5):
        yield number

    for num in generate_number():
        print(num)

ex2:
def generate_numbers():
    yield 10
    yield 20
    yield 30
    yield 40

numbers = generate_numbers()
print(next(numbers))
print(next(numbers))
print(next(numbers))
print(next(numbers))

- return returns a value and terminates the function.
- yield returns a value temporarily and pauses the function's execution.


Why learn this?
Imagine processing a document containing 10000 paragraphs. You may not want to load and process everything at once. Generators help process data efficiently

Decorators - A Decorator in python is a function that allows us to modify or extend the behavior of another function without changing its original code.

Python uses the @ symbol to apply decorators.

Why do we use decorators?
- To reuse code.
- To add functionality to existing functions.
- To avoid writing the same code repeatedly.
- To improve code readability and maintainability.

ex:

def my_decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")
  return wrapper


@my_decorator
def greet():
   print("Hello")

greet()


Real-world explanation:

Imagine you have an application with:
- Dashboard
- Profile
- Account settings
- Transaction history
All these pages require authentication.

Instead of writing authentication checks repeatedly, we create one login_required decorator and apply it wherever needed.




Virtual Environments and Package Management
Definition: A virtual environment creates an isolated Python environment for each project, so dependencies from different projects do not conflict.
# Create environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Install packages
pip install requests pandas

# Save dependencies
pip freeze > requirements.txt

# Install dependencies from file
pip install -r requirements.txt


Also learn:
- pip
- requirements.txt
- Package versions
- .env files
- Environment variables
- .gitignore


-------------------------------------------------------------------------

NumPy (numerical Python) is an open-source python library used for numerical computing, built around a fast, memory-efficient multi-dimensional array.
It stores data in a continuous block of memory using a single data type.

Example 1:

import numpy as np

numbers = np.array([10,20,30,40,50])

added = numbers + 5
multiplied = numbers * 2

avg = np.mean(numbers)


---

Example 2:

import numpy as np

# print(np.__version__)
students = np.array(["Ali","Sara","Ibrham","Neha","Rahul"])

marks = np.array([
    [59, 89, 99],
    [43, 56, 33],
    [55, 90, 45],
    [45, 67, 100],
    [23, 40, 55]
])

numbers = np.array([10, 20, 30, 40, 50])

print(numbers[1:4])  # [20 30 40]
print(numbers[:3])   # [10 20 30]
print(numbers[::2])  # [10 30 50]

print(marks.ndim)   # 2
print(marks.shape)   #(2, 3)
print(marks.size)    #15 

#Find the Science marks of Rahul using indexing.
print(marks[-1, 1])
# Display the marks of the last three students using slicing.
print(marks[2:])

subjects = np.array(["Maths", "Science", "English"])



print("STUDENT MARKSHEET")
print(marks)

total = np.sum(marks, axis=1)
avarage = np.mean(marks, axis=1)
highest = np.max(marks, axis=1)
lowest = np.min(marks, axis=1)
subject_average = np.mean(marks, axis=0)
result = np.all(marks >= 40, axis=1)

print("\nSTUNDENT PERFORMANCE REPORT")

for i in range(len(students)):
    status = "Pass" if result[i] else "Fail"

    print("\nStudent:", students[i])
    print("Total:", total[i])
    print("Average:", avarage[i])
    print("Highest:",highest[i])
    print("Lowest:",lowest[i])
    print("Result:",status)


print("\nSUBJECT-WISE AVERAGE")

for i in range(len(subjects)):
    print(subjects[i], ":", subject_average[i])

print("\nClass Average:", np.mean(marks))


axis=1: Performs calculations across column for each student (row-wise)
axis=0: Performs calculations down rows for each subject (column-wise)
np.all() - checks whether all conditions are true
np.arange() - generates a sequence of numbers
np.zeros() - creates an array filled with zeros
ndim - Number of dimensions
shape - Number of rows and columns
size - Total number of elements
dtype - Datatype of elements

Why NumPy Over Regular Python Lists?

While Python lists can hold mixed data types (["python", 22, True]), NumPy arrays store elements of the exact same data type in contiguous blocks of memory



--- Pandas : It is an open-source python library used for data manipulation, data analysis, and data cleaning.

It helps us organize filter, update and analyze structured data such as Excel files, CSV files, and database records.

Why do we use Pandas?
- To read and write Excel and CSV files.
- To clean missing or duplicate data.
- To filter and sort records.
- To perform calculations on datasets.
- To group and analyze large amounts of data.
- To combine data from multiple sources.

It has two primary data structures are:
series: A Series is a one-dimensional labeled array. It contains data with an index.
DataFrame: A DataFrame is a two-dimensional data structure containing rows and columns


Example 1:

import pandas as pd

data = {
    "Employee": ["Aarav", "Priya", "Rohan", "Sneha"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [75000, 60000, 82000, 70000]
}


# Convert into a pandas dataframe ( table)
df = pd.DataFrame(data)

# Filter only IT employees
it_staff = df[df["Department"] == "IT"]

# Add a 10% bonus column
df["Bonus"] = df["Salary"] * 0.10

print(df)

Example 2: DataFrame
import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Age": [22,43,29],
    "Marks": [85, 50, 78]
}

df = pd.DataFrame(data)
print(df)
print(df["Name"])
print(df[["Name","Marks"]])

top_students = df[df["Marks"]>80]
print(top_students)

print(df["Marks"].sum())
print(df["Marks"].min())
print(df["Marks"].max())
print(df["Marks"].mean())
print(df["Marks"].count())

# Sort students by marks in descending order

sorted_data = df.sort_values(
    by="Marks",
    ascending=False
)

print(sorted_data)

Example 3: Series

import pandas as pd

marks = pd.Series([85, 90, 78, 95])

print(marks)

Example 5:
import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Age": [22,43,29],
    "Marks": [85, 50, 78]
}

df = pd.DataFrame(data)
print(df)
print(df["Name"])
print(df[["Name","Marks"]])

top_students = df[df["Marks"]>80]
print(top_students)

print(df["Marks"].sum())
print(df["Marks"].min())
print(df["Marks"].max())
print(df["Marks"].mean())
print(df["Marks"].count())

# Sort students by marks in descending order

sorted_data = df.sort_values(
    by="Marks",
    ascending=False
)

print(sorted_data) 

Example 6: Find Missing values

import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Amit"],
    "Marks": [85, None, 78]
}

df = pd.DataFrame(data)

print(df.isnull())

df["Marks"] = df["Marks"].fillna(
    df["Marks"].mean()
)

print(df)

Important

Function                  Purpose
pd.Series()               Creates a Series
pd.DataFrame()            Creates a DataFrame
pd.read_csv()             Reads CSV files
pd.read_excel()           Reads Excel files
df.head()                 Display first rows
df.tail()                 Display last rows
df.info()                 Displays dataset information
df.describe()             Statistical summary
df.dropna()               Removes missing values
df.groupby()              Groups records
df.sort_values()          Sorts records
df.merge()                Joins DataFrames
df.drop_duplicates()      Removes duplicate records




------- Matplotlib : Matplotlib is an open-source Python library used for data visualization. It helps us represent data in graphical formats such as line charts, bar charts, pie charts, histograms, and scatter plots.

Pyplot - It is a module inside Matplotlib that provides functions to create and customize visualizations.

Install Matplotlib:  pip install matplotlib

Why do we use Matplotlib?
- To visualize numerical data.
- To identify trends and patterns.
- To compare different categories.
- To analyze datasets using graphs.
- To create charts and reports for business applications.
- To visualize data during Machine Learning model analysis.

Different types of charts with examples

A. Line Chart - It represents data point connected by lines. It is useful for understanding changes or trends over time.
Example: Monthly sales analysis

import matplotlib.pyplot as plt


days = [1,2,3,4,5,6,7]
views = [120,250,400,380,550,630, 340]

#create a line plot with markers
plt.plot(days, views, marker="o", color="blue", linestyle="-")


plt.title("Daily views")
plt.xlabel("Day")
plt.ylabel("Total views")
plt.grid(True)


plt.show()

Real-world usage:
- Monthly sales tracking.
- Stock price trends.
- Temperature changes.
- Website traffic monitoring.

B. Bar Chart - It represents data using rectangular bars. It is useful for comparing different categories

Example: Student marks comparison

import matplotlib.pyplot as plt

students = ["Rahul", "Priya", "Amit", "Sneha", "Tina", "Rekha"]
marks = [55, 90, 78, 83, 10, 50]

plt.bar(students,marks)
plt.title("Student Marks Comparison")
plt.xlabel("Student")
plt.ylabel("Marks")

plt.show()

Real-world usage:
- Employee performance comparison.
- Department-wise revenue.
- Product sales comparison.
- Student performance reports.

C. Pie Chart - It represents data as slices of a circle. It shows the percentage or proportion of different categories

Example: Monthly expenses

import matplotlib.pyplot as plt

categories = ["Food","Rent","Travel","Shooping","Other Expensives"]
expenses = [5000, 15000, 3000, 57000, 10000]

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%"
)

plt.title("Monthly Expense Distribution")

plt.show()

Real-world usage:
- Monthly budget analysis.
- Market share analysis.
- Department budget distribution.
- Customer segmentation.

D. Histogram - It represents the frequency distribution of numerical data. It helps us understand how frequently values occur within specific ranges.

Example: Student marks distribution

import matplotlib.pyplot as plt

marks = [35, 45, 50, 55, 60, 65, 75, 80, 85, 90, 95]

plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

plt.show()

Real-world usage:
- Exam score distribution.
- Age distribution.
- Customer purchase analysis.
- Data distribution in Machine Learning.


E. Scatter Plot - It displays individual data points to identify relationships between two numerical variables

Example: Study hours vs marks

import matplotlib.pyplot as plt

hours = [1,2,3,4,5,6,7]
marks = [35,40,50,55,65,43,90]

plt.scatter(hours, marks)
plt.title("Study Hours VS Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()

Real-world usage:
- Understanding relationships between variables.
- Sales vs advertising expenditure.
- Study hours vs exam performance.
- Machine Learning data analysis.


Important Matplotlib functions
function           purpose
plt.plot()         Creates a line chart
plt.bar()          Creates a bar chart
plt.pie()          Creates a pie chart
plt.hist()         Creates a histogram
plt.scatter()      Creates a scatter plot
plt.title()        Add chart title
plt.xlable()       Adds X-axis label
plt.ylabel()       Adds Y-axis label
plt.legend()       Displays chart legends
plt.grid()         Adds grid lines
plt.show()         Display the chart
plt.savefig()      Saves the chart as an image    

------ Pydantic : is an open-source python library used for data validation, parsing, and settings management using standard python type notation

ex:

from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    city: str

user = User(
    name="Mayuri",
    age=24,
    city="Pune"
)

print(user.name)


1. Mutable and Immutable Data Types
Definition: Mutable objects can be modified after creation, whereas immutable objects cannot be modified after creation.
Mutable	     Immutable
List	     String
Dictionary   Tuple
Set	     Integer
	     Float
	     Boolean



------------- Interview Question -----------------

What is python?
-> Python is a high-level, interpreted, general-purpose programming language known for its simple syntax and readability. It is used in web development, automation, data science, AI/ML, and application development

What are the main features of Python?
-> - Easy to learn and readable
   - High-level programming language
   - Dynamically typed.
   - Cross-platform
   - Object-oriented
   - Large standard library

Is Python compiled or interpreted?
-> Python is commonly described as an interpreted language. In CPython, source code is first compiled into bytecode, which is executed by the Python Virtual Machine

What is CPython?
-> CPython is the standard and most widely used implementation of Python. It is written primarily in c.

What is PEP 8?
-> PEP 8 is the official python style guide. It provides recommendations for writing readable and consistent Python code.

What is indentation in Python?
-> Indentation defines code blocks instead of using curly braces

What is a variable?
-> A variable is a name that refers to an object in memory

What is dynamic typing?
-> Python determines the type of an object at runtime. You don't need to declare the variable's type explicitly.

What is the difference between a keyword and an identifier?
-> - Keyword: Reserved word with a predefined meaning, such as if ,for ,class
   - Identifier: Name given to a variable, function, or class.

What is the difference between a statement and an expression?
-> - Expression produces a value.
   - Statement performs an action

ex:

x = 10 + 20  # Statement containing an expression

10 + 20      # Expression



What are Python's built in data types?
->
Category	Types
Numeric 	int, float, complex
Boolean 	bool
Text    	str
Sequence 	list, tuple, range
Mapping	        dict
Set	        set, frozenset
Binary  	bytes, bytearray, memoryview
None    	NoneType


What is the difference between mutable and immutable objects?
-> Mutable objects can be modified after creation, whereas immutable objects cannot be modified in place.

ex:
- Mutable: list, dict, set.
- Immutable: string, tuple, int, float, bool

what is the difference between == and is?
-> == : checks whether two objects have equal values
   is : is checks whether two references point to the same object.

a = [1, 2]
b = [1, 2]

print(a == b)  # True
print(a is b)  # False


What is type conversion?
-> Converting a value from one data type to another.

x = "100"
y = int(x)

print(y)
print(type(y))


What is type casting versus type coercion?
-> - Type casting : Explicit conversion by the programmer
   - Type coercion : Implicit conversion performed by Python in supported operations


None - Represents the absence of a value


What is the difference between type() and isinstance()?
-> type() returns the exact object's type. isinstance() checks whether an object belongs to a type or its subclass.

What is unpacking in Python?
-> Unpacking assigns elements of an iterable to multiple variables.
name, age, role = ("Mayuri", 24, "Developer")

What is the difference between a list and a tuple?
->

List    	                      Tuple
Mutable 	                      Immutable
Uses [] 	                      Uses ()
Supports item updates	              Does not support item updates
Suitable for changing collections     Suitable for fixed collections

What is a list?
-> A list is an ordered, mutable collection that allows duplicate elements.


What is a dictionary?
-> A dictionary stores information in key-value pairs.

Can dictionary keys be duplicated?
-> No. Dictionary keys are unique. Assigning an existing key replaces its previous value

What is a set?
-> A set is an unordered collection of unique hashable elements

What is the difference between a set and a frozenset?
-> A set is mutable, while a frozenset is immutable


What is difference between append() and extend()?
->  append() adds one object as a single element. extend() adds elements from an iterable.
a = [1, 2]
a.append([3, 4])
print(a)  # [1, 2, [3, 4]]

b = [1, 2]
b.extend([3, 4])
print(b)  # [1, 2, 3, 4]


What are conditional statement?
-> Conditional statements execute code depending on whether a condition is true or false.

What is the difference between for and while loops?
-> - for : Iterates over an iterable
   - while : Continues while a condition is true

What is the difference between break, continue and pass?
->

Keyword	     Purpose
break	     Terminates the loop
continue     Skips the current iteration
pass	     Placeholder that performs no action

What is the range() function?
-> It generates a sequence of integers.

What is an iterable()?
-> An object that can return its elements one at a time, such as a list, tuple, string, or dict.

What is enumerate()?
-> It returns an index and corresponding value while iterating

names = ["A", "B", "C"]

for index, name in enumerate(names):
    print(index, name)

What is zip()?
-> It combines corresponding elements from multiple iterables

What is a function?
-> A reusable block of code that performs a particular task.

What is the difference between parameters and arguments?
-> Parameters are variables defined in a function declaration
   Arguments are actual values passed when calling the function

def greet(name):  # name is parameter
    print("Hello", name)

greet("Mayuri")   # Mayuri is argument



What is the difference between return and print?
-> print() displays information
   return sends a result back to the caller

What are default arguments?
-> Arguments that have predefined values.

What are keyword arguments?
-> Argument passed using parameters names

What are *args and **kwargs?
-> *args : Accepts a variable number of positional arguments as a tuple
   **kwargs : Accepts a variable number of keyword arguments as a dictionary

Ex:
def display(*args, **kwargs):
    print(args)
    print(kwargs)

display(10, 20, name="Mayuri", role="Developer")


What is a lambda function?
-> A lambda is a small anonymous function written in one expression

square = lambda x: x * x
print(square(5))

What is recursion?
-> Recursion occurs when a function call itself to solve smaller version of problem 

What is variable scope?

Scope determines where a variable can be accessed.
- Local scope: Inside a function.
- Enclosing scope: Inside an outer function.
- Global scope: At module level.
- Built-in scope: Python's built-in names.

What is self ?
-> self refers to the current instance of a class. It is used to access instance attributes and methods.

What is a constructor?
-> __init__() initializes an object's attributes when an instance is created.

What is method overriding?
-> When a child class provides its own implementation of a method inherited from a parent class.

What is method overloading?
-> Method overloading means using same method name with different signatures. Python does not support traditional signature-based method overloading like java, but similar behavior can be achieved using default arguments, *args, and dispatch techniques.

What is polymorphism?
-> Different objects can respond to the same method call in different ways

What is encapsulation?
-> Combining data and methods in a class while controlling access to internal implementation details.

What is abstraction?
-> Hiding implementation details and exposing only essential functionality.

What is difference between class method, static methods and instance methods?
-> Instance method - works with object instance
   Class method    - works with class using cls
   Static method   - Utility method without automatic instance or  class argument

What is super()?
-> It provides a way to access methods from a parent class

What is multiple inheritance?
-> A class inherits from more than one parent class

What is composition?
-> Composition means creating complex objects by combining other objects

What is an iterator?
-> An iterator is an object implementing __iter__() and __next__()

What is a generator?
-> A generator produces values one at a time using yield, rather than storing all values in memory.

What is the difference between yield and return?
-> return : ends the function and returns a result
   yield : produces a value and pauses the generator's execution

What is a decorator?
-> A decorator adds reusable functionality to an existing function or class without directly modifying its implementation.


What is a closure?
-> A closure is a function that remembers variables from its enclosing scope even after the outer function has finishing executing.

Difference between iterator and generator?
-> An iterator is any object implementing the iterator protocol. A generator is a convenient way to create an iterator using a function and yield.

What is a map, filter, and reduce function?
- map(): Applies a function to each item.
- filter(): Selects items based on a condition.
- reduce(): Combines items into a single result.


What is a context manager?
-> A context manager manages resource setup and cleanup, commonly through the with statement

ex:

with open("data.txt", "r") as file:
    content = file.read()

What are magic methods?
-> Special methods with double underscores, such as __init__, __str__ , and __len__

What is shallow copy versus deep copy?
-> Shallow copy: Creates a new outer object ut retain references to nested objects.
   Deep copy: Recursively copies nested objects

ex:

import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

What is the difference between del, remove() and pop()?
-> del: Deletes an item or variable
   remove: removes an item by value
   pop:  removes and return an item

What is garbage collection?
-> Python automatically manages memory and reclaims object that are no longer reachable. CPython primarily uses reference counting along with cyclic garbage collection


What is difference between multithreading and multiprocessing?
->

Multithreading	                Multiprocessing
Multiple threads	        Multiple processes
Share process memory	        Separate process memory
Useful for I/O-bound tasks	Useful for CPU-bound tasks
Lower overhead generally	Higher overhead generally



What is asynchronous programming?
-> It allow tasks to make progress while waiting for operations such as network or database calls

What is difference between synchronous and asynchronous execution?
-> Synchronous execution generally waits for one operation to finish before proceeding. Asynchronous execution can allow other work to progress during waits.


what is an exception?
-> An exception is an error or unexpected event that occurs during program execution


What is try-except?
-> It handles exception to prevent an application from terminating unexpectedly.

What is finally?
-> A block that executes whether an exception occurs or not, typically used for cleanup.

What is raise?
-> Raise explicitly triggers an exception

What is __name__ == "__main++"?
-> It checks whether a python file is being executed directly rather than imported as a module

What is JSON serialization and deserialization?
-> Serialization: Converting python objects into JSON
   Deserialization: Converting JSON into Python objects

ex:


import json

data = {"name": "Mayuri", "age": 24}

# Serialization
json_data = json.dumps(data)

# Deserialization
python_data = json.loads(json_data)

print(python_data)



What is difference between CSV and JSON?
-> CSV represents  tabular data, whereas JSON supports nested structured data.


What is an API?
-> An API is an interface that allows different software applications to communicate

What is REST API?
-> REST is an architectural style for building network based APIs using resources and HTTP methods.


What is authentication?
-> Authentication verifies the identity of a user or application

What is authorization?
-> Authorization determines what an authenticated user or application is allowed to access.

What is middleware?
-> Middleware is code that processes requests and responses within an application's request-handling pipelines

What is a virtual environment?
-> A virtual environment creates an isolated Python environment for a project so its dependencies don't interfere with other projects.

What is requirements.txt?
-> It is a file containing the project's Python dependencies, often with version constraints.
 