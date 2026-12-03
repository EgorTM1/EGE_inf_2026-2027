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



task_2() #yzxw
task_3()
task_5() # 27
#task_6() # 31
task_8() # 1260
task_9() # 15
task_10() # 510
