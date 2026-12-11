import os
import sys


def solve(data):
    # Parse only the header first: trivial cases skip splitting the body.
    nl = data.find(b"\n")
    head = data if nl < 0 else data[:nl]
    parts = head.split()
    if len(parts) < 2:
        return "-1"
    n = int(parts[0])
    m = int(parts[1])
    if n <= 1:
        return "0"
    if m < n - 1:
        return "-1"
    nums = map(int, data[nl + 1:].split())
    # Edges as (weight, u, v) so plain tuple sort orders by weight.
    edges = [(w, u, v) for u, v, w in zip(nums, nums, nums)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1
    # Inline union-find with path halving: avoids 2 function calls per edge.
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = "/output/" + name.rsplit(".", 1)[0] + ".out"
        with open(out, "w") as f:
            f.write(solve(data) + "\n")
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()) + "\n")


if __name__ == "__main__":
    main()
