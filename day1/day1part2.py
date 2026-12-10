from collections import Counter
with open("day1.txt") as f:
    counter = Counter([*map(int, f.readlines())])
a, b, c = counter.most_common()[-3:]
print(a[0]*b[0]*c[0])
