from functions.run_python_file import run_python_file

print("Result for main.py:should print the calculator's usage instructions")
print(run_python_file("calculator", "main.py"))
print()

print('Result for "main.py", ["3 + 5"]:should run the calculator... which gives a kinda nasty rendered result')
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print()
 
print('Result for "tests.py": should run the calculator\'s tests successfully')
print(run_python_file("calculator", "tests.py"))
print()

print('Result for "../main.py": this should return an error')
print(run_python_file("calculator", "../main.py"))
print()

print('Result for "nonexistent.py": this should return an error')
print(run_python_file("calculator", "nonexistent.py"))
print()

print('Result for "lorem.txt": this should return an error')
print(run_python_file("calculator", "lorem.txt"))
print()


 