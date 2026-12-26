"""Section 12 of the paper: the counting in the proof of Theorem 11 (every angle), and the cases of Theorem 13.
Exact rational arithmetic; angles are measured in units of 180 degrees, modulo 2.  Not part of a proof.
Usage: python3 angle_count.py [SEED]
"""
import random
import sys
from fractions import Fraction as Q

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)
ok = True


def report(name, good, text):
    global ok
    ok = ok and good
    print(("ok      " if good else "FAILED  ") + name + ": " + text)


def dist(a, b):
    d = (a - b) % 2
    return min(d, 2 - d)


def inside(p, own, other):
    """A point p of the copy with the centre own lies in the wedge of the copy with the centre other."""
    return dist(p, other) < dist(p, own)


# 1. The smaller region: W^x, W^-x and the complement of W^1 (x in units of 180 degrees).
def count_small(f, x):
    n = 0
    n += inside(f + x, x, -x) and not inside(f + x, x, Q(1))
    n += inside(f - x, -x, x) and not inside(f - x, -x, Q(1))
    n += inside(f + 1, Q(1), x) and inside(f + 1, Q(1), -x)
    return n


def in_edge_region(b, x, turn):
    h = (1 + x) / 2
    return dist(b, turn) < h and dist(b, -turn) < h and dist(b, Q(1)) > h


cases, wrong_count, wrong_trace = 20000, 0, 0
for _ in range(cases):
    x = Q(rng.randint(1, 9972), 9973)
    f = Q(rng.randint(-10006, 10006), 10007)
    b = Q(rng.randint(-10008, 10008), 10009)
    if count_small(f, x) != (1 if abs(f) > x else 0):
        wrong_count += 1
    if in_edge_region(b, x, x) != (abs(b) < (1 - x) / 2):
        wrong_trace += 1
report("smaller region", wrong_count == 0 and wrong_trace == 0,
       "%d random points: counted once outside the sector |phi| < x and not at all inside; the region ends in the smaller wedge" % cases)

# Control: turned by more than x the copies do not leave the smaller wedge.
bad = 0
for _ in range(4000):
    x = Q(rng.randint(1, 5000), 9973)
    y = x + Q(rng.randint(1, 4000), 9973)
    b = Q(rng.randint(-10008, 10008), 10009)
    bad += in_edge_region(b, x, y) != (abs(b) < (1 - x) / 2)
report("control", bad > 0, "copies turned by more than x end in another region in %d of 4000 cases" % bad)

# 2. The whole region: n copies at equal distances.
wrong_count = wrong_cover = 0
for _ in range(cases):
    n = rng.randint(2, 40)
    x = Q(rng.randint(1, 9972), 9973)
    f = Q(rng.randint(-10006, 10006), 10007)
    b = Q(rng.randint(-10008, 10008), 10009)
    k = rng.randrange(n)
    own = Q(2 * k, n)
    counted = all(not inside(f + own, own, Q(2 * j, n)) for j in range(n) if j != k)
    wrong_count += counted != (abs(f) < Q(1, n))
    wrong_cover += not any(dist(b, Q(2 * j, n)) < (1 + x) / 2 for j in range(n))
report("whole region", wrong_count == 0 and wrong_cover == 0,
       "%d random points: counted exactly for |phi| < 180/n degrees; the turned wedges cover the disc" % cases)


# 3. The cases of Theorem 13.  A time is a pair (name, sign); the time zero is ("0", 1).
def neg(t):
    return t if t[0] == "0" else (t[0], -t[1])


def excesses(angles):
    m = len(angles)
    k = (m - 1) // 2
    return [sum(angles[(j + i) % m] for i in range(k + 1)) - 1 for j in range(m)]


def case(xj, s, t, static):
    if xj == 0:
        return "i"
    if s == t:
        return "ii"
    if xj >= Q(1, 2):
        return "iii"
    if static and s == neg(t):
        return "iv"
    return "-"


def cases_of(angles, times, static):
    m = len(angles)
    k = (m - 1) // 2
    xs = excesses(angles)
    assert sum(angles) == 2 and sum(xs) == 1
    if min(xs) < 0:
        return None
    return [case(xs[j], times[(j + k + 1) % m], times[j], static) for j in range(m)]


g, l, p = ("g", 1), ("l", 1), ("p", 1)
zero = ("0", 1)
good = {"one time": 0, "three times": 0, "static (a)": 0, "static (a), third time": 0, "static (c)": 0, "signs": 0}
trials = 3000
for _ in range(trials):
    # (1) one time function, any angles with all excesses >= 0
    m = rng.choice([3, 5, 7, 9])
    while True:
        cut = [rng.randint(1, 200) for _ in range(m)]
        angles = [Q(2 * c, sum(cut)) for c in cut]
        if min(excesses(angles)) >= 0:
            break
    good["one time"] += "-" not in cases_of(angles, [g] * m, False)
    signs = [rng.choice([g, neg(g)]) for _ in range(m)]
    good["signs"] += "-" not in cases_of(angles, signs, True)
    # (2) three time functions, the bulk may depend on time
    ga = Q(rng.randint(2, 500), 1000)
    be = ga * Q(rng.randint(1, 999), 1000)
    family = [ga, 1 - ga, be, ga - be, 1 - ga]
    good["three times"] += "-" not in cases_of(family, [g, g, l, g, p], False)
    good["static (a), third time"] += "-" not in cases_of(family, [g, g, l, neg(g), p], True)
    # Theorem 9 (a), (c) in a static bulk
    ga = Q(rng.randint(2, 998), 1000)
    be = ga * Q(rng.randint(1, 999), 1000)
    family = [ga, 1 - ga, be, ga - be, 1 - ga]
    good["static (a)"] += "-" not in cases_of(family, [g, g, l, neg(g), neg(l)], True)
    d2 = ga * Q(rng.randint(1, 1000), 1000)
    d4 = (1 - ga) * Q(rng.randint(1, 999), 1000)
    if 1 - d2 - d4 > 0:
        good["static (c)"] += "-" not in cases_of([ga, 1 - ga, d2, 1 - d2 - d4, d4], [g, g, g, neg(g), neg(g)], True)
    else:
        good["static (c)"] += 1
report("cases", all(v == trials for v in good.values()),
       "; ".join("%s %d/%d" % (a, v, trials) for a, v in good.items()))

equal = [Q(2, 5)] * 5
found = cases_of(equal, [g, g, neg(g), g, neg(g)], True)
report("five equal wedges", sorted(found) == ["ii", "ii", "ii", "iv", "iv"], "times (g,g,-g,g,-g), cases " + ",".join(found))

# Control: what the theorem does not cover must be reported as not covered.
not_covered = [cases_of(equal, [g, g, neg(g), g, neg(g)], False), cases_of(equal, [g, l, p, g, l], True),
               cases_of(equal, [g, zero, neg(g), zero, zero], True)]
above = cases_of([Q(9, 10), Q(8, 10), Q(1, 10), Q(1, 10), Q(1, 10)], [g] * 5, True)
report("control", all("-" in c for c in not_covered) and above is None,
       "signs in a bulk that depends on time, general times, and neighbours above 180 degrees are not covered")

print("RESULT ALL CHECKS PASSED" if ok else "RESULT A CHECK FAILED")
