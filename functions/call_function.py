from functions.run_python_file import run_python_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file

from google.genai import types

# Map function names to actual function objects
FUNCTION_MAP = {
    "run_python_file": run_python_file,
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file
}

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    # Get the function to call
    func = FUNCTION_MAP.get(function_call_part.name)
    
    if not func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ]
        )
    
    # Convert arguments to dictionary for keyword args
    kwargs = dict(function_call_part.args)
    
    # Manually set working directory arg to ./calculator always
    kwargs["working_directory"] = "./calculator"
    
    # Execute function and return result
    result = func(**kwargs)
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": result},
            )
        ]
    )
