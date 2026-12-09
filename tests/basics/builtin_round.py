# test round() with integral values

tests = [
    False, True,
    0, 1, -1, 10
]
for t in tests:
    print(round(t))
    print(round(t, None))

try:
    round(None)
except TypeError:
    print("TypeError")
