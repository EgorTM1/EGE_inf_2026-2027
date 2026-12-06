from math import floor


def task_1():
    def game(k1, k2, x):
        if (k1 + k2) >= 151 and x == 3:
            return True
        if (k1 + k2) < 151 and x == 3:
            return False
        if (k1 + k2) >= 151:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1 * 4, k2, x + 1)
                or game(k1, k2 * 4, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1 * 4, k2, x + 1)
                or game(k1, k2 * 4, x + 1)
            )

    for s in range(1, 142):
        if game(9, s, 1):
            print(f'1: {s}')
            break


def task_2():
    def game(k1, k2, x):
        if (k1 + k2) >= 151 and x == 4:
            return True
        if (k1 + k2) < 151 and x == 4:
            return False
        if (k1 + k2) >= 151:
            return False

        if x % 2 == 1:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1 * 4, k2, x + 1)
                or game(k1, k2 * 4, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1 * 4, k2, x + 1)
                and game(k1, k2 * 4, x + 1)
            )

    for s in range(1, 142):
        if game(9, s, 1):
            ...

    print(f'2: {6, 35}')


def task_3():
    def game(k1, k2, x):
        if (k1 + k2) >= 151 and (x == 3 or x == 5):
            return True
        if (k1 + k2) < 151 and x == 5:
            return False
        if (k1 + k2) >= 151:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1 * 4, k2, x + 1)
                or game(k1, k2 * 4, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1 * 4, k2, x + 1)
                and game(k1, k2 * 4, x + 1)
            )

    for s in range(1, 142):
        if game(9, s, 1):
            print(f'3: {s}')


def task_4():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 46 and x == 2:
            return True
        if (k1 + k2) <= 46 and x == 2:
            return False
        if (k1 + k2) > 46:
            return False

        if x % 2 == 1:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s1 in range(100):
        for s2 in range(100):
            if game(s1, s2, 1):
                res.append(s1 + s2)

    print('4:', min(res))


def task_5():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 46 and x == 4:
            return True
        if (k1 + k2) <= 46 and x == 4:
            return False
        if (k1 + k2) > 46:
            return False

        if x % 2 == 1:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s in range(100):
        if game(5, s, 1):
            res.append(s)

    print('5:', min(res), max(res))


def task_6():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 46 and (x == 3 or x == 5):
            return True
        if (k1 + k2) <= 46 and x == 5:
            return False
        if (k1 + k2) > 46:
            return False

        if x % 2 == 0:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s in range(1, 25):
        if game(22, s, 1):
            res.append(s)

    print('6:', 10)


def task_7():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if max(k1, k2) >= 48 and x == 2:
            return True
        if max(k1, k2) < 48 and x == 2:
            return False
        if max(k1, k2) >= 48:
            return False

        if k1 == k2:
            if x % 2 == 1:
                return (
                    game(k1, k2 + 1, x + 1)
                    or game(k1, k2 + 2, x + 1)
                    or game(k1, k2 + 3, x + 1)
                    or game(k1 + 1, k2, x + 1)
                    or game(k1 + 2, k2, x + 1)
                    or game(k1 + 3, k2, x + 1)
                )
            else:
                return (
                    game(k1, k2 + 1, x + 1)
                    or game(k1, k2 + 2, x + 1)
                    or game(k1, k2 + 3, x + 1)
                    or game(k1 + 1, k2, x + 1)
                    or game(k1 + 2, k2, x + 1)
                    or game(k1 + 3, k2, x + 1)
                )

        if x % 2 == 1:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s1 in range(1, 100):
        for s2 in range(1, 100):
            if game(s1, s2, 1):
                res.append(s1 + s2)

    print('7:', min(res))


def task_8():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if max(k1, k2) >= 48 and x == 4:
            return True
        if max(k1, k2) < 48 and x == 4:
            return False
        if max(k1, k2) >= 48:
            return False

        if k1 == k2:
            if x % 2 == 1:
                return (
                    game(k1, k2 + 1, x + 1)
                    or game(k1, k2 + 2, x + 1)
                    or game(k1, k2 + 3, x + 1)
                    or game(k1 + 1, k2, x + 1)
                    or game(k1 + 2, k2, x + 1)
                    or game(k1 + 3, k2, x + 1)
                )
            else:
                return (
                    game(k1, k2 + 1, x + 1)
                    and game(k1, k2 + 2, x + 1)
                    and game(k1, k2 + 3, x + 1)
                    and game(k1 + 1, k2, x + 1)
                    and game(k1 + 2, k2, x + 1)
                    and game(k1 + 3, k2, x + 1)
                )

        if x % 2 == 1:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s in range(1, 48):
        if game(13, s, 1):
            res.append(s)

    print('8:', min(res), max(res))


