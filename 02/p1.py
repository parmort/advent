# r o y g b v
# 3697
i = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
        }

def run(prog: str) -> int:
    last = 'r'
    d = 0

    for c in prog:
        if c == '\n': continue

        delta = i[c] - i[last]

        if delta < 1:
            delta += 6

        d += delta
        last = c

    return d
