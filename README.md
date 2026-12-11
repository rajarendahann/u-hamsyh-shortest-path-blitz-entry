# u-hamsyh-shortest-path-blitz-entry

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rajarendahann/u-hamsyh-shortest-path-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rajarendahann/u-hamsyh-shortest-path-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

This repository contains an entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun. It is a Python 3.13 standard-library-only solver designed for all-pairs shortest-path queries on large directed graphs with non-negative integer weights ($N$ up to 25,000, $M$ up to 60,000, $Q$ up to 50,000, weights up to $10^{12}$).

## Algorithm

The solver in `main.py` uses an optimized source-grouped Dijkstra approach:
- **Query Grouping:** Queries are grouped by their source node to minimize redundant graph traversals.
- **Early-Stopping Dijkstra:** For each distinct source, a priority queue (`heapq`-based) Dijkstra's algorithm runs and terminates early as soon as all requested target nodes for that source have been settled.
- **Robust Graph Handling:** Correctly preserves parallel edges and zero-weight edges.
- **Arbitrary Precision:** Uses native Python arbitrary-precision integers to handle distances exceeding $2^{53}$ without overflow.

## I/O contract

- **Input:** Reads the single input test case file from `MAKEFUN_INPUT_DIR` (falling back to `/input` if the environment variable is not set).
- **Output:** Writes the computed shortest path distances in the exact order of the input queries to `MAKEFUN_OUTPUT_DIR` (falling back to `/output`) with a `.out` extension.

## Performance

- Passes all 4 public example test cases with exact answers.
- Solves the 13,003-node practice case in approximately 0.11 seconds locally.
- Fully deterministic execution (zero reliance on wall-clock time or pseudo-randomness).

## License

This project is open-source under the [MIT License](LICENSE).
