

data = []
with open("./input_4.txt") as f:
    data += [l.strip() for l in f.readlines()]

# test data
# data = [
#     "rgbrgbrgbr",
#     "?rv",
#     "o??v???y",
#     "??bg?v??",
#     "??b?????",
#     "???",
# ]

# data = [
#     "b???bgb?",
#     "y??"
# ]

# Debugging my brain.
class RunResult(object):
    def __init__(self, grid, row):
        self.grid = grid
        self.row = row

    def __lt__(self, other):
        return len(self.grid) > len(other.grid)

    def __le__(self, other):
        return len(self.grid) >= len(other.grid)

    def __str__(self):
        return f"{len(self.grid)} {''.join(self.grid)} {self.row}"

foo = []

placeholder = '?'
def collapse(s, length):
    """
    Attempt to repeatedly overlay the characters of the string along the shorter grid.
    When we get to a conflict return false.
    If all characters can be applied to the grid, return true.
    """
    grid = [placeholder] * length
    for i, ch in enumerate(s):
        grid_pos = i % length
        if grid[grid_pos] != placeholder and ch != placeholder and grid[grid_pos] != ch:
            return False
        if ch != placeholder:
            grid[grid_pos] = ch
    foo.append(RunResult(grid, s))
    return True

def count_min_instructions(s):
    # offset range to start at 1 and end on len
    for i in range(1, len(s)+1):
        if collapse(s, i):
            # print(f"{i} {s}")
            return i
    return 0 # to appease the compiler. We should always return true at len.

# part 1
total = 0
for row in data:
    total += count_min_instructions(row)

# foo = sorted(foo)
# for row in foo:
#     print(row)

print(total)

# part 2

# example data
# data = [
#     "rro??",
#     "?g",
#     "?g???",
#     "??r?????",
#     "??g?",
#     "??",
#     "yy?v?o",
#     "???v",
#     "b?g??",
#     "?y??v?or",
#     "????r?o",
#     "??",
#     "?????",
#     "?r??v?r",
# ]

print(count_min_instructions(''.join(data)))