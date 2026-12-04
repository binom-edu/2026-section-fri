s = input()
if any(s.count(i) > 1 for i in '0123456789'):
    print('YES')
else:
    print('NO')