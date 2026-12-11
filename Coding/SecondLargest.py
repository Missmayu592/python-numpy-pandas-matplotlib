numbers = [10,20,33,23, 0 , -1,99,39,34]

unique = sorted(set(numbers))

if len(unique) > 0 :
    print(unique[-2])
else:
    print("Second largest number not available")