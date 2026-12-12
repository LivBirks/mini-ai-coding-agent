from functions.run_python_file import run_python_file

# test 1
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("should print the calculator's usage instructions")
print("run_python_file(\"calculator\", \"main.py\")")
result = run_python_file("calculator", "main.py")
print("RESULT")
print(result)

# test 2
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("should run the calculator... which gives a kinda nasty rendered result")
print("run_python_file(\"calculator\", \"main.py\", [\"3 + 5\"])")
result2 = run_python_file("calculator", "main.py", ["3 + 5"])
print("RESULT")
print(result2)

# test 3
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("should run the calculator's tests successfully")
print("run_python_file(\"calculator\", \"tests.py\")")
result3 = run_python_file("calculator", "tests.py")
print("RESULT")
print(result3)

# test 4
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("this should return an error")
print("run_python_file(\"calculator\", \"../main.py\")")
result4 = run_python_file("calculator", "../main.py")
print("RESULT")
print(result4)

# test 5
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("this should return an error")
print("run_python_file(\"calculator\", \"nonexistent.py\")")
result5 = run_python_file("calculator", "nonexistent.py")
print("RESULT")
print(result5)

# test 6
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("this should return an error")
print("run_python_file(\"calculator\", \"lorem.txt\")")
result6 = run_python_file("calculator", "lorem.txt")
print("RESULT")
print(result6)