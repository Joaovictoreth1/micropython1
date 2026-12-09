# test builtin bin function
# requires: int-big

print(bin(12345678901234567890))


class IntSub(int):
    pass


print(bin(IntSub(12345678901234567890)))
