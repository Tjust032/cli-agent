from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    # Test 1
    res = run_python_file("calculator", "main.py")
    print('run_python_file("calculator", "main.py"):')
    print("Execution result:")
    print(res)
    print()
    
     # Test 2
    res = run_python_file("calculator", "main.py", ["3 + 5"])
    print('run_python_file("calculator", "main.py"):')
    print("Execution result:")
    print(res)
    print()
    
     # Test 3
    res = run_python_file("calculator", "tests.py")
    print('run_python_file("calculator", "tests.py"):')
    print("Execution result:")
    print(res)
    print()
    
     # Test 4
    res = run_python_file("calculator", "../main.py")
    print('run_python_file("calculator", "../main.py"):')
    print("Execution result:")
    print(res)
    print()
    
     # Test 5
    res = run_python_file("calculator", "nonexistent.py")
    print('run_python_file("calculator", "nonexistent.py"):')
    print("Execution result:")
    print(res)
    print()
    
     # Test 6
    res = run_python_file("calculator", "lorem.txt")
    print('run_python_file("calculator", "lorem.txt"):')
    print("Execution result:")
    print(res)
    print()
    
    
    

if __name__ == "__main__":
    main()