# test builtin pow() with integral values
# 3 arg version

try:
    print(pow(3, 4, 7))
except NotImplementedError:
    print("SKIP")
    raise SystemExit

# test some edge cases
print(pow(1, 1, 1))
print(pow(0, 1, 1))
print(pow(1, 0, 1))
print(pow(1, 0, 2))
print(pow(0, 0, 5))
print(pow(0, 1, 5))
print(pow(0, 0, 1))

# a negative modulus gives a result with the sign of the modulus
print(pow(1, 0, -1))
print(pow(1, 0, -2))
print(pow(3, 0, -5))
print(pow(-3, 0, -5))
print(pow(3, 4, -5))

# 3 arg pow is defined to only work on integers
try:
    print(pow("x", 5, 6))
except TypeError:
    print("TypeError expected")

try:
    print(pow(4, "y", 6))
except TypeError:
    print("TypeError expected")

try:
    print(pow(4, 5, "z"))
except TypeError:
    print("TypeError expected")

# pow(x, y, None) is equivalent to pow(x, y)
print(pow(0, 1, None))
print(pow(1, 0, None))
print(pow(-2, 3, None))
print(pow(3, 8, None))

# bool arguments in base, exponent, and modulus positions
print(pow(True, 1, 1))
print(pow(1, True, 1))
print(pow(1, 1, True))
print(pow(False, True, 5))
print(pow(True, False, 5))
print(pow(3, True, 5))
try:
    pow(1, 1, False)
except ValueError:
    print("ValueError")


# int subclass arguments
class IntSub(int):
    pass


print(pow(IntSub(3), IntSub(4), IntSub(7)))

# negative exponent (modular inverse)
print(pow(0, -1, 1))
print(pow(2, -1, 1))
print(pow(2, -5, -1))
print(pow(3, -1, 7))
print(pow(3, -2, 7))
print(pow(-3, -1, 7))
print(pow(-3, -2, 7))
print(pow(3, -1, -7))
print(pow(3, -2, -7))
print(pow(-3, -1, -7))
print(pow(-3, -2, -7))

for args in ((0, -1, 7), (2, -1, 4), (2, -1, -4), (6, -2, 9)):
    try:
        pow(*args)
    except ValueError:
        print("ValueError")
