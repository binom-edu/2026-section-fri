cnt = bin(192).count('1') + bin(168).count('1') + bin(32).count('1') + bin(160).count('1')
ans = 0
for i in range(2**4):
    if cnt + bin(i).count('1') < 11:
        ans += 1
print(ans)