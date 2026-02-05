def cube(x):
    return x * x * x

print(cube(2))

l = [1,2,4,6,3]
#newl = []
#for item in l:
# newl.append(cubbe(item))

newl = list(map(cube, l))
print(newl)