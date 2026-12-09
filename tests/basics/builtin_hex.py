# test builtin hex function

print(hex(1))
print(hex(-1))
print(hex(15))
print(hex(-15))

print(hex(12345))
print(hex(0x12345))
print(hex(False))
print(hex(True))


class IntSub(int):
    pass


print(hex(IntSub(0x42)))


class WithInt:
    def __int__(self):
        return 1


for bad in (None, (1,), "1", WithInt()):
    try:
        hex(bad)
    except TypeError:
        print("TypeError")
