# test builtin ord with unicode characters

print(ord("α"))


class StrSub(str):
    pass


print(ord(StrSub("α")))
print(ord(StrSub("é")))
