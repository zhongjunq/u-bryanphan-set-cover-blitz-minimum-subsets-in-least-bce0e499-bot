import os
import sys
from operator import itemgetter

sys.setrecursionlimit(10000)
POW2 = [1 << i for i in range(64)]


def solve_one(U, masks_in):
    full = (1 << U) - 1
    masks = list({m for m in masks_in if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # Essential-set reduction: an element in exactly one subset forces it.
    base = 0
    while True:
        counts = [0] * U
        for m in masks:
            mm = m & full
            while mm:
                b = mm & -mm
                counts[b.bit_length() - 1] += 1
                mm ^= b
        if 1 not in counts:
            break
        cover = [0] * U
        for i, m in enumerate(masks):
            mm = m & full
            while mm:
                b = mm & -mm
                cover[b.bit_length() - 1] |= 1 << i
                mm ^= b
        forced = 0
        fsets = set()
        mm = full
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            mm ^= b
            if counts[e] == 1:
                i = cover[e].bit_length() - 1
                fsets.add(i)
                forced |= masks[i]
        if not forced:
            break
        base += len(fsets)
        full &= ~forced
        if not full:
            return base
    # Restrict to the remaining universe; drop dominated subsets.
    masks = list({m & full for m in masks if m & full})
    masks.sort(key=int.bit_count, reverse=True)
    kept = []
    kept_sizes = []
    for m in masks:
        sm = m.bit_count()
        dom = False
        for k, sk in zip(kept, kept_sizes):
            if sk == sm:
                break
            if m & ~k == 0:
                dom = True
                break
        if not dom:
            kept.append(m)
            kept_sizes.append(sm)
    masks = kept
    sizes = kept_sizes
    pref = [0]
    for s in sizes:
        pref.append(pref[-1] + s)
    pc_full = full.bit_count()
    # lb_by_pc[pc]: fewest of the largest subsets whose sizes sum to pc.
    lb_by_pc = [0] * (pc_full + 1)
    t = 0
    for pc in range(1, pc_full + 1):
        while pref[t] < pc:
            t += 1
        lb_by_pc[pc] = t
    elem_sets = [[] for _ in range(U)]
    neigh = [0] * U
    for m in masks:
        mm = m
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            elem_sets[e].append(m)
            neigh[e] |= m
            mm ^= b
    ecounts = [len(lst) for lst in elem_sets]
    order_bits = [(1 << e, e) for e in
                  sorted(range(U), key=ecounts.__getitem__)
                  if full >> e & 1]
    lb0 = lb_by_pc[pc_full]
    # Greedy cover: only need to know whether it meets the lower bound.
    unc = full
    ub = 0
    while unc:
        best = 0
        bg = 0
        for m in masks:
            g = (m & unc).bit_count()
            if g > bg:
                bg = g
                best = m
        unc &= ~best
        ub += 1
        if ub > lb0 and unc:
            ub = pc_full + 1
            break
    if lb0 >= ub:
        return base + ub
    fail = {}

    def dfs(unc, d, fail=fail, lbpc=lb_by_pc, elem=elem_sets,
            neigh=neigh, order=order_bits, pref=pref):
        # Can unc be covered with at most d subsets?
        if not unc:
            return True
        pc = unc.bit_count()
        if lbpc[pc] > d:
            return False
        if fail.get(unc, -1) >= d:
            return False
        if d == 1:
            b = unc & -unc
            for m in elem[b.bit_length() - 1]:
                if not unc & ~m:
                    return True
            fail[unc] = 1
            return False
        if d <= 3:
            # Packing bound: elements no two sharing a subset each need
            # a distinct subset.
            u = unc
            c = 0
            while u:
                b = u & -u
                c += 1
                if c > d:
                    fail[unc] = d
                    return False
                u &= ~neigh[b.bit_length() - 1]
        # Branch on the uncovered element in the fewest subsets.
        for bit, e in order:
            if unc & bit:
                break
        need = pc - pref[d - 1]
        scored = [(g, m) for m in elem[e]
                  if (g := (m & unc).bit_count()) >= need]
        scored.sort(key=itemgetter(0), reverse=True)
        tried = []
        for g, m in scored:
            sub = m & unc
            for t_ in tried:
                if not sub & ~t_:
                    break
            else:
                tried.append(sub)
                if dfs(unc & ~m, d - 1):
                    return True
        fail[unc] = d
        return False

    d = lb0
    while d < ub:
        if dfs(full, d):
            return base + d
        d += 1
    return base + ub


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    T = nums[0]
    i = 1
    out = []
    for _ in range(T):
        U = nums[i]
        M = nums[i + 1]
        i += 2
        masks = []
        for _ in range(M):
            k = nums[i]
            i += 1
            m = 0
            for e in nums[i:i + k]:
                m |= POW2[e]
            i += k
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
