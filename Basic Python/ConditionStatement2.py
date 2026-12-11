# temp = 10

# if temp > 30:
#     print("It's warm!")
# elif temp > 20:
#     print("It's nice!")
# else:
#     print("It's cold!")
# print("Condition Done!")


# age = int(input("Enter an age: "))

# if age > 50 | age < 100:
#     print("You can drink!")
# elif (age > 30 | age < 50):
#     print("You can drink coldrinks!")
# elif age < 30:
#     print("You can drink milk!")
# else:
#     print("Drink plain water only!")


# for x in range(5):
#     for y in range(3):
#         print(f"({x},{y})")

# for x in "Python":
#     print(x)

# for x in [1,2,3,4,5]:
#     print(x)


count = 0
for x in range(1, 10):
    if (x%2)==0:
        count+=1
        print(x)

print(f"we have count of even number is {count}")