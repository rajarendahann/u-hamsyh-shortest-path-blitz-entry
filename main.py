import os
import sys
from collections import defaultdict
from heapq import heappop, heappush

def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    if not os.path.isdir(input_dir):
        sys.exit(1)
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
    if not files:
        sys.exit(1)

    input_file = os.path.join(input_dir, files[0])
    output_file = os.path.join(output_dir, files[0].rsplit(".", 1)[0] + ".out")

    with open(input_file, "r", encoding="utf-8") as f:
        data = f.read().split()

    if not data:
        return

    it = iter(data)
    N = int(next(it))
    M = int(next(it))
    Q = int(next(it))

    adj: list[list[tuple[int, int]]] = [[] for _ in range(N)]
    for _ in range(M):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        adj[u].append((v, w))

    source_queries = defaultdict(list)
    for q_idx in range(Q):
        s = int(next(it))
        t = int(next(it))
        source_queries[s].append((t, q_idx))

    ans: list[int | None] = [None] * Q

    for s, t_list in source_queries.items():
        target_set = set()
        t_to_indices = defaultdict(list)
        for t, q_idx in t_list:
            target_set.add(t)
            t_to_indices[t].append(q_idx)

        dist = {s: 0}
        heap = [(0, s)]
        rem_targets = len(target_set)
        settled = set()

        while heap and rem_targets > 0:
            d, u = heappop(heap)
            if u in settled:
                continue
            settled.add(u)

            if u in target_set:
                for q_idx in t_to_indices[u]:
                    ans[q_idx] = d
                rem_targets -= 1
                if rem_targets == 0:
                    break

            if d > dist.get(u, 10**30):
                continue

            for v, w in adj[u]:
                nd = d + w
                if v not in dist or nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

        for t in target_set:
            for q_idx in t_to_indices[t]:
                if ans[q_idx] is None:
                    ans[q_idx] = -1

    with open(output_file, "w", encoding="utf-8") as out_f:
        out_f.write("\n".join(str(x) for x in ans) + "\n")

if __name__ == "__main__":
    main()
