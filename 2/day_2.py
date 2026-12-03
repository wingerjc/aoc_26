
data = ""
with open("input_2.txt", "r") as f:
    data = f.readline().strip()

# use integer values for these for mod-ish rotation
colors = 'roygbv'
val_map = { l : n for n, l in enumerate(colors) }
# print(val_map)

# test value.
# data = "vvvvvv"

# Count distance of a single program.
def count_dist(data):
    dist = 0
    cur = 0 # 0 == 'r'
    for move in data:
        move_val = val_map[move]
        # find our distance.
        jump = move_val - cur
        if jump <= 0:
            jump += len(colors)
        # print(jump)
        dist += jump
        cur = move_val
    return dist

def make_furthest(data):
    # just count the letters we have
    counts = {}
    for move in data:
        if move not in counts:
            counts[move] = 1
        else:
            counts[move] += 1

    # reverse still starts with 'r' as first location.
    reverse_list = colors[0] + ''.join(reversed(colors[1:]))

    # use the counts to project out a string program.
    # just multiply counts in reverse.
    answer = []
    for l in reverse_list:
        if l in counts:
            answer += [l] * counts[l]
    return ''.join(answer)

# part 1
print(count_dist(data))

test = make_furthest('roygbvroygbvroygbv')
test_res = count_dist(test)
print(test, test_res)

# part 2
print(count_dist(make_furthest(data)))