from turtle import *
from ipaddress import *

def task_2():
    print('w x z y')

    for w in range(2):
        for x in range(2):
            for z in range(2):
                for y in range(2):
                    F = (not x or y) and (x == (not z)) and w

                    if F:
                        print(w, x, z, y)

def task_3():
    print(137)

def task_5():
    cnt = 0

    for n in range(1, 10000):
        n2 = f'{n:b}'

        if n % 2 == 0:
            n2 += '00'
        else:
            n2 += '10'

        if n2.count('1') % 2 == 0:
            n2 += '0'
        else:
            n2 += '1'

        r = int(n2, 2)

        if 130 <= r <= 350:
            cnt += 1

    print(cnt)

def task_6():
    screensize(2000, 2000)
    speed(1000)

    k = 100

    left(90)
    pendown()

    right(30)

    begin_fill()
    for i in range(6):
        forward(6 * k)
        right(120)
        forward(6 * k)
        right(60)
    end_fill()

    canvas = getcanvas()

    cnt = 0
    for x in range(-100, 100):
        for y in range(-100, 100):
            if canvas.find_overlapping(x * k, y * k, x * k, y * k) == (5, ):
                cnt += 1

    print(cnt)

def task_8():
    from itertools import permutations

    alph = 'КАЛИНКА'

    cnt = 0
    for i in set(permutations(alph, r=7)):
        cnt += 1

    print(cnt)

def task_9():
    with open('9.txt', 'r') as file:
        cnt = 0

        for line in file:
            nums = [float(i.replace(',', '.')) for i in line.split()]

            if (nums[0] + nums[1] + nums[-1]) > (nums[5] + nums[6] + nums[7]):
                cnt += 1

    print(cnt)

def task_10():
    ip_net = ip_network(f'150.160.170.190/23', 0)
    cnt = 0

    for i in ip_net.hosts():
        cnt += 1

    print(cnt)

def task_13():
    def f(a, b):
        if a > b: return 0
        if a == b: return 1

        return f(a + 1, b) + f(a * 2, b) + f(a * 5, b)

    print(f(1, 10) * f(10, 20) * f(20, 38))

def task_14():
    def to_3(x):
        s = ''

        while x > 0:
            s += str(x % 3)
            x //= 3

        return s[::-1]

    for x in range(10000):
        a = 81 ** 8 + 3 ** 7 - 9 - x
        a3 = to_3(a)

        if a3.count('2') == 30:
            print(x)
            break

def task_16():
    F = [0] * 1000

    for n in range(1000):
        if n == 1 or n == 2:
            F[n] = 1
        if n % 3 == 0:
            F[n] = n + F[n // 3]
        if n > 2 and n % 3 != 0:
            F[n] = n * F[n - 2]

    print(F[35])

def task_18():
    print(2146, 1359)

def task_19():
    def game(k, x):
        if k >= 85 and x == 3: return True
        if k < 85 and x == 3: return False
        if x > 3: return False

        if x % 2 == 0:
            return game(k + 1, x + 1) or game(k + 2, x + 1) or game(k * 4 - 1, x + 1)
        else:
            return game(k + 1, x + 1) or game(k + 2, x + 1) or game(k * 4 - 1, x + 1)

    for s in range(1, 85):
        if game(s, 1):
            print(s)
            break

def task_20():
    def game(k, x):
        if k >= 85 and x == 4: return True
        if k < 85 and x == 4: return False
        if k >= 85: return False

        if x % 2 == 1:
            return game(k + 1, x + 1) or game(k + 2, x + 1) or game(k * 4 - 1, x + 1)
        else:
            return game(k + 1, x + 1) and game(k + 2, x + 1) and game(k * 4 - 1, x + 1)

    for s in range(1, 85):
        if game(s, 1):
            print(s, end=' ')

def task_21():
    def game(k, x):
        if k >= 85 and (x == 3 or x == 5): return True
        if k < 85 and x == 5: return False
        if k >= 85: return False

        if x % 2 == 0:
            return game(k + 1, x + 1) or game(k + 2, x + 1) or game(k * 4 - 1, x + 1)
        else:
            return game(k + 1, x + 1) and game(k + 2, x + 1) and game(k * 4 - 1, x + 1)

    for s in range(1, 22):
        if game(s, 1):
            print(s, end=' ')

task_2() #yzxw
task_3()
task_5() # 27
#task_6() # 31
task_8() # 1260
task_9() # 15
task_10() # 510
task_13() # 36
task_14() # 2183
task_16() # 6160
task_18() # 2146 1359
task_19() # 6
task_20() # 19 20
task_21() # 18