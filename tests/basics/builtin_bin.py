# test builtin bin function

print(bin(1))
print(bin(-1))
print(bin(15))
print(bin(-15))

print(bin(12345))
print(bin(0b10101))

print(bin(0b10101010101010101010))
print(bin(False))
print(bin(True))


class IntSub(int):
    pass


print(bin(IntSub(66)))


class WithInt:
    def __int__(self):
        return 1


for bad in (None, (1,), "1", WithInt()):
    try:
        bin(bad)
    except TypeError:
        print("TypeError")
