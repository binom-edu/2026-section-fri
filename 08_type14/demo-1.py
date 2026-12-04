# print((int('27398876', 22) + int('26351', 22) + int('71135', 22)) // 21)
a = '27x98876'
b = '26x51'
c = '711x5'

alf = '0123456789abcdefghijklmnopqrstuvwxyz'[:22]
for x in alf:
    ai = a.replace('x', x)
    bi = b.replace('x', x)
    ci = c.replace('x', x)
    res = int(ai, 22) + int(bi, 22) + int(ci, 22)
    if res % 21 == 0:
        print(res // 21)
        break