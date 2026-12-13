# test slices; only 2 argument version supported by MicroPython at the moment
# requires: slice

x = list(range(10))

# Assignment
l = list(x)
l[1:3] = [10, 20]
print(l)
l = list(x)
l[1:3] = [10]
print(l)
l = list(x)
l[1:3] = []
print(l)
l = list(x)
del l[1:3]
print(l)

l = list(x)
l[:3] = [10, 20]
print(l)
l = list(x)
l[:3] = []
print(l)
l = list(x)
del l[:3]
print(l)

l = list(x)
l[:-3] = [10, 20]
print(l)
l = list(x)
l[:-3] = []
print(l)
l = list(x)
del l[:-3]
print(l)

# assign a tuple
l = [1, 2, 3]
l[0:1] = (10, 11, 12)
print(l)

# assign arbitrary iterables (range, str, generator) and self-assignment
l = [10, 20]
l[0:1] = range(4)
print(l)

l = [1, 2, 3]
l[1:2] = "ab"
print(l)

l = [1, 2, 3]
l[1:3] = (i * 10 for i in range(3))
print(l)

l = list(range(6))
l[1:3] = l
print(l)

# RHS of slice must be an iterable
try:
    [][0:1] = 123
except TypeError:
    print('TypeError')
