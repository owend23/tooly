from src.tools.coder import CoderTools
import os
from dotenv import load_dotenv
load_dotenv()

# Initialize with langchain repo
coder = CoderTools(
    github_repository="langchain-ai/langchain"
)

# Check available tools
tools = coder.get_tools()
print(f"Available tools: {[tool.name for tool in tools]}")

# If GitHub is configured, try to get repo info
if coder.github_toolkit:
    # Get the first tool (should be GetIssue or similar)
    github_tools = coder.github_toolkit.get_tools()
    print(f"\nGitHub tools available: {[tool.name for tool in github_tools]}")
else:
    print("\nNo GitHub access token found. Set GITHUB_API_KEY environment variable.")