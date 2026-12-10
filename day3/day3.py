# using imports? are you mad?
from dataclasses import dataclass


@dataclass
class Tree():
    '''this is literally soo embarrassing.'''
    x: int
    y: int


trees = []
with open('day3.txt') as f:
    forest = [*map(str.strip, f.readlines())]
for i in range(len(forest)):
    for j in range(len(forest[0])):
        if forest[i][j] == '#':
            trees += [Tree(j, i)]

# print(len(forest), len(forest[0]))
# print(*trees, sep='\n')
# this concludes the prepro section of the seminar.

count = 0

for i, upper_left in enumerate(trees):
    for lower_right in trees[i:]:
        # make sure this is actually a candidate for LR corner
        if lower_right.x <= upper_left.x or lower_right.y <= upper_left.y:
            continue
        # make sure it's actualy a SQUARE
        if lower_right.x - upper_left.x != lower_right.y - upper_left.y:
            continue
        # see if the opposing corners contain trees aka the slow part
        # or it would be, if i didn't already have the grid to work with.
        lower_left = Tree(upper_left.x, lower_right.y)
        upper_right = Tree(lower_right.x, upper_left.y)
        if forest[lower_left.y][lower_left.x] == '#' and forest[upper_right.y][upper_right.x] == '#':
            count += 1

print(count)
