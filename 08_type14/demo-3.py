def zeros(n):
    ans = 0
    while n:
        if n % 7 == 0:
            ans += 1
        n //= 7
    return ans

for x in range(1, 2031):
    if zeros(7**170 + 7**100 - x) == 71:
        print(x)