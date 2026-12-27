from collections import Counter

def subset_sum(digits, target):
    bits = 1
    mask = (1 << (target + 1)) - 1
    for d in digits:
        bits = (bits | (bits << d)) & mask
    return (bits >> target) & 1 == 1

def partial_sum_type_ok(n):
    digs = [int(c) for c in str(5**n)]
    assert digs[-1] == 5
    rest = digs[:-1]
    cnt = Counter(rest)
    for a in range(1, 10):
        if cnt[a] >= 2:
            rem = rest.copy()
            rem.remove(a)
            rem.remove(a)
            if subset_sum(rem, n):
                return True
    return False

fails = [n for n in range(2, 1000) if not partial_sum_type_ok(n)]
print(fails)
print(998 - len(fails))
assert fails == [2, 3, 4, 5, 6, 7, 8, 10]
