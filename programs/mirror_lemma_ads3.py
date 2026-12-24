"""Test of the mirror lemma in the vacuum of AdS3 by an exact criterion, in floating point, with controls.

An extremal surface in AdS3 is a set of geodesics.  With boundary points (phi, t) and p(P,Q) = cos(dt) - cos(dphi) > 0
the geodesics (P1 P2) and (Q1 Q2) have timelike related points exactly if

        sqrt(p(P1,Q1) p(P2,Q2)) + sqrt(p(P1,Q2) p(P2,Q1))  <  sqrt(p(P1,P2) p(Q1,Q2)).

So "M and its image are not timelike to each other" can be tested without any expansion.  Floating point; the end points of
the regions lie at different times, with slopes up to 0.999.

  part 0  the criterion against a direct minimum over points of the two geodesics
  part 1  one mirror phi -> -phi, regions with  sigma X cap H in X:  no timelike pair, every crossing on the mirror
  control the condition is dropped:  timelike pairs occur
  part 2  polygon with mirrors, m = 3, 5, 7: no timelike pair among the turned copies; the cyclic inequality
  control rotations without mirrors:  timelike pairs occur
  part 3  the counting step in the proof of the theorem: adding the next nearest copy changes exactly one region (integers)
  part 4  the five regions on the larger side of Q_E: the orbits of the symmetry group of this set (integers)

Usage:  python3 mirror_lemma_ads3.py [SEED]
"""
import sys
from itertools import permutations
import numpy as np

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
TOL = 1e-9
ok = True


def report(text, good):
    global ok
    ok = ok and bool(good)
    print(("passed  " if good else "FAILED  ") + text)


def p(a, ta, b, tb):
    return np.cos(ta - tb) - np.cos(a - b)


def geodesics(ph, t):
    """Shortest pairing of the end points without crossings: total length (up to constants) and list of pairs."""
    n = len(ph)
    q = p(ph[:, None], t[:, None], ph[None], t[None]) + np.eye(n)
    if q.min() < 1e-12:
        raise ValueError("end points are not spacelike to each other")
    L = np.log(q).tolist()
    C = [[0.0] * (n + 1) for _ in range(n + 2)]
    K = [[0] * (n + 1) for _ in range(n + 2)]
    for w in range(2, n + 1, 2):
        for i in range(0, n - w + 1):
            j = i + w
            best = 1e99
            for k in range(i + 1, j, 2):
                c = L[i][k] + C[i + 1][k] + C[k + 1][j]
                if c < best:
                    best = c
                    K[i][j] = k
            C[i][j] = best
    pairs, stack = [], [(0, n)]
    while stack:
        i, j = stack.pop()
        if j > i:
            k = K[i][j]
            pairs.append((i, k))
            stack += [(i + 1, k), (k + 1, j)]
    return C[0][n], np.array(pairs)


def margin(ph, t, ph2, t2, g):
    """Left side of the criterion divided by the right side, minus 1, for all pairs (geodesic g, geodesic g of the image)."""
    a, b = g[:, 0], g[:, 1]
    q = lambda i, j: np.maximum(p(ph[i][:, None], t[i][:, None], ph2[j][None], t2[j][None]), 0.0)
    own = p(ph[a], t[a], ph[b], t[b])
    left = np.sqrt(q(a, a) * q(b, b)) + np.sqrt(q(a, b) * q(b, a))
    return left / np.sqrt(own[:, None] * own[None]) - 1


def times(rng, x):
    t = np.zeros(len(x))
    for i in range(1, len(x)):
        t[i] = t[i - 1] + rng.uniform(-0.999, 0.999) * (x[i] - x[i - 1])
    return t


def part0(rng, number):
    u = np.linspace(-9, 9, 361)
    worst = 0.0
    done = 0
    while done < number:
        x = np.sort(rng.uniform(0, 2 * np.pi, 4))
        if min(np.diff(x).min(), x[0] + 2 * np.pi - x[3]) < 0.3:
            continue
        t = times(rng, x)
        if abs(t[3] - t[0]) > 0.99 * (x[0] + 2 * np.pi - x[3]):
            continue
        X = np.stack([np.cos(t), np.sin(t), np.cos(x), np.sin(x)], 1)     # null vectors, signature (-,-,+,+)
        G = np.diag([-1.0, -1.0, 1.0, 1.0])
        i = rng.permutation(4)
        N = -X @ G @ X.T
        line = lambda A, B, NN: (np.exp(u)[:, None] * A + np.exp(-u)[:, None] * B) / np.sqrt(2 * NN)
        P, Q = line(X[i[0]], X[i[1]], N[i[0], i[1]]), line(X[i[2]], X[i[3]], N[i[2], i[3]])
        direct = (-P @ G @ Q.T).min()                                     # < 1 exactly for a timelike pair
        closed = (np.sqrt(N[i[0], i[2]] * N[i[1], i[3]]) + np.sqrt(N[i[0], i[3]] * N[i[1], i[2]])) / np.sqrt(N[i[0], i[1]] * N[i[2], i[3]])
        worst = max(worst, abs(direct - closed) / closed)
        done += 1
    report("part 0: %d pairs of geodesics, closed formula against direct minimum, largest relative difference %.1e" % (number, worst), worst < 2e-2)


