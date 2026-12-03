
data = []
with open('input_3.txt') as f:
    for line in f.readlines():
        data.append(line.strip())

# test data -> 5
# data = [
#     "#.#.#",
#     ".....",
#     "#.#.#",
#     ".....",
#     "#.#.#",
# ]

# test rotation data -> 5
# data = [
#     "#.###",
#     ".##.#",
#     "##.##",
#     ".#.#.",
#     ".##.#",
# ]

# test rotation data -> 6
# data = [
# "..#....",
# "....#..",
# ".#....#",
# "...#...",
# "#....#.",
# "..#....",
# "....#..",
# ]


# test rotation data -> 196
# data = [
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
#     "#######",
# ]

squares = {}
count = 0

def find_squares_for(r1, c1, sq):
    """
    Only find plumb squares.
    This assumes we are looking at the bottom-right corner since we should have processed all other corners by then.
    find candidate bottom-left corners and project to the coords of the last 2 corners.
    """
    total = 0
    for c in filter(lambda x: x < c1, sq[r1]):
        dist = c1 - c
        r = r1 - dist
        if r >= 0 and c in squares[r] and c1 in squares[r]:
            total += 1
    return total

def has_tree(r, c, sq):
    """
    convenience for verifying a tree exists at a given point.
    """
    return r in sq and c in sq[r]

def find_rotated_squares_for(r1, c1, sq):
    """
    Find all squares, including rotated squares.
    This assumes we are looking at the bottom-right corner since we should have processed all other corners by then.
    That's true even of rotated squares, once rotated to 90deg the bottom-right becomes bottom-left.
    So, clockwise candidate corners have to be row <= r and col < c.
    Once we find a candidate, we can project the other two corners to check.
    """
    total = 0
    for r2 in filter(lambda x: x <= r1, sq):
        for c2 in filter(lambda x: x < c1, sq[r2]):
            dx = c1 - c2
            dy = r1 - r2
            if has_tree(r2-dx, c2+dy, sq) and has_tree(r1-dx, c1+dy, sq):
                # print(f"({r1},{c1}), ({r2},{c2}), ({r2-dx}, {c2+dy}), ({r1-dx}, {c1+dy})")
                total += 1
    return total


# We process the array once, marking any trees we find in amore compact map.
# checking only depends on the trees already processed.
for r, row in enumerate(data):
    for c, col in enumerate(row):
        if col == '#':
            # populate row if we haven't seen a tree there yet.
            if r not in squares:
                squares[r] = {}
            squares[r][c] = True
            # part 1, orthogonal squares
            # count += find_squares_for(r, c, squares)
            # part 2, rotated squares
            count += find_rotated_squares_for(r, c, squares)

            #  Rectangles, not squares.
            # r_candidates = [r for r in squares if r < r_num and c_num in squares[r]]
            # c_candiates = [c for c in squares[r_num] if c < c_num]
            # for y in r_candidates:
            #     for x in c_candiates:
            #         if squares[y][x] and :
            #             count += 1

print(count)