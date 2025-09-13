from src.tools.coder import CoderTools

# Test without GitHub (should still work)
coder = CoderTools()
print(f"Tools available without GitHub: {len(coder.get_tools())}")

# Test with GitHub (would need valid credentials)
# coder_with_github = CoderTools(
#     github_app_id="your_app_id",
#     github_app_private_key="your_private_key",
#     github_repository="owner/repo"
# )
# print(f"Tools available with GitHub: {len(coder_with_github.get_tools())}")

# Test Python execution
code = """
def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

print(fibonacci(10))
"""

result = coder.execute_python(code)
print(f"Fibonacci result: {result}")