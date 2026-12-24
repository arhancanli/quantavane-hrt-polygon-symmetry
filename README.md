# Cyclic holographic entropy inequalities in time-dependent states with the symmetry of a regular polygon

**Arhan Canli** (Quantavane). Preprint, version 1.0, 24 December 2026: [`paper/main.pdf`](paper/main.pdf). Not peer reviewed.

## The question, and whose it is
Cut a disc into an odd number m = 2k+1 of equal sectors A_1, ..., A_m. In a static holographic state the entropies obey the cyclic inequality

    sum_i S(A_i ... A_(i+k))  >=  sum_i S(A_i ... A_(i+k-1)) + S(A_1 ... A_m).

G. Grimaldi ([arXiv:2611.41674](https://arxiv.org/abs/2611.41674), eqs. (2.3) and (3.3)) and N. Bao and C. Ferko ([arXiv:2608.25287](https://arxiv.org/abs/2608.25287), eq. (4.33) and Theorem 4.4) use this arrangement and draw consequences from the inequality. Both papers assume it: the first for a sphere in a thermal state and a disc in the vacuum, at one time, the second for covariant (HRT) entropies on curved slices. The question here is whether it can be proved when the state depends on time.

## Result
Assumptions: the bulk has dimension D >= 3 and obeys the null energy condition; Wall's maximin theorem holds for each region that occurs; the rotations and the mirrors of a regular polygon are symmetries of the bulk metric, and each mirror separates the bulk into two sides.

- **Part (ii).** For every odd m and all regions A_1, ..., A_m, each in its own sector, that are permuted by the rotations and mirrors of a regular m-gon, the cyclic inequality holds.
- **Part (i).** For an invariant region 𝒟 and its sectors B_θ of angle θ, S(B_(π+s)) − S(B_(π−s)) >= S(𝒟)/n for s = π/n, n >= 2.

The proof uses one fact about extremal surfaces: a surface of least area and its mirror image are not timelike to each other, if the mirror image of the region lies in the region on one side of the mirror. After that the known null cut-and-paste method applies.

## What it does not say
- **Nothing without mirrors.** With rotations only, turned copies of a surface can be timelike to each other already in AdS3. The program shows it.
- **Nothing about rotating states**, for example rotating black holes. Their reflections reverse the direction of time.
- **Nothing about general regions.** Unequal sectors and regions without the symmetry are open for m >= 5 and D >= 4.
- **No evidence for the general case.** The symmetry excludes from the start the mechanism of the known violations, surfaces that cross at different times.
- **The boundary slice** is smooth. Slices with a cone point at the centre of the sectors are not covered here; for such slices in the vacuum of AdS4 see Theorem 20 of [quantavane-hrt-inequality-map](https://github.com/arhancanli/quantavane-hrt-inequality-map).
- **Vacuum AdS and static black holes** do not obey the generic condition that is usual in Wall's theorem. There the result rests on a further assumption: the slices on which the maximin values are reached are smooth and spacelike.

## What was known
- m = 3 is monogamy of mutual information, proved by A. C. Wall ([arXiv:1211.3494](https://arxiv.org/abs/1211.3494), Theorem 19), whose method is used throughout.
- D = 3 with a simply connected bulk: stronger results, without symmetry, by B. Czech and X. Dong ([arXiv:1905.03787](https://arxiv.org/abs/1905.03787)). The topology of a cylinder, and an error in the proof for other topologies: B. Grado-White, G. Grimaldi, M. Headrick, V. Hubeny ([arXiv:2407.07165](https://arxiv.org/abs/2407.07165)). The same paper shows that a region invariant under a finite group of isometries has an invariant HRT surface (Corollary B.3).
- Cutting and folding at a mirror in static states: M. Headrick ([arXiv:1312.6717](https://arxiv.org/abs/1312.6717), Section 5.7).
- That a common slice is enough for a static proof is Wall's method; see also M. Rota and S. Weinberg ([arXiv:1712.10004](https://arxiv.org/abs/1712.10004)) and A. Mishra and A. Senthilkumar ([github.com/anshM123/MAJOR](https://github.com/anshM123/MAJOR)).
- We have not found the theorem for D >= 4 and m >= 5 in the literature. The paper says where we searched and where not.

Related repositories: [a static inequality that fails near a null plane](https://github.com/arhancanli/quantavane-hrt-entropy-cone-violation), [which inequalities fail in this way](https://github.com/arhancanli/quantavane-hrt-inequality-map).

## Program
`programs/mirror_lemma_ads3.py` tests the statement on mirror images in the vacuum of AdS3, where the condition for two geodesics to have timelike related points is a closed formula, for random regions with end points at different times. Two controls must find timelike pairs: without the condition on the region, and with rotations instead of mirrors. It also checks the counting step of the proof in integers. It is a test, not part of a proof. A bulk that depends on time was not tested.

    cd programs && ./run_and_check.sh python3 mirror_lemma_ads3.py

## Status
Not peer reviewed, and nobody outside the project has checked it. The proofs have not been formalized in a proof assistant. AI tools were used for assistance in all parts of this work: finding and writing the proofs, the program, the literature search, the internal checks and the text. The author takes responsibility for the content.

## Licence
Copyright (c) 2026 Arhan Canli (Quantavane). Text: CC BY 4.0 (`LICENSE`). Programs: MIT (`LICENSE-CODE`).
