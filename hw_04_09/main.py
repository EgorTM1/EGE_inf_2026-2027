from turtle import *

def task_2():
    print('w x y z')

    for x in range(2):
        for y in range(2):
            for z in range(2):
                for w in range(2):
                    F = (not(y) or not((not x) or z)) or w

                    if not F:
                        print(w, x, y, z)


def task_5():
    for n in range(1, 1000):
        n2 = bin(n)[2:]

        n2 += str(n2.count('1') % 2) 
        n2 += str(n2.count('1') % 2) 

        r = int(n2, 2)

        if r > 85:
            print(n)
            break


def task_6():
    screensize(2500, 2500)
    left(90)
    tracer(0)

    k = 3

    pendown()

    for i in range(2):
        for j in range(2):
            forward(190 * k)
            right(120)

        right(120)

    right(150)
    forward(13 * k)
    right(90)
    forward(380 * k)
    right(90)
    forward(13 * k)

    right(30)
    forward(67 * k)

    penup()

    for x in range(0, 300):
        for y in range(-15, 300):
            goto(x * k, y * k)
            dot(2, 'red')

    done()

def task_9():
    with open('hw_04_09/9.txt', 'r') as file:
        cnt = 0

        for line in file:
            a, b, c = sorted(map(int, line.split()))

            if (a + b > c and a + c > b and b + c > a) and (a ** 2 + b ** 2 > c ** 2):
                cnt += 1

    print(cnt)

# task_2()
# task_5()
# task_6()
# task_9()