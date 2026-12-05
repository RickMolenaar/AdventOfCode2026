from copy import deepcopy

def parse_input(file = 'day05.txt'):
    with open(file) as f:
        s = map(lambda l: l.rstrip(), f.readlines())
    return list(s)

def parse_example():
    return parse_input('day05example.txt')

def format_input(inp: list[str]):
    keys = [s.strip('[]') for s in inp[0].split(' ')]
    funcs = []
    for key in keys:
        if key[0] == '*':
            funcs.append(mult(int(key[1:])))
        elif key[0] == '/':
            funcs.append(div(int(key[1:])))
        elif '->' in key:
            funcs.append(repl(key[0], key[3]))
        elif key == 'oct':
            funcs.append(octal())
        elif key == 'bksp':
            funcs.append(bksp())
        else:
            funcs.append(append(int(key)))
    return funcs

def bksp():
    return lambda current: int(str(current)[:-1]) if current >= 10 else 0

def append(v):
    return lambda current: int(str(current) + str(v))

def mult(v):
    return lambda current: current * v

def div(v):
    return lambda current: current // v

def repl(v1, v2):
    return lambda current: int(str(current).replace(v1, v2))

def octal():
    return lambda current: int(oct(current)[2:])

def solve(funcs, part, example):
    reachable = set()
    reachable.add(0)
    if part == 1:
        for key1 in funcs:
            reachable.add(key1(0))
            for key2 in funcs:
                reachable.add(key2(key1(0)))
                for key3 in funcs:
                    reachable.add(key3(key2(key1(0))))
    else:
        while True:
            new_reachable = set()
            for key in funcs:
                for current in reachable:
                    v = key(current)
                    if v < 10000:
                        new_reachable.add(v)
            if not new_reachable.difference(reachable):
                break
            reachable.update(new_reachable)
    return sum(reachable)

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
