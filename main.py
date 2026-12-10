import os
import sys


def solve(path):
    data = open(path, "rb").read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0

    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = list(range(m))
    order.sort(key=ws.__getitem__)

    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    p = parent
    r = rank
    u = us
    v = vs
    w = ws
    for i in order:
        a = u[i]
        while p[a] != a:
            p[a] = p[p[a]]
            a = p[a]
        b = v[i]
        while p[b] != b:
            p[b] = p[p[b]]
            b = p[b]
        if a != b:
            ra = r[a]
            rb = r[b]
            if ra < rb:
                a, b = b, a
            p[b] = a
            if ra == rb:
                r[a] = ra + 1
            total += w[i]
            taken += 1
            if taken == n - 1:
                return total
    return -1


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        in_path = os.path.join("/input", os.listdir("/input")[0])
        out_path = os.path.join("/output", os.path.basename(in_path)[:-3] + ".out")
        os.makedirs("/output", exist_ok=True)
    with open(out_path, "w") as out:
        out.write(str(solve(in_path)) + "\n")


if __name__ == "__main__":
    main()
