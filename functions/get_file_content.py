import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        path = os.path.join(working_directory, file_path)
        
        resolved_path = os.path.abspath(path)
        resolved_working_dir = os.path.abspath(working_directory)
        
        if not resolved_path.startswith(resolved_working_dir):
            return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"
        
        if not os.path.isfile(resolved_path):
            return f"Error: File not found or is not regular file {file_path}"
        
        with open(resolved_path, "r") as f:
            content = f.read()
            if len(content) > MAX_CHARS:
                content = content[:MAX_CHARS + 1] + f'[...File "{file_path}" truncated at 10000 characters]'
        
        return content
    except Exception as e:
        return f"Error: {e}"
