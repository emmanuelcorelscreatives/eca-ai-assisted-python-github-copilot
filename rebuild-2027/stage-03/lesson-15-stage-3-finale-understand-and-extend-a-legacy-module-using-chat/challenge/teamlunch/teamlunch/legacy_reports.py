def calc_rpt(d):
    tot = 0
    cnt = 0
    big = 0
    by_p = {}
    for x in d:
        it = x.get("it")
        if not it:
            continue
        s = 0
        for q, c in it:
            s += q * c
        n = x.get("n", 1)
        if n >= 5:
            s = s - ((s * 10 + 50) // 100)
        tot += s
        cnt += 1
        if s >= 2500:
            big += 1
        p = x.get("p", "").strip()
        if p in by_p:
            by_p[p] += s
        else:
            by_p[p] = s
    return (tot, cnt, big, by_p)


def top_sp(d):
    by_p = {}
    for x in d:
        it = x.get("it")
        if not it:
            continue
        s = 0
        for q, c in it:
            s += q * c
        n = x.get("n", 1)
        if n >= 5:
            s = s - ((s * 10 + 50) // 100)
        p = x.get("p", "").strip()
        if p in by_p:
            by_p[p] += s
        else:
            by_p[p] = s
    if not by_p:
        return (None, 0)
    best_p = None
    best_v = -1
    for k, v in by_p.items():
        if v > best_v:
            best_p = k
            best_v = v
    return (best_p, best_v)


def fmt_r(d):
    tot, cnt, big, _ = calc_rpt(d)
    if cnt == 0:
        return "No orders."
    bp, bv = top_sp(d)
    lines = [
        f"Orders: {cnt}",
        f"Total: ${tot / 100:.2f}",
        f"High-value (>= $25.00): {big}",
        f"Top spender: {bp} (${bv / 100:.2f})",
    ]
    return "\n".join(lines)
