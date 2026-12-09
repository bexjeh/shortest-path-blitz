import os
from heapq import heappop, heappush


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    stem = None
    for name in names:
        if name.endswith(".in"):
            stem = name[:-3]
            break
    if stem is None:
        return
    with open(os.path.join(in_dir, stem + ".in"), "rb") as fh:
        raw = fh.read()
    nums = list(map(int, raw.split()))
    pos = 0
    n = nums[pos]
    m = nums[pos + 1]
    q = nums[pos + 2]
    pos += 3
    best = {}
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        if u == v:
            continue
        key = u * n + v
        old = best.get(key)
        if old is None or w < old:
            best[key] = w
    degree = [0] * n
    for key in best:
        degree[key // n] += 1
    start = [0] * (n + 1)
    for u in range(n):
        start[u + 1] = start[u] + degree[u]
    total = start[n]
    dest = [0] * total
    weight = [0] * total
    cursor = start[:n]
    for key, w in best.items():
        u, v = divmod(key, n)
        slot = cursor[u]
        cursor[u] = slot + 1
        dest[slot] = v
        weight[slot] = w
    del best, degree, cursor
    answers = ["-1"] * q
    by_src = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[qi] = "0"
        else:
            bucket = by_src.get(s)
            if bucket is None:
                by_src[s] = [(qi, t)]
            else:
                bucket.append((qi, t))
    dist = [0] * n
    seen = [0] * n
    mark = 0
    for s, bucket in by_src.items():
        want = {}
        for qi, t in bucket:
            slot = want.get(t)
            if slot is None:
                want[t] = [qi]
            else:
                slot.append(qi)
        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        left = len(want)
        while heap and left:
            du, u = heappop(heap)
            if seen[u] != mark or du != dist[u]:
                continue
            hit = want.get(u)
            if hit is not None:
                text = str(du)
                for qi in hit:
                    answers[qi] = text
                left -= 1
                if not left:
                    break
            for slot in range(start[u], start[u + 1]):
                v = dest[slot]
                nd = du + weight[slot]
                if seen[v] != mark or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = mark
                    heappush(heap, (nd, v))
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    solve()
