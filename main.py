import os

_T = (
    b"00000000000000000000000000000000000000000000001"
    b"00000000000000000000001"
    b"00000000000001"
    b"000000000000000000000000000000000000000000000000000000000000"
    b"000000000000000000000000000000000000000000000000000000000000"
    b"0000000000000000000000000000000000000000000000000000"
)
_H = b"#" * 128


def _peel(g, n, st, cur, tgt, prev):
    dist = 0
    gf = g.find
    grf = g.rfind
    h = _H
    while True:
        nxt = -1
        cnt = 0
        for q in (cur - 1, cur + 1, cur - st, cur + st):
            if 0 <= q < n and q != prev and g[q] > 35:
                if cnt:
                    return cur, prev, dist, 0
                nxt = q
                cnt = 1
        if not cnt:
            return cur, prev, -1, -1
        if nxt == tgt:
            return nxt, cur, dist + 1, 1
        d = nxt - cur
        if d == 1:
            re = gf(10, nxt)
            wp = gf(35, nxt, re)
            end = wp if wp != -1 else re
            stop = tgt if cur < tgt < end else end - 1
            k = stop - nxt
            if k >= 3 and (cur < st or g[nxt - st : stop - st] == h[:k]) and (cur + st >= n or g[nxt + st : stop + st] == h[:k]):
                dist += stop - cur; prev = stop - 1; cur = stop
                if cur == tgt:
                    return cur, prev, dist, 1
            else:
                dist += 1; prev = cur; cur = nxt
        elif d == -1:
            rs = grf(10, 0, cur) + 1
            wp = grf(35, rs, cur)
            beg = wp + 1 if wp != -1 else rs
            stop = tgt if beg <= tgt < cur else beg
            k = nxt - stop
            if k >= 3 and (cur < st or g[stop + 1 - st : cur - st] == h[:k]) and (cur + st >= n or g[stop + 1 + st : cur + st] == h[:k]):
                dist += cur - stop; prev = stop + 1; cur = stop
                if cur == tgt:
                    return cur, prev, dist, 1
            else:
                dist += 1; prev = cur; cur = nxt
        else:
            dist += 1; prev = cur; cur = nxt
            while not ((cur > 0 and g[cur - 1] > 35) or g[cur + 1] > 35):
                q = cur + d
                if 0 <= q < n and g[q] > 35:
                    dist += 1; prev = cur; cur = q
                    if cur == tgt:
                        return cur, prev, dist, 1
                else:
                    return cur, prev, -1, -1


