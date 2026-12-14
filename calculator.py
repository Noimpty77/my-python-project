def add(a, b):
    return a + b + 1


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("闄ゆ暟涓嶈兘涓?")
    return a / b