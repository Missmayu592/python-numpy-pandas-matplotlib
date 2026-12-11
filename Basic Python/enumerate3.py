fruits = ["Apple","Banana","Mango","Mulberry","mango"]

for index,fruit in enumerate(fruits):
    print(index+1,fruit)


names = ["Ali", "Aliya", "Bob", "Jhon", "Shone","Don"]
ages = [23, 33, 20, 28, 50,40]


for name , age in zip(names,ages):
    print(name, age)