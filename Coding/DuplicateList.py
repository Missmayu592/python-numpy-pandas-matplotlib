numbers = [1,2,3,2,3,4,5,4]

seen = set()
duplicates = set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)


print(duplicates)