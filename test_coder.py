from src.tools.coder import CoderTools

coder = CoderTools()

# Test: Write a function that calculates factorial
code = """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
print(factorial(10))
"""

result = coder.execute_python(code)
print(f"Result: {result}")