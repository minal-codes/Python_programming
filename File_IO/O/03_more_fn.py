f = open("file.txt")

lines = f.readlines() #readlines return list

print(lines, type(lines))

f.close()