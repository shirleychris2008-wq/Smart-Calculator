from operations import add, subtract, multiply, divide

assert add(10, 20) == 30
assert subtract(20, 10) == 10
assert multiply(5, 6) == 30
assert divide(20, 5) == 4
assert divide(20, 0) == "Cannot divide by zero!"

print("All tests passed!")