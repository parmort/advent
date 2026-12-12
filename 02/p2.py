from collections import Counter

i = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
        }

chars = 'roygbvroygbv'

def dist(cur: str, nxt: str) -> int:
    a = i[nxt] - i[cur]
    return a if a > 0 else a+6

def run(prog: str) -> int:
    moves = Counter(prog)
    del moves['\n']
    pos = 'r'
    ans = 6 * moves.pop(pos)

    while moves:
        candidates = chars[i[pos]+5:i[pos]:-1]
        for c in candidates:
            if moves.get(c):
                ans += dist(pos, c)
                pos = c
                break

        moves.subtract(pos)
        ans += 6 * moves.pop(pos)

    return ans
