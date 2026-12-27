from collections import deque

# --- Integer certificates for the analytic bounds ---
# rho = 1431/1000 > r = log_5(10)  <=>  10^1000 < 5^1431
assert 10**1000 < 5**1431
# rho^6 <= 8.6 = 43/5
assert 1431**6 * 5 <= 43 * 1000**6
# rho^11 >= 50
assert 1431**11 >= 50 * 1000**11
# c_rho = 1431/431 < 10/3
assert 1431 * 3 < 431 * 10
# log10(5) > 0.69  <=>  5^100 > 10^69
assert 5**100 > 10**69

B = 11  # slack budget (derived in the report)

# Precompute powers for the integer pruning test:
# state (e,A,k) is kept iff k<=B or (431e+1431)*1000^(k-B) >= 1431^(k-B+1)
MAXK = 64
pow1000 = [1000**i for i in range(MAXK + 1)]
pow1431 = [1431**i for i in range(MAXK + 2)]

def kept(e, k):
    if k <= B:
        return True
    j = k - B
    return (431 * e + 1431) * pow1000[j] >= pow1431[j + 1]

def is_pow5(v):
    """return m if v == 5^m (m>=0), else None"""
    m = 0
    while v % 5 == 0:
        v //= 5
        m += 1
    return m if v == 1 else None

# DFS over states (e, A, k): e = next nonzero position to choose,
# A = S_{k-1} / 5^e, k = number of nonzero digits already chosen.
stack = [(0, 0, 0)]
visited = 0          # states passing pruning and expanded
generated = 0        # successor states generated before pruning test
pruned = 0
max_e = 0
max_k = 0
terminals = []       # (n, z) where the chosen digit can be the top digit

while stack:
    e, A, k = stack.pop()
    visited += 1
    if e > max_e:
        max_e = e
    if k > max_k:
        max_k = k
    pow2e = 1 << e
    if e == 0:
        digits = range(1, 10)
    else:
        # need A + d*2^e = 0 (mod 5); d mod 5 is uniquely determined
        # 2^e mod 5 cycles 2,4,3,1
        inv = pow(pow(2, e, 5), -1, 5)
        dmod = (-A * inv) % 5
        digits = [d for d in range(1, 10) if d % 5 == dmod]
    for d in digits:
        V = A + d * pow2e
        # termination: this digit is the top digit, V = 5^m, n = e+m, z = k+1
        m = is_pow5(V)
        if m is not None:
            terminals.append((e + m, k + 1))
        # transitions: V = q * 5^g, g>=1, q = 1 (mod 4)
        q = V
        g = 0
        while q % 5 == 0:
            q //= 5
            g += 1
            if q % 4 == 1:
                e2, k2 = e + g, k + 1
                generated += 1
                if kept(e2, k2):
                    stack.append((e2, q, k2))
                else:
                    pruned += 1

print(f"budget B = {B}")
print(f"visited states (passed pruning, expanded) = {visited}")
print(f"generated successor states = {generated}")
print(f"pruned successor states = {pruned}")
print(f"max e reached = {max_e}")
print(f"max k reached = {max_k}")
print(f"terminal candidates (n, z) = {sorted(set(terminals))}")
