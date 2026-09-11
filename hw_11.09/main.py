from itertools import product, permutations


def task_1():
    alph = 'ВИШНЯ'
    cnt = 0

    for i in product(alph, repeat=6):
        if i[0] != 'Ш' and i.count('В') <= 1 and i[-1] != 'Я' and i[-1] != 'И':
            cnt += 1

    print(cnt)


def task_2():
    alph = sorted('СТРОКА')
    cnt = 0

    for i in product(alph, repeat=5):
        cnt += 1

        if cnt % 2 == 0:
            if i[0] not in ['А', 'С', 'Т'] and i.count('О') == 2:
                print(cnt)
                break


def task_3():
    alph = sorted('ГРАНИТ')
    res = []
    cnt = 0

    for i in product(alph, repeat=6):
        cnt += 1

        if cnt % 2 == 0:
            if i[0] not in ['Р', 'Т'] and i.count('Т') == 1:
                res.append(cnt)

    print(res[-1])


def task_4():
    alph = sorted('ЯНВАРЬ')
    res = []
    cnt = 0

    for i in product(alph, repeat=5):
        wd = ''.join(i)

        cnt += 1

        if i[0] != 'Я' and i.count('Ь') <= 1 and wd.count('ЯЯ') == 0:
            res.append(cnt)

    print(res[-1])


def task_5():
    alph = sorted('АЛГОРИТМ')
    cnt = 0
    k = 0

    for i in product(alph, repeat=5):
        wd = ''.join(i)
        cnt += 1

        if i[0] != 'Л' and i.count('И') >= 2:
            if cnt % 2 == 0:
                k += 1

    print(k)


def task_6():
    alph = sorted('СТРЕЛА')
    cnt = 0
    k = 0

    for i in product(alph, repeat=5):
        wd = ''.join(i)
        cnt += 1

        if i[0] not in ['А', 'С', 'Т'] and i.count('Е') == 2 and wd.count('ЕЕ') == 0:
            if cnt % 2 != 0:
                k += 1

    print(k)


def task_7():
    alph = '1234567890'
    cnt = 0

    for i in permutations(alph, r=4):
        i = ''.join(i)

        if i[0] != '0':
            for j in '13579':
                i = i.replace(j, '@')

            for x in '02468':
                i = i.replace(x, '#')

            if i.count('@@') == 0 and i.count('##') == 0:
                cnt += 1

    print(cnt)

def task_8():
    alph = '1 2 3 4 5 6 7 8 9 0 10 11'.split(' ')
    cnt = 0

    for i in product(alph, repeat=5):
        k = 0

        if i[0] != '0' and i.count('7') == 1:
            for j in i:
                if int(j) > 8:
                    k += 1
            if k <= 3:
                cnt += 1

    print(cnt)    

def task_9():
    alph = '1 2 3 4 5 6 7 8 0'.split(' ')
    cnt = 0

    for i in product(alph, repeat=6):
        if i[0] != '0' and i[0] not in '13579' and i[-1] not in '12' and i.count('8') >= 2:
            cnt += 1

    print(cnt)

def task_10():
    alph = '1 2 3 4 5 6 7 0'.split(' ')
    cnt = 0

    for i in product(alph, repeat=5):
        i = ''.join(i)

        if i[0] != '0' and i.count('6') == 1:
            for j in '13579':
                i = i.replace(j, '@')
            if i.count('@6') == 0 and i.count('6@') == 0:
                cnt += 1

    print(cnt)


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
