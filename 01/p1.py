from collections import Counter
from typing import List

l, r = [], []

def run(lines: List[str]) -> int:
    ids = Counter(lines)
    a, b, c = ids.most_common(3)
    return int(a[0]) * int(b[0]) * int(c[0])
