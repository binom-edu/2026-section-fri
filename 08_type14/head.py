# найти минимальное x и для него минимальное y, при которых число a делится на 12 в 13-й системе счисления
a = '12x3y4'
alf = '0123456789abc'
for x in alf:
    for y in alf:
        ai = a.replace('x', x).replace('y', y)
        if int(ai, 13) % 12:
            print(x, y)