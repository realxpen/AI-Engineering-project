# Scalars & variables
learning_rate = 0.01
count = 10
weight = 0.75
# Prediction: learning_rate and weight are floats; count is an int.
print('Scalars & variables')
for name, value in [('learning_rate', learning_rate), ('count', count), ('weight', weight)]:
    print(name, value, type(value))

# Algebra & precedence
print('\nAlgebra & precedence')
# Prediction: parentheses first, giving 3.0.
print('(10 - 4) / 2 =', (10 - 4) / 2)
# Prediction: division first, giving 8.0.
print('10 - 4 / 2 =', 10 - 4 / 2)

# Division comparison
print('\nDivision comparison')
# Prediction: 2.0 (float) and 2 (int), equal in value.
print('4 / 2 =', 4 / 2, type(4 / 2))
print('4 // 2 =', 4 // 2, type(4 // 2))
# Prediction: 2.5 (float) and 2 (int), different values.
print('5 / 2 =', 5 / 2, type(5 / 2))
print('5 // 2 =', 5 // 2, type(5 // 2))

# Edge-case guard
print('\nEdge-case guard')
# Prediction: ZeroDivisionError is caught and the script continues.
try:
    print(10 / 0)
except ZeroDivisionError as error:
    print('Caught ZeroDivisionError:', error)
print('Script completed.')