def part1(rng, number, condition):
    done = pairs = timelike = crossings = off = 0
    least = 9.0
    while done < number:
        n = int(rng.integers(2, 8))
        x = np.sort(rng.uniform(0.03, np.pi - 0.03, n))
        if np.diff(x).min() < 0.01:
            continue
        t = times(rng, x)
        inside, image = rng.integers(0, 2, n + 1), rng.integers(0, 2, n + 1)   # arcs of X in H and (mirrored) in sigma H
        if condition:
            image = image * inside
        image[0], image[n] = inside[0], inside[n]
        if (image == inside).all():
            continue
        e = [(-x[j], t[j]) for j in range(n) if image[j] != image[j + 1]][::-1] + [(x[j], t[j]) for j in range(n) if inside[j] != inside[j + 1]]
        if len(e) < 2:
            continue
        ph, tt = np.array(e).T
        g = geodesics(ph, tt)[1]
        v = margin(ph, tt, -ph, tt, g)
        lo, hi = ph[g[:, 0]][:, None], ph[g[:, 1]][:, None]
        lo2, hi2 = -ph[g[:, 1]][None], -ph[g[:, 0]][None]
        z = 1e-12
        cross = ((lo < lo2 - z) & (lo2 + z < hi) & (hi < hi2 - z)) | ((lo2 < lo - z) & (lo + z < hi2) & (hi2 < hi - z))
        o = cross.copy()
        np.fill_diagonal(o, False)
        crossings += int(cross.sum())
        off += int(o.sum())
        timelike += int((v < -TOL).sum())
        least = min(least, v.min())
        pairs += v.size
        done += 1
    text = "%d regions, %d pairs of geodesics, %d timelike, %d crossings, %d of them off the mirror, least margin %.1e" % (done, pairs, timelike, crossings, off, least)
    if condition:
        report("part 1: " + text, timelike == 0 and off == 0 and crossings > 0)
    else:
        report("part 1, control without the condition (timelike pairs expected): " + text, timelike > 0 and off > 0)


def part2(rng, number, mirrors):
    done = timelike = bad = 0
    least, smallest = 9.0, 9.0
    while done < number:
        m = int(rng.choice([3, 5, 7]))
        k, r, s = (m - 1) // 2, int(rng.integers(1, 4)), np.pi / m
        if mirrors:
            x = np.sort(rng.uniform(0.02, 0.98, r)) * s
            t = times(rng, x) + rng.uniform(-0.3, 0.3)
            X, T = np.concatenate([-x[::-1], x]), np.concatenate([t[::-1], t])
        else:
            X = np.sort(rng.uniform(-0.98, 0.98, 2 * r)) * s
            T = times(rng, X)
            if abs(T[-1] - T[0]) >= X[0] + 2 * s - X[-1]:
                continue
        try:
            S = {}
            for w in (k, k + 1, m):
                ph, tt = np.concatenate([X + 2 * s * a for a in range(w)]), np.tile(T, w)
                S[w] = geodesics(ph, tt)
        except ValueError:
            continue
        Q = m * S[k + 1][0] - m * S[k][0] - S[m][0]
        smallest = min(smallest, Q)
        bad += Q < -TOL
        ph, tt = np.concatenate([X + 2 * s * a for a in range(k + 1)]), np.tile(T, k + 1)
        for a in range(1, m):
            v = margin(ph, tt, ph + 2 * s * a, tt, S[k + 1][1])
            timelike += int((v < -TOL).sum())
            least = min(least, v.min())
        done += 1
    text = "%d arrangements, %d timelike pairs among turned copies, least margin %.1e, smallest value of the cyclic combination %.1e" % (done, timelike, least, smallest)
    if mirrors:
        report("part 2: polygon with mirrors, " + text, timelike == 0 and bad == 0)
    else:
        report("part 2, control with rotations only (timelike pairs expected): " + text, timelike > 0 and bad == 0)


def part3(rng):
    steps = wrong = 0

    def run(N, regions):
        nonlocal steps, wrong
        for _ in range(40):
            x = rng.random() * N
            order = sorted(range(N), key=lambda j: min((x - j) % N, (j - x) % N))
            J = set()
            old = regions(J)
            for j in order:
                J.add(j)
                new = regions(J)
                steps += 1
                wrong += sum(a != b for a, b in zip(old, new)) != 1
                old = new

    for m in range(3, 26, 2):                       # part (ii): W_a, W_(a+1), not W_(a+k+1);  the union of all W_a
        k = (m - 1) // 2
        run(m, lambda J: [a in J and (a + 1) % m in J and (a + k + 1) % m not in J for a in range(m)] + [len(J) > 0])
    for n in range(2, 14):                          # part (i): 2n copies, 2n turned regions, two unions of n copies
        N = 2 * n
        run(N, lambda J: [(a - 1) % N in J and (a + 1) % N in J and (a + n) % N not in J for a in range(N)] + [any(j % 2 == e for j in J) for e in (0, 1)])
    report("part 3: %d steps, %d steps that do not change exactly one region" % (steps, wrong), wrong == 0)


def part4():
    parties = "ABCDEO"
    larger = ["ABE", "ACE", "ADE", "BDE", "CDE"]
    name = lambda s: min("".join(sorted(s)), "".join(sorted(set(parties) - set(s))))     # a region and its complement
    group = []
    for q in permutations(parties):
        f = dict(zip(parties, q))
        if {name([f[c] for c in x]) for x in larger} == {name(x) for x in larger}:
            group.append(f)
    orbits = sorted({tuple(sorted({name([f[c] for c in x]) for f in group})) for x in larger})
    report("part 4: symmetries of the larger side of Q_E: %d, orbits %s" % (len(group), orbits), len(orbits) == 2 and ("ADE",) in orbits)


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    print("seed", SEED)
    part0(rng, 300)
    part1(rng, 6000, True)
    part1(rng, 3000, False)
    part2(rng, 1500, True)
    part2(rng, 1000, False)
    part3(rng)
    part4()
    print("RESULT ALL CHECKS PASSED" if ok else "RESULT SOME CHECKS FAILED")
    sys.exit(0 if ok else 1)
