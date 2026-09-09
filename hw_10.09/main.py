from turtle import *


def to_3(x):
    s = ''

    while x > 0:
        s += str(x % 3)
        x //= 3

    return s[::-1]


def task_2():
    print('x y z w')

    for x in range(2):
        for y in range(2):
            for z in range(2):
                for w in range(2):
                    F = (x or not y) and not (y == z) and not (w)

                    if F:
                        print(x, y, z, w)


def task_5():
    for n in range(1, 1000):
        n3 = to_3(n)

        if n % 3 == 0:
            n3 += n3[-2:]
        else:
            n3 += to_3((n3.count('1') + (n3.count('2') * 2)) * 3)

        r = int(n3, 3)

        if 800 <= r <= 1000:
            print(n, r)


def task_6():
    screensize(2000, 2000)
    left(90)
    speed(1000)

    k = 100

    pendown()

    begin_fill()
    for i in range(4):
        forward(6 * k)
        right(90)
        forward(6 * k)
        left(90)
        forward(6 * k)
        right(90)
    end_fill()

    canvas = getcanvas()

    cnt = 0
    for x in range(-200, 200):
        for y in range(-200, 200):
            if canvas.find_overlapping(x * k, y * k, x * k, y * k) == (5,):
                cnt += 1

    print(cnt)
    # done()


def task_8():
    from itertools import product

    alph = '012345678'

    cnt = 0
    for i in product(alph, repeat=7):
        if (
            i[0] != '0'
            and i.count('6') == 1
            and (i.count('1') + i.count('3') + i.count('5') + i.count('7') == 2)
        ):
            cnt += 1

    print(cnt)


def task_9():
    with open('9.txt', 'r') as file:
        cnt = 0

        for line in file:
            nums = sorted(map(int, line.split()))

            if len(nums) == len(set(nums)):
                if ((nums[0] + nums[-1]) / 2) > (sum(nums[1:-1]) / 4):
                    cnt += 1

        print(cnt)


if __name__ == '__main__':
    task_2()
    task_5()
    task_6()
    task_8()
    task_9()
