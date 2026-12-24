"""Test in the vacuum of AdS3 of the inequality S(larger part) - S(smaller part) >= S(all)/m of Section 10, with a control.

The boundary is a circle.  The region "all" is the circle without gaps, and the gaps are permuted by the rotations and mirrors
of a regular m-gon (m = 2k+1, s = pi/m).  Two cuts at the angles +ks and -ks, at two independent times, divide it into a smaller
part (k sectors) and a larger part (k+1 sectors).  An entropy is the least sum of the regularized lengths
        log[ 4 sin((dphi+dt)/2) sin((dphi-dt)/2) ]
over all pairings of left with right end points.  Constants from the cutoff cancel, because the numbers of geodesics balance.
Kinds of gaps:  1  at rest;  2  one gap and its mirror image in each sector, with a time difference between its two ends;
                3  two gaps and their mirror images, with four different times.
Control: the end points of the gaps are moved at random, so that the symmetry is lost.  Then there must be violations.
Floating point.  Usage: python3 two_cuts_ads3.py [SEED]
"""
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment

TWO_PI = 2 * np.pi
TOLERANCE = 1e-6          # rounding: the logarithm is large for end points that are almost light-like to each other


def entropy(intervals):
    left = np.array([i[0] for i in intervals])
    right = np.array([i[1] for i in intervals])
    dphi = left[:, None, 0] - right[None, :, 0]
    dt = left[:, None, 1] - right[None, :, 1]
    p = 4 * np.sin((dphi + dt) / 2) * np.sin((dphi - dt) / 2)
    if (p <= 0).any():
        return None
    length = np.log(p)
    a, b = linear_sum_assignment(length)
    return length[a, b].sum()


def spacelike(points):
    p = np.array(points)
    d = np.abs(p[:, None, 0] - p[None, :, 0]) % TWO_PI
    d = np.minimum(d, TWO_PI - d)
    t = np.abs(p[:, None, 1] - p[None, :, 1])
    np.fill_diagonal(d, 1.0)
    return bool((t < d - 1e-9).all())


def difference(m, half_gaps, t1, t2, moved=None):
    """half_gaps: (a, b, time at a, time at b) with 0 < a < b < s, measured from a cut; all images under the group are used."""
    s = np.pi / m
    k = (m - 1) // 2
    gaps = []
    for j in range(m):
        z = 2 * s * j                                   # angles are measured from the cut at +ks
        for a, b, ta, tb in half_gaps:
            gaps.append([(z + a) % TWO_PI, ta, b - a, tb])
            gaps.append([(z - b) % TWO_PI, tb, b - a, ta])
    gaps = sorted(([g[0], g[1]], [g[0] + g[2], g[3]]) for g in gaps)
    if moved is not None:
        gaps = [([l[0] + moved[2 * i], l[1]], [r[0] + moved[2 * i + 1], r[1]]) for i, (l, r) in enumerate(gaps)]
    larger_end = TWO_PI - 2 * k * s                     # larger part: from 0 to 2 pi - 2ks, smaller part: the rest
    c1, c2, c3 = [0.0, t1], [larger_end, t2], [TWO_PI, t1]
    if not spacelike([c1, c2] + [q for g in gaps for q in g]):
        return None

    def part(start, end):
        out, current = [], start
        for l, r in gaps:
            if start[0] < l[0] < end[0]:
                out.append((current, l))
                current = r
        out.append((current, end))
        return out

    n = len(gaps)
    larger = entropy(part(c1, c2))
    smaller = entropy(part(c2, c3))
    everything = entropy([(gaps[i][1], gaps[(i + 1) % n][0]) for i in range(n)])
    if larger is None or smaller is None or everything is None:
        return None
    return larger - smaller - everything / m


def sample(rng, m, kind):
    s = np.pi / m
    if kind == 3:
        a = np.sort(rng.uniform(0.02, 0.98, 4)) * s
        t = np.concatenate([[0.0], np.cumsum(rng.uniform(-1, 1, 3) * np.diff(a))])
        gaps = [(a[0], a[1], t[0], t[1]), (a[2], a[3], t[2], t[3])]
    else:
        a, b = np.sort(rng.uniform(0.02, 0.98, 2)) * s
        gaps = [(a, b, 0.0, 0.0 if kind == 1 else rng.uniform(-1, 1) * (b - a))]
    reach = gaps[0][0]
    return gaps, rng.uniform(-1, 1) * reach, rng.uniform(-1, 1) * reach


def run(rng, m, kind, wanted, control=False):
    s = np.pi / m
    cases = violations = different = zero = 0
    least = np.inf
    for _ in range(20 * wanted):
        if cases == wanted:
            break
        gaps, t1, t2 = sample(rng, m, kind)
        moved = None
        if control:
            a, b = gaps[0][0], gaps[0][1]
            room = 0.9 * min(a, (b - a) / 2, s - b)
            moved = rng.uniform(-room, room, 4 * m)
        value = difference(m, gaps, t1, t2, moved)
        if value is None:
            continue
        cases += 1
        violations += value < -TOLERANCE
        zero += abs(value) <= TOLERANCE
        different += abs(t1 - t2) > 0.05 * s
        least = min(least, value)
    return cases, violations, zero, different, least


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = np.random.default_rng(seed)
    print("seed", seed)
    good = True
    for m in (3, 5, 7):
        for kind in (1, 2, 3):
            cases, violations, zero, different, least = run(rng, m, kind, 1000)
            ok = cases == 1000 and violations == 0 and different > 500
            good &= ok
            print("%s  m=%d, gaps of kind %d: %d cases (%d with clearly different times), below zero %d, zero up to rounding %d, least value %.1e"
                  % ("passed" if ok else "FAILED", m, kind, cases, different, violations, zero, least), flush=True)
    for m in (3, 5):
        cases, violations, zero, different, least = run(rng, m, 1, 500, control=True)
        ok = cases == 500 and violations > 50
        good &= ok
        print("%s  control, m=%d, gaps without the symmetry (values below zero expected): %d cases, below zero %d, least value %.1e"
              % ("passed" if ok else "FAILED", m, cases, violations, least), flush=True)
    print("RESULT ALL CHECKS PASSED" if good else "RESULT THERE ARE FAILED CHECKS")


if __name__ == "__main__":
    main()
