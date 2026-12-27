# Independent re-implementation: BFS, all digits tried, no mod-5 shortcut.
from collections import deque

B = 11
queue = deque([(0, 0, 0)])
visited = 0
max_e = 0
max_k = 0
terminals = set()

while queue:
    e, A, k = queue.popleft()
    visited += 1
    max_e = max(max_e, e)
    max_k = max(max_k, k)
    for d in range(1, 10):
        V = A + d * (2 ** e)
        # terminal?
        v, m = V, 0
        while v % 5 == 0:
            v //= 5
            m += 1
        if v == 1:
            terminals.add((e + m, k + 1))
        # transitions
        q, g = V, 0
        while q % 5 == 0:
            q //= 5
            g += 1
            if q % 4 != 1:
                continue
            e2, k2 = e + g, k + 1
            if k2 > B and (431 * e2 + 1431) * 1000 ** (k2 - B) < 1431 ** (k2 - B + 1):
                continue
            queue.append((e2, q, k2))

print("visited", visited)
print("max_e", max_e)
print("max_k", max_k)
print("terminals", sorted(terminals))