def solve(data: bytes) -> bytes:
    if b"\r" in data:
        data = data.replace(b"\r", b"")
    nl = data.find(10)
    t = int(data[:nl])
    pos = nl + 1
    out = []
    find = data.find
    tr = _T
    peel = _peel

    for _ in range(t):
        nl = find(10, pos); sp = find(32, pos, nl)
        r = int(data[pos:sp]); c = int(data[sp + 1 : nl])
        pos = nl + 1; st = c + 1; n = r * st
        g = data[pos : pos + n]; pos += n

        si = g.find(83); ei = g.find(69)
        sr, sc = divmod(si, st); er, ec = divmod(ei, st)
        dra = abs(er - sr); dca = abs(ec - sc); manh = dra + dca
        if manh == 1:
            out.append("1"); continue
        if dra == 0:
            lo, hi = (si, ei) if si < ei else (ei, si)
            if 35 not in g[lo + 1 : hi]:
                out.append(str(manh)); continue
        elif dca == 0:
            lo, hi = (si, ei) if si < ei else (ei, si)
            if 35 not in g[lo + st : hi : st]:
                out.append(str(manh)); continue
        else:
            c1 = sr * st + ec; a0, a1 = (si, c1) if si < c1 else (c1, si)
            if 35 not in g[a0 : a1 + 1]:
                b0, b1 = (c1, ei) if c1 < ei else (ei, c1)
                if 35 not in g[b0 : b1 + 1 : st]:
                    out.append(str(manh)); continue
            c2 = er * st + sc; b0, b1 = (si, c2) if si < c2 else (c2, si)
            if 35 not in g[b0 : b1 + 1 : st]:
                a0, a1 = (c2, ei) if c2 < ei else (ei, c2)
                if 35 not in g[a0 : a1 + 1]:
                    out.append(str(manh)); continue

        s2, ps, ds, st_s = peel(g, n, st, si, ei, -1)
        if st_s:
            out.append(str(ds) if st_s == 1 else "-1"); continue
        e2, pe, de, st_e = peel(g, n, st, ei, s2, ps if ds else -1)
        if st_e:
            out.append(str(ds + de) if st_e == 1 else "-1"); continue
        pd = ds + de
        if pd:
            sr, sc = divmod(s2, st); er, ec = divmod(e2, st)
            manh = abs(er - sr) + abs(ec - sc)
            if manh == 1:
                out.append(str(pd + 1)); continue

        if c & 1:
            w = c + 2; bits = g.replace(b"\n", b"\n\n").translate(tr)
        else:
            w = c + 1; bits = g.translate(tr)
        if len(bits) & 1:
            bits += b"0"
        m = len(bits) >> 1; hs = w >> 1; hs1 = hs + 1
        re = int(bits[0::2], 2); ro = int(bits[1::2], 2)
        if ds:
            br, bc = divmod(ps, st); bk = br * w + bc; bit = 1 << (m - 1 - (bk >> 1))
            if bk & 1: ro &= ~bit
            else: re &= ~bit
        if de:
            br, bc = divmod(pe, st); bk = br * w + bc; bit = 1 << (m - 1 - (bk >> 1))
            if bk & 1: ro &= ~bit
            else: re &= ~bit

        sk = sr * w + sc; ek = er * w + ec
        fs = 1 << (m - 1 - (sk >> 1)); fe = 1 << (m - 1 - (ek >> 1))
        sp_p, ep_p = sk & 1, ek & 1
        steps = 0
        if sp_p == ep_p:
            steps = 1
            if sp_p == 0:
                re ^= fs; fs = (fs | (fs << 1) | (fs << hs1) | (fs >> hs)) & ro; a, b = fe, fs
            else:
                ro ^= fs; fs = (fs | (fs >> 1) | (fs >> hs1) | (fs << hs)) & re; a, b = fs, fe
            if not fs:
                out.append("-1"); continue
        elif sp_p == 0:
            a, b = fs, fe
        else:
            a, b = fe, fs

        ans = -1
        while True:
            if a.bit_count() <= b.bit_count():
                re ^= a; f1 = (a | (a << 1) | (a << hs1) | (a >> hs)) & ro
                ro ^= f1; a = (f1 | (f1 >> 1) | (f1 >> hs1) | (f1 << hs)) & re
                re ^= a; f3 = (a | (a << 1) | (a << hs1) | (a >> hs)) & ro
                ro ^= f3; a = (f3 | (f3 >> 1) | (f3 >> hs1) | (f3 << hs)) & re
                if steps + 3 >= manh and (ro & b) != b:
                    ans = pd + steps + (1 if f1 & b else 3); break
                if not a:
                    break
                steps += 4
            else:
                ro ^= b; f1 = (b | (b >> 1) | (b >> hs1) | (b << hs)) & re
                re ^= f1; b = (f1 | (f1 << 1) | (f1 << hs1) | (f1 >> hs)) & ro
                ro ^= b; f3 = (b | (b >> 1) | (b >> hs1) | (b << hs)) & re
                re ^= f3; b = (f3 | (f3 << 1) | (f3 << hs1) | (f3 >> hs)) & ro
                if steps + 3 >= manh and (re & a) != a:
                    ans = pd + steps + (1 if f1 & a else 3); break
                if not b:
                    break
                steps += 4
        out.append(str(ans))

    return ("\n".join(out) + "\n").encode()


def main() -> None:
    name = os.listdir("/input")[0]
    fd = os.open("/input/" + name, os.O_RDONLY)
    try:
        cs = []
        while b := os.read(fd, 65536):
            cs.append(b)
    finally:
        os.close(fd)
    res = solve(cs[0] if len(cs) == 1 else b"".join(cs))
    ofd = os.open("/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(ofd, res)
    finally:
        os.close(ofd)


if __name__ == "__main__":
    main()
