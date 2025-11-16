import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from function_schemas import *
from functions.call_function import call_function

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

def get_user_prompt():
    """Get and validate user prompt for CLI args"""
    if len(sys.argv) <= 1:
        print("Usage: python main.py <prompt>")
        print("Example: python main.py 'Took you this long, huh,'")
        sys.exit(1)

    return sys.argv[1]

def initialize_gemini_client():
    """Initialize and return Gemini client"""
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    
    if not api_key:
        print("GEMINI_API_KEY not found")
        sys.exit(1)
    
    client = genai.Client(api_key=api_key)
    
    return client
    


def main():
    user_prompt = get_user_prompt()
    client = initialize_gemini_client()
    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    
    try:
        messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)])
        ]
        
        # Model running
        response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
        )
        
        if response.function_calls:
            for func_call in response.function_calls:
                function_call_result = call_function(
                    function_call_part=func_call, 
                    verbose='--verbose' in sys.argv
                )
                
                # Always capture the result to ensure it worked
                if function_call_result and function_call_result.parts[0].function_response.response:
                    if '--verbose' in sys.argv:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                    # In normal mode, just show a simple indicator
                    else:
                        print(".", end="", flush=True)  # Progress indicator
                else:
                    print(f"\n⚠ Function call failed to return a response")
        elif response.text:
            print(response.text)
            if '--verbose' in sys.argv:
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        else:
            print("No response generated, exiting system")
            sys.exit(1)
        
    except Exception as e:
        print(f"Error generating: {e}")
        sys.exit(1)
        

if __name__ == "__main__":
    main()
