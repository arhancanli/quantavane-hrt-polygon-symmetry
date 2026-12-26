# Cyclic holographic entropy inequalities in time-dependent states with the symmetry of a regular polygon

**Arhan Canli** (Quantavane). Preprint, version 2.0, 26 December 2026: [`paper/main.pdf`](paper/main.pdf). Not peer reviewed.

## The question, and whose it is
Cut a disc into an odd number m = 2k+1 of equal sectors A_1, ..., A_m. In a static holographic state the entropies obey the cyclic inequality

    sum_i S(A_i ... A_(i+k))  >=  sum_i S(A_i ... A_(i+k-1)) + S(A_1 ... A_m).

G. Grimaldi ([arXiv:2611.41674](https://arxiv.org/abs/2611.41674), eqs. (2.3) and (3.3)) and N. Bao and C. Ferko ([arXiv:2608.25287](https://arxiv.org/abs/2608.25287), eq. (4.33) and Theorem 4.4) use this arrangement and draw consequences from the inequality. Both papers assume it: the first for a sphere in a thermal state and a disc in the vacuum, at one time, the second for covariant (HRT) entropies on curved slices. The question here is whether it can be proved when the state depends on time.

## Result
Assumptions: the bulk has dimension D >= 3 and obeys the null energy condition; Wall's maximin theorem holds for each region that occurs; the areas, cut off near the boundary, behave there as usual (hypothesis (H1) of the paper); the rotations and the mirrors of a regular polygon are symmetries of the bulk metric, and each mirror separates the bulk into two sides.

- **Part (ii).** For every odd m and all regions A_1, ..., A_m, each in its own sector, that are permuted by the rotations and mirrors of a regular m-gon, the cyclic inequality holds.
- **Part (i).** For an invariant region 𝒟 and its sectors B_θ of angle θ, S(B_(π+s)) − S(B_(π−s)) >= S(𝒟)/n for s = π/n, n >= 2.

The proof uses one fact about extremal surfaces: a surface of least area and its mirror image are not timelike to each other, if the mirror image of the region lies in the region on one side of the mirror. After that the known null cut-and-paste method applies.

### Added in version 1.1: radii at different times (Section 10, conditional)
Cut a disc into m = 2k+1 equal wedges, in the vacuum of AdS4, with the circle at one time. The m radii may lie at m different times h_j(r), which agree at the centre and are horizontal there. Suppose that two radii with k wedges between them would still be spacelike to each other at the smaller angle 2π/m; slopes below sin(π/m) are enough (0.588 for m = 5). **Under further hypotheses, which we assume for these times and do not prove**, the cyclic inequality holds with the strict sign, and even

    S(A_j ... A_(j+k)) − S(the other k wedges)  >  S(disc)/m      for each j.

The hypotheses are: the HRT surfaces of k+1 neighbouring wedges are smooth and acausal with the usual expansions at edges and corners; each of them has least area on a slice that is smooth and uniformly spacelike; and for k neighbouring wedges Wall's theorem gives a slice on which the least area is the entropy, and to which points can be moved along light rays without a growth of the cut areas in the limit. For slopes below a bound that is not explicit, the cyclic inequality for wedges is proved without these hypotheses in [quantavane-hrt-inequality-map](https://github.com/arhancanli/quantavane-hrt-inequality-map), Section 14. Theorem 1 and its proof are the same as in version 1.0; a hypothesis on cut areas, which version 1.0 wrote as if it were a consequence, is now stated as one.

### Added in version 1.2: wedges with unequal angles and times (Section 11, conditional)
Take again a disc in the vacuum of AdS4 with the circle at one time, cut by m radii at different times, but now with wedges of any angles. The cyclic inequality says that a sum of m terms is not negative, and each term depends on two radii only. For two radii with the angle π − x, 0 < x < π, the term is not negative if

    S(disc without the wedge) − S(wedge)  >=  (x/π) S(disc).

- **Folding theorem.** This holds for every such angle if the two radii have opposite times h and −h (h = 0 at the centre and on the circle, the radii spacelike to each other). The idea: take a best slice for the wedge, average it with its mirror image with the time reversed, cut the result in the middle, where it lies at t = 0, and fold two copies of each half around the rest of the disc; in the gap the slice is t = 0, and there the surface has at least the share x/π of the area of the hemisphere over the circle.
- **Other pairs.** For the angles 360°/n with n even and any two times it follows from monogamy; for some more pairs it follows from Section 10 or from an earlier preprint. A table lists them.
- **Five wedges.** So the cyclic five-party inequality holds, for example, for the angles 120°, 60°, 60°, 60°, 60° and any five times that are horizontal at the centre; for (γ, 180°−γ, β, γ−β, 180°−γ), 0 < β < γ < 180°, with the times (g, g, l, −g, −l); and for 90°, 90°, 80°, 20°, 80° with the times (g, g, g, −g, −g).

**The hypotheses are assumed, not proved**: the extremal surfaces are smooth and acausal with the usual expansions, and the smaller region has a uniformly spacelike slice on which its surface has the least area. Where Section 10 is used, its hypotheses are needed too. **Open:** two radii with general times, and wedges of which k neighbours together have more than 180°. For these we have proofs in special cases only, and we know no counterexample.

### Added in version 2.0: every angle, and discs of every size in other bulks (Section 12)
Now the bulk has all rotations about one axis and all mirrors. It may be a black brane or a collapsing state, where the size of the disc matters. **Wall's maximin theorem is assumed for each region that occurs, together with the usual behaviour of areas and surfaces at edges and corners. We do not verify this for wedges in these bulks.**

- **Theorem 11, equal times.** For an invariant region 𝒟 on a smooth invariant slice, its sectors B_θ and every 0 < x < π (if D >= 5, the edge of 𝒟 must not meet the axis, which excludes a ball),

      S(B_(π+x)) − S(B_(π−x))  >=  (x/π) S(𝒟).

  The bulk may depend on time. Theorem 1 gives this for x = π/n only. The proof uses the flux of the rotation field through the extremal surface, which is the same at all angles.
- **Theorem 12, opposite times.** In a static bulk the inequality for two radii also holds for the times h and −h, if h is zero at the centre and on the circle. For HRT entropies h must also be horizontal at the centre, and a smooth, uniformly spacelike best slice for the smaller wedge is assumed. For maximin areas with a cutoff this needs no energy condition and no hypothesis on surfaces.
- **Theorem 13, an odd number of wedges.** If no k neighbours have more than 180° together, the cyclic inequality holds for a disc of every size, for example:
  - for wedges of any angles at one time in a collapsing state;
  - for five equal wedges in a static black brane with the times (g, g, −g, g, −g), or any other signs, if the radii are spacelike to each other and horizontal at the centre;
  - for the angles (γ, 180°−γ, β, γ−β, 180°−γ), 0 < β < γ <= 90°, with the times (g, g, l, g, l') with three functions, also in a bulk that depends on time.

The sign is not shown to be strict. **Open:** two radii with general times at an angle above 90° in these bulks, k neighbours above 180°, times with a slope at the centre, and regions 𝒟 whose edge meets the axis (D >= 5).

## What it does not say
- **Nothing without mirrors.** With rotations only, turned copies of a surface can be timelike to each other already in AdS3. The first program shows it.
- **Nothing about rotating states**, for example rotating black holes. Their reflections reverse the direction of time.
- **Nothing about general regions.** Unequal sectors and regions without the symmetry are open in general for m >= 5 and D >= 4 (Sections 11 and 12 treat some wedges of a disc, under hypotheses); for small displacements see A. Mishra and A. Senthilkumar (Theorems A and L in the repository below) and Corollary 22 of [quantavane-hrt-inequality-map](https://github.com/arhancanli/quantavane-hrt-inequality-map). Section 10 allows different times on the radii for one arrangement only, and it does not cover radii that are spacelike at their own angle 2πk/m but would not be at 2π/m, a circle displaced in time, or radii that are not horizontal at the centre. Section 11 treats the first and the third case for opposite times, and never a displaced circle.
- **No evidence for the general case.** The symmetry excludes from the start the mechanism of the violations described in the two related repositories below, surfaces that cross at different times.
- **The boundary slice** is smooth in Theorem 1. Slices with a cone point at the centre of the sectors are not covered by it. Section 11 allows them for some pairs of radii, under hypotheses; Section 12 does not. For equal times on such slices in the vacuum of AdS4 see Theorem 20 of [quantavane-hrt-inequality-map](https://github.com/arhancanli/quantavane-hrt-inequality-map).
- **Vacuum AdS and static black holes** do not obey the generic condition that is usual in Wall's theorem. There the result rests on a further assumption: the slices on which the maximin values are reached are smooth and spacelike.

## What was known
- m = 3 is monogamy of mutual information, proved by A. C. Wall ([arXiv:1211.3494](https://arxiv.org/abs/1211.3494), Theorem 19), whose method is used throughout.
- D = 3 with a simply connected bulk: stronger results, without symmetry, by B. Czech and X. Dong ([arXiv:1905.03787](https://arxiv.org/abs/1905.03787)). The topology of a cylinder, and an error in the proof for other topologies: B. Grado-White, G. Grimaldi, M. Headrick, V. Hubeny ([arXiv:2407.07165](https://arxiv.org/abs/2407.07165)). The same paper shows that a region invariant under a finite group of isometries has an invariant HRT surface (Corollary B.3).
- Large regions at late times in collapsing black branes: N. Bao and M. Mezei ([arXiv:1811.00019](https://arxiv.org/abs/1811.00019)) show that the static inequalities remain valid at leading order, not only for regions at one constant time. At very late times the leading part saturates these inequalities. Section 12 treats discs of a fixed size, but only wedges of a disc and special times.
- Tests in three bulk dimensions: J. Erdmenger, D. Fernandez, M. Flory, E. Megias, A.-K. Straub and P. Witkowski ([arXiv:1705.04696](https://arxiv.org/abs/1705.04696)); R. J. Caginalp ([arXiv:1905.00544](https://arxiv.org/abs/1905.00544)).
- Cutting and folding at a mirror in static states: M. Headrick ([arXiv:1312.6717](https://arxiv.org/abs/1312.6717), Section 5.7). Inequalities from reflection positivity: H. Casini ([arXiv:1004.4599](https://arxiv.org/abs/1004.4599)) for Rényi entropies of integer index; for entanglement entropies and minimal surfaces, with cases in which they fail, H. Casini and M. Huerta ([arXiv:1203.4007](https://arxiv.org/abs/1203.4007)).
- That a common slice is enough for a static proof is Wall's method; see also M. Rota and S. Weinberg ([arXiv:1712.10004](https://arxiv.org/abs/1712.10004)) and A. Mishra and A. Senthilkumar ([github.com/anshM123/MAJOR](https://github.com/anshM123/MAJOR)).
- We have not found Theorem 1 for D >= 4 and m >= 5 in the literature. The paper says where we searched and where not. For Section 10 a small search by title was made on 24 December 2026, for Section 11 one on 25 December 2026, for Section 12 one on 26 December 2026; they found nothing, and their gaps are listed there too.

Related repositories: [a static inequality that fails near a null plane](https://github.com/arhancanli/quantavane-hrt-entropy-cone-violation), [which inequalities fail in this way](https://github.com/arhancanli/quantavane-hrt-inequality-map), [five wedges at different times in the vacuum of AdS4](https://github.com/arhancanli/quantavane-hrt-five-wedges), which goes further than Section 11 for radii that are not too steep, and [regions with a common symmetry](https://github.com/arhancanli/quantavane-symmetric-entropy-inequalities).

## Programs
`programs/mirror_lemma_ads3.py` tests the statement on mirror images in the vacuum of AdS3, where the condition for two geodesics to have timelike related points is a closed formula, for random regions with end points at different times. Two controls must find timelike pairs: without the condition on the region, and with rotations instead of mirrors. It also checks the counting step of the proof in integers. It is a test, not part of a proof. A bulk that depends on time was not tested.

`programs/two_cuts_ads3.py` tests the analogue in AdS3 of the inequality for each j of Section 10, for random gaps and times (9000 cases, none below zero up to rounding). As a control the symmetry of the gaps is broken; then 444 of 1000 values are below zero. It tests the inequality in another dimension, not the proof. Section 11 has no program.

`programs/angle_count.py` checks the counting in the proof of Theorem 11 for random angles, and for the examples after Theorem 13 that each pair of radii is in one of the cases of the theorem. Exact fractions, with controls. It is not part of a proof.

    cd programs && ./run_and_check.sh python3 mirror_lemma_ads3.py
    ./run_and_check.sh python3 two_cuts_ads3.py
    ./run_and_check.sh python3 angle_count.py

## Changes in version 2.0
Section 12 with Theorems 11, 12 and 13, the program `angle_count.py` and five references are added, and sentences that point to them. The abstract is rewritten. The theorems, proofs and numbers of version 1.2 are unchanged, except for two wordings in proofs. Pointers to our preprint on five wedges are added; for the vacuum of AdS4 it covers more times than Section 11.

## Status
Not peer reviewed, and nobody outside the project has checked it. The proofs have not been formalized in a proof assistant. AI tools were used for assistance in all parts of this work: finding and writing the proofs, the programs, the literature search, the internal checks and the text. The author takes responsibility for the content.

## Licence
Copyright (c) 2026 Arhan Canli (Quantavane). Text: CC BY 4.0 (`LICENSE`). Programs: MIT (`LICENSE-CODE`).
