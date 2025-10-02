import sys

x = []

print(sys.getrefcount(x))  # 2

y = x

print(sys.getrefcount(x))  # 3

del y

print(sys.getrefcount(x))  # 2
