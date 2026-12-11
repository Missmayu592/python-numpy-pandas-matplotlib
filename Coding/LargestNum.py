numbers = [10,20,33,23,99,39,34]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(largest)