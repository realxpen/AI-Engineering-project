# Scalars and variables
learning_rate = 0.01
count = 10
weight = 0.75

# I expect float, int and float
print(learning_rate, type(learning_rate))
print(count, type(count))
print(weight, type(weight))

# Algebra and precedence

# I expect 3.0
print((10 - 4) / 2)

# I expect 8.0
print(10 - 4 / 2)

# Division

# I expect 2.0 and 2
print(4 / 2)
print(4 // 2)

# I expect 2.5 and 2
print(5 / 2)
print(5 // 2)

# Handling division by zero

# I expect an error
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
