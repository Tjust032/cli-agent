import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        path = os.path.join(working_directory, directory)
        
        resolved_path = os.path.abspath(path)
        resolved_working_dir = os.path.abspath(working_directory)
        
        if not resolved_path.startswith(resolved_working_dir):
            return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"

        if not os.path.isdir(resolved_path):
            return f"Error: '{directory} is not a directory"
        
        # Get contents
        items = []
        for item in os.listdir(resolved_path):
            item_path = os.path.join(resolved_path, item)
            
            file_size = os.path.getsize(item_path)
            
            is_dir = os.path.isdir(item_path)
            
            items.append(f" - {item}: file_size={file_size} bytes, is_dir={is_dir}")
        
        return "\n".join(items)
    except Exception as e:
        return f"Error: {e}"