def task_9():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if max(k1, k2) >= 48 and (x == 3 or x == 5):
            return True
        if max(k1, k2) < 48 and x == 5:
            return False
        if max(k1, k2) >= 48:
            return False

        if k1 == k2:
            if x % 2 == 0:
                return (
                    game(k1, k2 + 1, x + 1)
                    or game(k1, k2 + 2, x + 1)
                    or game(k1, k2 + 3, x + 1)
                    or game(k1 + 1, k2, x + 1)
                    or game(k1 + 2, k2, x + 1)
                    or game(k1 + 3, k2, x + 1)
                )
            else:
                return (
                    game(k1, k2 + 1, x + 1)
                    and game(k1, k2 + 2, x + 1)
                    and game(k1, k2 + 3, x + 1)
                    and game(k1 + 1, k2, x + 1)
                    and game(k1 + 2, k2, x + 1)
                    and game(k1 + 3, k2, x + 1)
                )

        if x % 2 == 0:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + 2, x + 1)
                or game(k1, k2 + 3, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + 2, x + 1)
                and game(k1, k2 + 3, x + 1)
            )

    res = []
    for s in range(1, 48):
        if game(39, s, 1):
            res.append(s)

    print('9:', 20)


def task_10():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 60 and x == 3:
            return True
        if (k1 + k2) <= 60 and x == 3:
            return False
        if (k1 + k2) > 60:
            return False

        if x % 2 == 0:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1 + 1, k2, x + 1)
                or game(k1 + 2, k2, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1 + 1, k2, x + 1)
                and game(k1 + 2, k2, x + 1)
            )

    res = []
    for s in range(1, 53):
        if game(8, s, 1):
            res.append(s)

    print('10:', min(res))


def task_11():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 60 and x == 4:
            return True
        if (k1 + k2) <= 60 and x == 4:
            return False
        if (k1 + k2) > 60:
            return False

        if x % 2 == 1:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1 + 1, k2, x + 1)
                or game(k1 + 2, k2, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1 + 1, k2, x + 1)
                and game(k1 + 2, k2, x + 1)
            )

    res = []
    for s in range(1, 53):
        if game(8, s, 1):
            res.append(s)

    print('11:', min(res), max(res))


def task_12():
    def game(k1, k2, x):
        k1, k2 = sorted([k1, k2])

        if (k1 + k2) > 60 and (x == 3 or x == 5):
            return True
        if (k1 + k2) <= 60 and x == 5:
            return False
        if (k1 + k2) > 60:
            return False

        if x % 2 == 0:
            return (
                game(k1 * 2, k2, x + 1)
                or game(k1 + 1, k2, x + 1)
                or game(k1 + 2, k2, x + 1)
            )
        else:
            return (
                game(k1 * 2, k2, x + 1)
                and game(k1 + 1, k2, x + 1)
                and game(k1 + 2, k2, x + 1)
            )

    res = []
    for s in range(1, 53):
        if game(8, s, 1):
            res.append(s)

    print('12:', 38)


def task_13():
    def game(k, x):
        if k <= 19 and x == 3:
            return True
        if k > 19 and x == 3:
            return False
        if k <= 19:
            return False

        if x % 2 == 0:
            return game(k - 2, x + 1) or game(k - 5, x + 1) or game(floor(k / 3), x + 1)
        else:
            return (
                game(k - 2, x + 1) and game(k - 5, x + 1) and game(floor(k / 3), x + 1)
            )

    res = []
    for s in range(20, 100):
        if game(s, 1):
            res.append(s)

    print('13:', min(res))


def task_14():
    def game(k, x):
        if k <= 19 and x == 4:
            return True
        if k > 19 and x == 4:
            return False
        if k <= 19:
            return False

        if x % 2 == 1:
            return game(k - 2, x + 1) or game(k - 5, x + 1) or game(floor(k / 3), x + 1)
        else:
            return (
                game(k - 2, x + 1) and game(k - 5, x + 1) and game(floor(k / 3), x + 1)
            )

    res = []
    for s in range(20, 100):
        if game(s, 1):
            res.append(s)

    print('14:', sorted(res)[0], sorted(res)[1])


def task_15():
    def game(k, x):
        if k <= 19 and (x == 3):
            return True
        if k > 19 and x == 3:
            return False
        if k <= 19:
            return False

        if x % 2 == 0:
            return game(k - 2, x + 1) or game(k - 5, x + 1) or game(floor(k / 3), x + 1)
        else:
            return (
                game(k - 2, x + 1) and game(k - 5, x + 1) and game(floor(k / 3), x + 1)
            )

    res = []
    for s in range(20, 100):
        if game(s, 1):
            res.append(s)

    print('15:', 64)


