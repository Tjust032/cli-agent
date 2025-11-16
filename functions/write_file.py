import os

def write_file(working_directory, file_path, content):
    try:
        path = os.path.join(working_directory, file_path)
        
        resolved_path = os.path.abspath(path)
        resolved_working_dir = os.path.abspath(working_directory)
        
        if not resolved_path.startswith(resolved_working_dir):
            return f"Error: Cannot write '{file_path}' as it is outside the permitted working directory"
        
        if not os.path.exists(resolved_path):
            dir_to_create = os.path.dirname(resolved_path)
            if dir_to_create:
                os.makedirs(dir_to_create, exist_ok=True)
            
        with open(resolved_path, "w") as f:
            f.write(content)
            
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
