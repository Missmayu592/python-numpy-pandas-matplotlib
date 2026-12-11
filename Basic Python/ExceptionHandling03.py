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