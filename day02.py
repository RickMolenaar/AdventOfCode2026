from copy import deepcopy

def parse_input(file = 'day02.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day02example.txt')

def format_input(inp: list[str]):
    return inp

def solve(inp, part, example):
    if part == 2:
        inp[0] = ''.join(sorted(inp[0], key = lambda c: 'rvbgyo'.index(c)))
        if example:
            print(inp[0])
    index = 'roygbv'
    dist = 0
    for c in inp[0]:
        dist += (index.index(c) - 1 - dist) % 6 + 1
    return dist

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
