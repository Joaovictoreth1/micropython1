# test builtin oct function

print(oct(1))
print(oct(-1))
print(oct(15))
print(oct(-15))

print(oct(12345))
print(oct(0o12345))
print(oct(False))
print(oct(True))


class IntSub(int):
    pass


print(oct(IntSub(0o77)))


class WithInt:
    def __int__(self):
        return 1


for bad in (None, (1,), "1", WithInt()):
    try:
        oct(bad)
    except TypeError:
        print("TypeError")
