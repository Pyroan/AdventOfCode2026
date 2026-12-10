with open("day2.txt") as f:
    prog = f.read().strip()
prog = sorted(prog, key=lambda x: 'rvbgyo'.find(x))
# print(prog)
i = 0
for c in prog:
    i += 1
    while 'roygbv'[i % 6] != c:
        i += 1
print(i)
