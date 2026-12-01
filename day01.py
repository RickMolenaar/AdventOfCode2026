from collections import defaultdict
from copy import deepcopy

def parse_input(file = 'day01.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day01example.txt')

def format_input(inp: list[str]):
    return [int(line) for line in inp]

def solve(inp, part, example):
    ids = defaultdict(int)
    for line in inp:
        ids[line] += 1

    sorted_ids = sorted(ids, key = lambda k: ids[k], reverse=True)
    needed = sorted_ids[:3] if part == 1 else sorted_ids[-3:]
    return needed[0] * needed[1] * needed[2]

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
