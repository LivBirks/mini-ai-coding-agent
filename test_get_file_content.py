from functions.get_file_content import get_file_content

# test 1
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

# test 2
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("get_file_content(\"calculator\", \"main.py\")")
result2 = get_file_content("calculator", "main.py")
print(result2)

# test 3
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("get_file_content(\"calculator\", \"pkg/calculator.py\")")
result3 = get_file_content("calculator", "pkg/calculator.py")
print(result3)

# test 4
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("get_file_content(\"calculator\", \"/bin/cat\")")
# this should return an error string
result4 = get_file_content("calculator", "/bin/cat")
print(result4)

# test 5
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("get_file_content(\"calculator\", \"pkg/does_not_exist.py\")")
# this should return an error string
result5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(result5)