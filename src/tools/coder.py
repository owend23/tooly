from langchain_experimental.tools import PythonREPLTool
from langchain_community.agent_toolkits.github.toolkit import GitHubToolkit
from langchain_community.utilities.github import GitHubAPIWrapper
from typing import List, Any, Optional
import os


class CoderTools:
    def __init__(self, github_access_token: Optional[str] = None,
                 github_repository: Optional[str] = None):
        self.python_repl = PythonREPLTool()
        self.github_toolkit = None
        
        # Initialize GitHub with PAT
        token = github_access_token or os.getenv("GITHUB_API_KEY")
        repository = github_repository or os.getenv("GITHUB_REPOSITORY")
        
        if token and repository:
            github_api = GitHubAPIWrapper(
                github_access_token=token,
                github_repository=repository
            )
            self.github_toolkit = GitHubToolkit.from_github_api_wrapper(github_api)
    
    def get_tools(self) -> List[Any]:
        tools = [self.python_repl]
        if self.github_toolkit:
            tools.extend(self.github_toolkit.get_tools())
        return tools
    
    def execute_python(self, code: str) -> str:
        return self.python_repl.run(code)