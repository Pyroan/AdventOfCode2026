from dataclasses import dataclass
from colorama import just_fix_windows_console, Fore, Style
just_fix_windows_console()


@dataclass
class Tree():
    x: int
    y: int


def print_highlighted_quad(grid, corners: list[Tree]):
    '''Visual Debugging blech'''
    s = [[c for c in l] for l in grid]
    for p in corners:
        s[p.y][p.x] = Fore.RED + s[p.y][p.x] + Fore.BLACK
    print(Fore.BLACK+'\n'.join(map(''.join, s))+'\n'+Style.RESET_ALL)


trees = []
with open('day3.txt') as f:
    forest = [*map(str.strip, f.readlines())]
for i in range(len(forest)):
    for j in range(len(forest[0])):
        if forest[i][j] == '#':
            trees += [Tree(j, i)]

forest_height, forest_width = len(forest), len(forest[0])
count = 0

for i, upper_left in enumerate(trees):
    for lower_right in trees[i:]:
        # make sure this is actually a candidate for LR corner
        if lower_right.x < upper_left.x or lower_right.y <= upper_left.y:
            continue
        y_del = lower_right.y-upper_left.y
        x_del = lower_right.x-upper_left.x
        if (x_del + y_del) % 2:
            # this would make the other corners fall outside the gridlines
            continue
        a = (y_del+x_del)//2
        b = (y_del-x_del)//2
        upper_right = Tree(upper_left.x+a, upper_left.y+b)
        lower_left = Tree(lower_right.x-a, lower_right.y-b)
        if not (0 <= lower_left.x < forest_height and 0 <= lower_left.y < forest_width) or not (0 <= upper_right.x < forest_height and 0 <= upper_right.y < forest_width):
            # avoiding OOB
            continue
        if forest[lower_left.y][lower_left.x] == '#' and forest[upper_right.y][upper_right.x] == '#':
            count += 1
            # print(
            #     f"Quad {count}: {upper_left}, {upper_right}, {lower_right}, {lower_left}")
            # print_highlighted_quad(forest,
            #                        [upper_left, upper_right, lower_left, lower_right])


print(count)
