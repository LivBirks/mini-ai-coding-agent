from functions.write_file import write_file

# test 1
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("write_file(\"calculator\", \"lorem.txt\", \"wait, this isn't lorem ipsum\")")
result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(result)


# test 2
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("write_file(\"calculator\", \"pkg/morelorem.txt\", \"lorem ipsum dolor sit amet\")")
result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(result2)

# test 3
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("write_file(\"calculator\", \"/tmp/temp.txt\", \"this should not be allowed\")")
result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(result3)
