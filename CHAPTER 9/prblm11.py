with open("old11.txt") as f:
    content = f.read()

with open("renamed_by_python.txt", "w") as f:
    f.write(content)