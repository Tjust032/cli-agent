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
    You should use your available tools to investigate when prompted.
    
    Make sure to avoid duplicate responses
    """
    
    try:
        messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)])
        ]
        
        # Model running
        max_iters = 20
        for iteration in range(max_iters):
            response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
            )

            # Append the model's response to conversation history
            if response.candidates:
                messages.append(response.candidates[0].content)

            # Handle function calls - all responses must be sent together
            if response.function_calls:
                function_response_parts = []

                for func_call in response.function_calls:
                    function_call_result = call_function(
                        function_call_part=func_call,
                        verbose='--verbose' in sys.argv
                    )

                    # Extract the function response part from the Content object
                    function_response_parts.append(function_call_result.parts[0])

                    # Print progress indicator
                    if '--verbose' in sys.argv:
                        result_data = function_call_result.parts[0].function_response.response
                        print(f"-> {result_data}")
                    else:
                        print(".", end="", flush=True)

                # Create a single message with ALL function responses
                function_response_message = types.Content(
                    role="user",
                    parts=function_response_parts
                )
                messages.append(function_response_message)

            # If no function calls, check if we have a final text response
            elif response.text:
                print(response.text)
                if '--verbose' in sys.argv:
                    print(f"\nUser prompt: {user_prompt}")
                    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                    print(f"Iterations: {iteration + 1}")
                break
            else:
                print("No response generated, exiting system")
                sys.exit(1)
        
    except Exception as e:
        print(f"Error generating: {e}")
        sys.exit(1)
        

if __name__ == "__main__":
    main()
