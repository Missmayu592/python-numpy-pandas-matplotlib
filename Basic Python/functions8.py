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
