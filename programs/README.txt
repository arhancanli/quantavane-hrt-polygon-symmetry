Programs for "Cyclic holographic entropy inequalities in time-dependent states with the symmetry of a regular polygon".
Python 3.9 or newer, numpy; the second program also needs scipy.  Run from this folder:
    ./run_and_check.sh python3 mirror_lemma_ads3.py [SEED]
    ./run_and_check.sh python3 two_cuts_ads3.py [SEED]
The script shows the output and succeeds only if the program ends without an error and its one RESULT line is "RESULT ALL CHECKS PASSED".

mirror_lemma_ads3.py   Section 9: are an extremal surface and its mirror image, or its turned copies, timelike to each other?
                       Vacuum of AdS3, regions of many arcs with end points at different times, criterion without expansion,
                       floating point.  Two controls must find timelike pairs: the condition on the region is dropped, and
                       rotations are used without mirrors.  Also, in integers: the counting step in the proof of the theorem,
                       and the symmetries of the five regions on the larger side of Q_E.  Some seconds.  Not part of a proof.
two_cuts_ads3.py       Section 10: the inequality S(larger part) - S(smaller part) >= S(all)/m in the vacuum of AdS3, a circle with gaps
                       permuted by the group of a regular m-gon, cut at two points at different times; exact lengths, floating
                       point.  Control: gaps without the symmetry must give violations.  Some seconds.  Not part of a proof.
output/                the lines that the programs printed on 24 December 2026, seed 1
