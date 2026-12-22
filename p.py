
# Legacy Code

def f(p, q):
    t = p * q
    t = t + t * 0.17
    return t

# Test cases
assert f(100, 2) == 234.0
assert f(0, 5) == 0.0
assert f(50, 1) == 58.5

print("Legacy code tests passed")
print("Total price:", f(100, 2))
