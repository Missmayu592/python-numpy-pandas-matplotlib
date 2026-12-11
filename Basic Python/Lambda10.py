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