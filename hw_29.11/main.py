# 1 TASK: 28
# def f(a, b):
#     if a < b: return 0
#     if a == b: return 1

#     return f(a - 2, b) + f(a // 2, b) + f(a // 3, b)

# print(f(38, 12) * f(12, 3))


# 2 TASK: 188
# def f(a, b):
#     if a > b or a == 14: return 0
#     if a == b: return 1

#     return f(a + 1, b) + f(a * 2, b) + f(a * 3, b)

# print(f(2, 39))


# 4 TASK: 960
# def f(a, b):
#     F = str(a).count('1') > 0
#     if a > b: return 0
#     if a == b: return 1

#     m = int(str(a).replace('1', '3')) if F else a

#     return f(a + 1, b) + f(m, b) if F else f(a + 1, b)

# print(f(10, 94))


# 3 TASK: 1760
# def f(a, b):
#     if a < b or a == 4: return 0
#     if a == b: return 1

#     return f(a - 1, b) + f(a // 2, b)

# print(f(60, 20) * f(20, 1))


# 5 TASK: 14
# def f(a):
#     if len(str(a)) == 10: return 1
#     if len(str(a)) > 10: return 0

#     return f(int(str(a) + '0')) + f(int(str(a) + str(a)[::-1]))

# print(f(7))


# 6 TASK: 0
# def f(a, b):
#     if a > b or a == 19: return 0
#     if a == b: return 1

#     return f(a + 2, b) + f(a * 2, b) + f(a * 3, b)

# print(f(3, 28) * f(28, 35))


# 7 TASK: 16
# def f(a, b):
#     if a > b or str(a).count('3') > 0: return 0
#     if a == b: return 1

#     return f(a + 1, b) + f(a * 2, b)

# print(f(1, 40))


# 8 TASK: 40
# def f(a, b):
#     if a > b or a == 10: return 0
#     if a == b: return 1

#     return f(a + 1, b) + f(a + 5, b) + f(a * 2, b)

# print(f(2, 16))


# 9 TASK: 72
# def f(a, b):
#     if a < b: return 0
#     if a == b: return 1

#     return f(a - 1, b) + f(a // 3, b)

# print(f(33, 9) * f(9, 1))


# 10 TASK: 9521
# def f(a, b):
#     if a > b or a % 2 == 0: return 0
#     if a == b: return 1

#     return f(a + 1, b) + f(a + 2, b) + f(a * 3, b) + f((a // 3 + 1) * 3, b)

# print(f(3, 77))