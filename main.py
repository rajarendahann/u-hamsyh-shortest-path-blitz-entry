import os
import sys
from heapq import heappop, heappush

def main() -> None:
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

    source_queries: dict[int, list[tuple[int, int]]] = {}
    for q_idx in range(Q):
        s = int(next(it))
        t = int(next(it))
        queries_for_s = source_queries.get(s)
        if queries_for_s is None:
            source_queries[s] = [(t, q_idx)]
        else:
            queries_for_s.append((t, q_idx))

    ans: list[int] = [-1] * Q
    INF = 10**30

    dist: list[int] = [INF] * N
    settled: list[bool] = [False] * N
    t_to_indices: list[list[int]] = [[] for _ in range(N)]

    _heappop = heappop
    _heappush = heappush

    for s, t_list in source_queries.items():
        target_nodes: list[int] = []
        for t, q_idx in t_list:
            if not t_to_indices[t]:
                target_nodes.append(t)
            t_to_indices[t].append(q_idx)

        rem_targets = len(target_nodes)

        dist[s] = 0
        heap: list[tuple[int, int]] = [(0, s)]
        touched: list[int] = [s]

        while heap and rem_targets > 0:
            d, u = _heappop(heap)
            if settled[u]:
                continue
            settled[u] = True

            if t_to_indices[u]:
                for q_idx in t_to_indices[u]:
                    ans[q_idx] = d
                rem_targets -= 1
                if rem_targets == 0:
                    break

            if d > dist[u]:
                continue

            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    _heappush(heap, (nd, v))

        for u in touched:
            dist[u] = INF
            settled[u] = False

        for t in target_nodes:
            t_to_indices[t].clear()

    with open(output_file, "w", encoding="utf-8") as out_f:
        out_f.write("\n".join(str(x) for x in ans) + "\n")

if __name__ == "__main__":
    main()
