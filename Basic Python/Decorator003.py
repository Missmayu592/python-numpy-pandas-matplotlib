def my_decorator(func):
    def wrapper():
        print("Before executing the function")

        func()

        print("After executing the function")

    return wrapper

@my_decorator
def say_hello():
    print("Hello, Users!")

say_hello()