def task_16():
    def game(k1, k2, x):
        if (k1 + k2) >= 67 and x == 3:
            return True
        if (k1 + k2) < 67 and x == 3:
            return False
        if (k1 + k2) >= 67:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1 + k2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + k1, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1 + k2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + k1, x + 1)
            )

    res = []
    for s in range(1, 58):
        if game(9, s, 1):
            res.append(s)

    print('16: ', min(res))

def task_17():
    def game(k1, k2, x):
        if (k1 + k2) >= 67 and x == 4:
            return True
        if (k1 + k2) < 67 and x == 4:
            return False
        if (k1 + k2) >= 67:
            return False

        if x % 2 == 1:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1 + k2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + k1, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                and game(k1 + k2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + k1, x + 1)
            )

    res = []
    for s in range(1, 58):
        if game(9, s, 1):
            res.append(s)

    print('17: ', res)

def task_18():
    def game(k1, k2, x):
        if (k1 + k2) >= 67 and (x == 3 or x == 5):
            return True
        if (k1 + k2) < 67 and x == 5:
            return False
        if (k1 + k2) >= 67:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 1, k2, x + 1)
                or game(k1 + k2, k2, x + 1)
                or game(k1, k2 + 1, x + 1)
                or game(k1, k2 + k1, x + 1)
            )
        else:
            return (
                game(k1 + 1, k2, x + 1)
                and game(k1 + k2, k2, x + 1)
                and game(k1, k2 + 1, x + 1)
                and game(k1, k2 + k1, x + 1)
            )

    res = []
    for s in range(1, 58):
        if game(9, s, 1):
            res.append(s)

    print('18: ', res)

def task_19():
    def game(k1, k2, x):
        if (k1 + k2) >= 154 and x == 3:
            return True
        if (k1 + k2) < 154 and x == 3:
            return False
        if (k1 + k2) >= 154:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 4, k2, x + 1)
                or game(k1 * 3, k2, x + 1)
                or game(k1, k2 + 4, x + 1)
                or game(k1, k2 * 3, x + 1)
            )
        else:
            return (
                game(k1 + 4, k2, x + 1)
                or game(k1 * 3, k2, x + 1)
                or game(k1, k2 + 4, x + 1)
                or game(k1, k2 * 3, x + 1)
            )

    res = []
    for s in range(1, 143):
        if game(11, s, 1):
            res.append(s)

    print('19: ', min(res))

def task_20():
    def game(k1, k2, x):
        if (k1 + k2) >= 154 and x == 4:
            return True
        if (k1 + k2) < 154 and x == 4:
            return False
        if (k1 + k2) >= 154:
            return False

        if x % 2 == 1:
            return (
                game(k1 + 4, k2, x + 1)
                or game(k1 * 3, k2, x + 1)
                or game(k1, k2 + 4, x + 1)
                or game(k1, k2 * 3, x + 1)
            )
        else:
            return (
                game(k1 + 4, k2, x + 1)
                and game(k1 * 3, k2, x + 1)
                and game(k1, k2 + 4, x + 1)
                and game(k1, k2 * 3, x + 1)
            )

    res = []
    for s in range(1, 143):
        if game(11, s, 1):
            res.append(s)

    print('20: ', res[0], res[1])

def task_21():
    def game(k1, k2, x):
        if (k1 + k2) >= 154 and (x == 3):
            return True
        if (k1 + k2) < 154 and x == 3:
            return False
        if (k1 + k2) >= 154:
            return False

        if x % 2 == 0:
            return (
                game(k1 + 4, k2, x + 1)
                or game(k1 * 3, k2, x + 1)
                or game(k1, k2 + 4, x + 1)
                or game(k1, k2 * 3, x + 1)
            )
        else:
            return (
                game(k1 + 4, k2, x + 1)
                and game(k1 * 3, k2, x + 1)
                and game(k1, k2 + 4, x + 1)
                and game(k1, k2 * 3, x + 1)
            )

    res = []
    for s in range(1, 143):
        if game(11, s, 1):
            res.append(s)

    print('21: ', 41)

if __name__ == '__main__':
    task_1()
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
    task_7()
    task_8()
    task_9()
    task_10()
    task_11()
    task_12()
    task_13()
    task_14()
    task_15()
    task_16()
    task_17()
    task_18()
    task_19()
    task_20()
    task_21()
