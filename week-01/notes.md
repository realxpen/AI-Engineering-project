# Day 1 — Math and Python checks

- Scalars are single numerical values. Python distinguishes integers and floats.
- Parentheses change evaluation order; division precedes subtraction.
- True division returns a float for these operands. Floor division rounds toward negative infinity and returns an int for integer operands.
- Catching ZeroDivisionError lets the script continue rather than crash.

## Actual output

Executed with Python in a local test environment (not GitHub Actions).

```text
Scalars & variables
learning_rate 0.01 <class 'float'>
count 10 <class 'int'>
weight 0.75 <class 'float'>

Algebra & precedence
(10 - 4) / 2 = 3.0
10 - 4 / 2 = 8.0

Division comparison
4 / 2 = 2.0 <class 'float'>
4 // 2 = 2 <class 'int'>
5 / 2 = 2.5 <class 'float'>
5 // 2 = 2 <class 'int'>

Edge-case guard
Caught ZeroDivisionError: division by zero
Script completed.
```

All predictions matched the observed output. The script exited successfully.
