alf = '0123456789abcdefg'
a = '7x589y'.lower()
b = 'EExy9AC'.lower()
for x in alf:
    if all((int(a.replace('x', x).replace('y', y), 17) + int(b.replace('x', x).replace('y', y), 17)) % 13 == 0 for y in alf):
        print((int(a.replace('x', x).replace('y', '3'), 17) + int(b.replace('x', x).replace('y', '3'), 17)) // 13)
        break