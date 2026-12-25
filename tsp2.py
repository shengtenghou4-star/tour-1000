import math, random, time, sys
from multiprocessing import Pool
N = 1000
P = [((73*i + 19*i*i) % 1009, (91*i + 37*i*i) % 1013) for i in range(N)]
D = [[math.hypot(P[i][0]-P[j][0], P[i][1]-P[j][1]) for j in range(N)] for i in range(N)]
K = 10
NB = [sorted(range(N), key=lambda j: D[i][j])[1:K+1] for i in range(N)]
EPS = 1e-9

def tour_len(t):
    return sum(D[t[i]][t[i-1]] for i in range(N))

def run(args):
    seed, limit, t0, maxl = args
    rnd = random.Random(seed)
    t = t0[:]
    pos = [0]*N
    for i, c in enumerate(t): pos[c] = i
    inq = [False]*N
    q = []

    def push(*xs):
        for x in xs:
            if not inq[x]:
                inq[x] = True; q.append(x)

    def rev(l, r):
        t[l:r+1] = t[l:r+1][::-1]
        for k in range(l, r+1): pos[t[k]] = k

    def move(si, sj, k, first):
        seg = t[si:sj+1]
        if seg[0] != first: seg.reverse()
        if k > sj:
            t[si:k+1] = t[sj+1:k+1] + seg
            for m in range(si, k+1): pos[t[m]] = m
        else:
            t[k+1:sj+1] = seg + t[k+1:si]
            for m in range(k+1, sj+1): pos[t[m]] = m

    def improve(a):
        i = pos[a]; Da = D[a]; nba = NB[a]
        # 2-opt succ side
        b = t[i+1-N]; dab = Da[b]
        for c in nba:
            g = dab - Da[c]
            if g <= EPS: break
            j = pos[c]; e = t[j+1-N]
            if e == a: continue
            dl = g + D[c][e] - D[b][e]
            if dl > EPS:
                if i < j: rev(i+1, j)
                else: rev(j+1, i)
                push(a, b, c, e)
                return dl
        # 2-opt pred side
        b = t[i-1]; dab = Da[b]
        for c in nba:
            g = dab - Da[c]
            if g <= EPS: break
            j = pos[c]; e = t[j-1]
            if e == a: continue
            dl = g + D[c][e] - D[b][e]
            if dl > EPS:
                if j < i: rev(j, i-1)
                else: rev(i, j-1)
                push(a, b, c, e)
                return dl
        # or-opt
        for si, sj in ((i, i), (i, i+1), (i-1, i), (i, i+2), (i-2, i)):
            if si < 0 or sj >= N: continue
            s0 = t[si]; s1 = t[sj]; p = t[si-1]; qn = t[sj+1-N]
            rem = D[p][s0] + D[s1][qn] - D[p][qn]
            if rem <= EPS: continue
            for en, ef in (((s0, s1),) if si == sj else ((s0, s1), (s1, s0))):
                Den = D[en]; Def = D[ef]
                for c in NB[en]:
                    dc = Den[c]
                    if dc >= rem: break
                    pc = pos[c]
                    if si <= pc <= sj: continue
                    Dc = D[c]
                    if (pc+1) % N != si:
                        x = t[pc+1-N]
                        dl = rem - dc - Def[x] + Dc[x]
                        if dl > EPS:
                            move(si, sj, pc, en)
                            push(p, qn, s0, s1, c, x)
                            return dl
                    if (pc-1) % N != sj:
                        x = t[pc-1]
                        dl = rem - dc - Def[x] + Dc[x]
                        if dl > EPS:
                            move(si, sj, (pc-1) % N, ef)
                            push(p, qn, s0, s1, c, x)
                            return dl
        return 0.0

    def ls():
        tot = 0.0
        while q:
            a = q.pop(); inq[a] = False
            g = improve(a)
            while g > 0.0:
                tot += g
                g = improve(a)
        return tot

    push(*range(N))
    ls()
    cur = tour_len(t)
    start = time.time()
    it = 0
    while True:
        it += 1
        if it & 255 == 0:
            if time.time() - start > limit: break
            if it & 65535 == 0:
                r = rnd.randrange(N)
                t[:] = t[r:] + t[:r]
                for i, c in enumerate(t): pos[c] = i
                cur = tour_len(t)
        st = t[:]; sp = pos[:]
        l1 = rnd.randint(1, maxl); l2 = rnd.randint(1, maxl)
        A = rnd.randrange(1, N - l1 - l2); B = A + l1; C = B + l2
        a0 = t[A-1]; a1 = t[A]; b0 = t[B-1]; b1 = t[B]; c0 = t[C-1]; c1 = t[C]
        delta = D[a0][b1] + D[c0][a1] + D[b0][c1] - D[a0][a1] - D[b0][b1] - D[c0][c1]
        t[A:C] = t[B:C] + t[A:B]
        for m in range(A, C): pos[t[m]] = m
        push(a0, a1, b0, b1, c0, c1)
        new = cur + delta - ls()
        if new <= cur + 1e-9:
            cur = new
        else:
            t[:] = st; pos[:] = sp
    return tour_len(t), t, it

if __name__ == '__main__':
    best = list(map(int, open('tour.txt').read().split()))
    bl = tour_len(best)
    rounds = int(sys.argv[1]) if len(sys.argv)>1 else 1; per = float(sys.argv[2]) if len(sys.argv)>2 else 1.0
    if not 0 < rounds <= 100 or not 0 < per <= 3600: raise ValueError("Usage: python tsp2.py [rounds 1..100] [seconds 0..3600]")
    T0 = time.time()
    with Pool(2) as pool:
        for r in range(rounds):
            res = pool.map(run, [(1000*r + s, per, best, (30 if s == 0 else 10)) for s in range(2)])
            for l, t, it in res:
                print(r, l, it, flush=True)
                if l < bl - 1e-9: bl = l; best = t
            k = best.index(0); out = best[k:] + best[:k]
            assert sorted(out) == list(range(N))
            open('candidate.txt', 'w').write(' '.join(map(str, out)))
            print('round', r, bl, 100*29682.57799744619/bl, round(time.time()-T0), flush=True)
