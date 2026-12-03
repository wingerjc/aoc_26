

data = {}
# Get a count map of all items in the list.
with open("input_1.txt", "r") as f:
    for line in f.readlines():
        x = int(line)
        if x not in data:
            data[x] = 1
        else:
            data[x] += 1

# Simple class to act as a fancy tuple.
class CountItems(object):
    def __init__(self, num, count):
        self.num = num
        self.count = count
    def __str__(self):
        return f"({self.num}: {self.count})"

# Find the top/bottom 3
top = [None, None, None]
for k in data:
    new_item = CountItems(k, data[k])
    for n in range(len(top)):
        if top[n] is None:
            top[n] = new_item
            break
        # '<' is for part1, find the top 3
        if top[n].count < new_item.count:
        # '>' is for part2, find the bottom 3
        # if top[n].count > new_item.count:
            tmp = top[n]
            top[n] = new_item
            new_item = tmp

for i in top:
    print(i)

# Multiply out for the product.
v = 1
for item in top:
    if item is not None:
        v = v * item.num

print(v)