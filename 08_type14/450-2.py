alf = '0123456789abcdefg'
a = '7x5893'.lower()
b = 'EEx39AC'.lower()
for x in alf:
    res = int(a.replace('x', x), 17) + int(b.replace('x', x), 17)
    if res % 13 == 0:
        print(res // 13)