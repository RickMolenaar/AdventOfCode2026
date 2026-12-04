from copy import deepcopy

def parse_input(file = 'day03.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day03example.txt')

def format_input(inp: list[str]):
    trees = set()
    for y, line in enumerate(inp):
        for x, c in enumerate(line):
            if c == '#':
                trees.add((x, y))
    return [[c == '#' for c in line] for line in inp], trees

def print_map(inp, highlights = None):
    if highlights is None:
        highlights = []
    for y, line in enumerate(inp):
        s = ''
        for x, c in enumerate(line):
            if (x, y) in highlights:
                s += 'S'
            else:
                s += '#' if c else '.'
        print(s)
    print()

def solve(inp, part, example):
    squares = 0
    tree_map, trees = inp
    for (x, y) in sorted(trees.copy(), key = lambda t: t[::-1]):
        if part == 1:
            for dx in range(1, len(tree_map[y]) - x):
                x2 = x + dx
                y2 = y + dx
                if y2 >= len(tree_map):
                    break
                squares += (x, y2) in trees and (x2, y) in trees and (x2, y2) in trees
        else:
            for (x2, y2) in trees:
                if (x, y) == (x2, y2) or x2 <= x or y2 < y:
                    continue
                dx, dy = x2 - x, y2 - y
                y2 = y + dy
                x3 = x2 - dy
                y3 = y2 + dx
                x4 = x3 - dx
                y4 = y3 - dy
                squares += (x2, y2) in trees and (x3, y3) in trees and (x4, y4) in trees
            trees.remove((x, y))
    return squares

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
