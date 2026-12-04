from copy import deepcopy

def parse_input(file = 'day04.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day04example.txt')

def format_input(inp: list[str]):
    return inp

def solve(inp, part, example):
    total = 0
    if part == 2:
        inp = [''.join(inp)]
    for line in inp:
        for instruction_length in range(1, len(line) + 1):
            for offset in range(instruction_length):
                chars = set(line[offset::instruction_length])
                chars.discard('?')
                if not len(chars) <= 1:
                    break
            else:
                total += instruction_length
                break
    return total

def main():
    example_input = format_input(parse_example())
    actual_input = format_input(parse_input())
    for part in (1, 2):
        for example in (True, False):
            inp = deepcopy(example_input if example else actual_input)
            try:
                yield solve(inp, part, example)
            except KeyboardInterrupt:
                raise
            except Exception as e:
                yield e
