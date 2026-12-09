x = 10
y = 1


def f():
    x = 5
    return x * 2


def g():
    global x
    x = x + 1


def h(n):
    n = n + 100
    return n


print(f())  # 10
print(x)    # 10
g()
print(x)    # 11
print(h(y)) # 101
print(y)    # 1