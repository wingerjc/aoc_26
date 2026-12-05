
data = '[oct] [1->9] [9] [/3] [0->5] [*9] [bksp] [*7] [4]'

class Command(object):
    def __init__(self, text):
        """
        Parse an incoming command into the operation and operands.
        """
        self.text = text
        command = text[1:-1]
        if command == 'oct':
            self.command = 'oct'
        elif command == 'bksp':
            self.command = 'bksp'
        elif '->' in command:
            self.command = 'swap'
            operands = command.split('->')
            self.operand_a = int(operands[0])
            self.operand_b = int(operands[1])
        elif command[0] == '*':
            self.command = 'mult'
            self.operand_a = int(command[1:])
        elif command[0] == '/':
            self.command = 'div'
            self.operand_a = int(command[1:])
        else:
            self.command = 'append'
            self.operand_a = int(command)

    def op(self, data):
        """
        Execute this command based on the operation it has.
        Return the current data if the result would exceed the 4 digit limit.
        """
        next = 0
        limit = 1e4
        match self.command:
            case 'append':
                next = data * 10 + self.operand_a
            case 'div':
                next = data // self.operand_a
            case 'mult':
                next = data * self.operand_a
            case 'bksp':
                next = data // 10
            case 'oct':
                places = 1
                result = 0
                cur = data
                while cur > 0:
                    result += places * (cur % 8)
                    cur //= 8
                    places *= 10
                next = result
            case 'swap':
                tmp = str(data)
                next = int(tmp.replace(str(self.operand_a),str(self.operand_b)))
        return next if next < limit else data

    def __str__(self):
        return self.text

def count_reachable(data, command_count = 3):
    """
    Count all numbers reachable from 0 given the string containing all the possible commands.
    if command_count is less than 0 find all reachable numbers, otherwise find reachable numbers with up to
    command_count commands.
    """
    commands = [Command(i) for i in data.split(' ')]
    reachable = {0: []}
    to_process = [ (0,[]) ]
    # Basic little graph traversal starting at 0 with the commands as paths.
    while len(to_process) > 0:
        current_num, current_path = to_process.pop(0)
        if 0 <= command_count <= len(current_path):
            continue
        for command in commands:
            next_num = command.op(current_num)
            if next_num in reachable or next_num == current_num:
                continue
            next_path = current_path + [command.text]
            reachable[next_num] = next_path
            to_process.append((next_num, next_path))
    return reachable

# test data
# data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

reachable = count_reachable(data, -1)
# for i in reachable:
#     print(f"{i}  ---- {reachable[i]}")
# print(reachable)
print(sum([i for i in reachable]))
