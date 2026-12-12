from typing import List
from collections import Counter

def run(lines: List[str]) -> int:
    ids = Counter(lines)

    a, b, c = [int(x[0]) for x in ids.most_common()[:-4:-1]]
    return a * b * c
