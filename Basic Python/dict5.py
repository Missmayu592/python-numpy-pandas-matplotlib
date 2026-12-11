person = {
    "name":"Shila",
    "age":28,
    "city":"Mumbai",
    "Is_Human":True
}

# print(person)
# print(person.keys())
# print(person.values())
# print(person.items())
# print(person.get("city"))
person.update({"Is_Human":False})
print(person)
person["country"] = "India"
print(person)