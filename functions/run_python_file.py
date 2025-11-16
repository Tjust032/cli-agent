import subprocess
import os

def run_python_file(working_directory, file_path, args=[]):
    try:
        path = os.path.join(working_directory, file_path)
        
        resolved_path = os.path.abspath(path)
        resolved_working_dir = os.path.abspath(working_directory)
        
        if not resolved_path.startswith(resolved_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(resolved_path):
            return f'Error: File "{file_path}" not found.'
        
        if not file_path.endswith('.py'):
            return f'Error "{file_path}" is not a Python file.'
        
        cmd = ['python3', path] + args
        
        completed_process = subprocess.run(
            cmd,
            timeout=30,
            capture_output=True,
            text=True,
        )
        
        stdout = completed_process.stdout
        stderr = completed_process.stderr
        return_code = completed_process.returncode
        
        output_parts = []
        
        if stdout:
            output_parts.append(f"STDOUT:\n{stdout}")
        
        if stderr:
            output_parts.append(f"STDERR:\n{stderr}")
        
        if return_code != 0:
            output_parts.append(f"Process exited with code {return_code}")
            
        # If no output was produced
        if not output_parts:
            return "No output produced."
        
        return '\n'.join(output_parts)
    except subprocess.TimeoutExpired:
        return "Error: executing Python file: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"