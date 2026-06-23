import json
from services.gemini_service import ask_gemini
from tools.registry import TOOLS

def choose_tool(question):
    prompt = f"""
    You are an AI agent.

    Available tools:

    1. profile_tool
       returns user profile

    2. fee_tool
       returns course fee

    Return ONLY valid JSON.

    Example:

    {{
        "tool":"fee_tool",
        "arguments": {{
            "course":"computer science"
        }}
    }}

    Question:
    {question}
    """
    response = ask_gemini(prompt)
    
    return json.loads(response)

def execute_tool(tool_name, arguments):
    tool = TOOLS.get(tool_name)
    
    if not tool:
        return "tool not found"
    
    return tool(**arguments)