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