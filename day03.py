from copy import deepcopy

def parse_input(file = 'day03.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day03example.txt')

def format_input(inp: list[str]):
    return [[c == '#' for c in line] for line in inp]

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
    if example and part == 2:
        print_map(inp)
    for y in range(len(inp)):
        for x in range(len(inp[y])):
            if not inp[y][x]:
                continue
            for dx in range(1, len(inp[y]) - x):
                x2 = x + dx
                if part == 1:
                    y2 = y + dx
                    if y2 >= len(inp):
                        break
                    squares += inp[y2][x] and inp[y][x2] and inp[y2][x2]
                else:
                    for dy in range(0, len(inp) - y):
                        y2 = y + dy
                        x3 = x2 - dy
                        y3 = y2 + dx
                        x4 = x3 - dx
                        y4 = y3 - dy
                        if any(v < 0 for v in (x2, y2, x3, y3, x4, y4)):
                            continue
                        try:
                            is_square = inp[y2][x2] and inp[y3][x3] and inp[y4][x4]
                            # if example and is_square:
                            #     print_map(inp, ((x, y), (x2, y2), (x3, y3), (x4, y4)))
                            squares += is_square
                        except IndexError:
                            pass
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
