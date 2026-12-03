# Final model: 6.e9

Lineage: 0.a -> 1.e4 -> 1.e6 -> 2.e -> 3.b -> 4.a -> 4.a2 -> 5.a2 -> 5.a5 -> 6.e -> 6.e2 -> 6.e3 -> 6.e4 -> 6.e5 -> 6.e7 -> 6.e8 -> 6.e9

| | deposited (0.a) | final |
|---|---|---|
| R-work | 10.89% | 8.89% |
| R-free | 12.35% | 10.37% |
| gap | 1.46% | 1.48% |
| clashscore | 0.47 | 0.53 |

## Coordinator summary

Final model 6.e9 (the ladder model 6.e8 after hygiene, with the solvent field remade and one whole-model refinement at the line settings wc 1.2, wu 2.0, clash 360, riding hydrogens). Start 0.a: R-free 12.35%, gap 1.46%, wE 435, clashscore 0.47, bond/angle RMSZ 0.36/0.66, rotamer outliers 0.22%, Rama outliers 0. Final 6.e9: R-free 10.37% (flat mask 11.43% vs 13.00%), gap 1.48%, wE 453, clashscore 0.53, bond/angle RMSZ 0.30/0.63, rotamer outliers 0.75%, Rama outliers 0. The gains came from lowering the occupancies of four Zn ions (-0.5%) and two Cl ions in the Zn/Cl cluster near His144, from the weights wc 1.2 / wu 2.0 (wE -10% against the control, gap narrower), from water hygiene, and from the three-round water ladder (+270 water copies, -1.03% against its control). Points against: the gap is 0.02% wider than at the start and 0.13% wider than 6.b; wE is 18 higher than at the start; rotamer outliers rose from 0.22% to 0.75%. Open for the operator: the plain refine_waters control 6.e10 gave 10.43%, so the field's share is within noise; prune_waters was not run, for lack of time; the Zn/Cl cluster still has unexplained +10 to +15 sigma peaks; and CL 196 (2.06 A from ZN 194) has an uncertain identity and occupancy. Untangler crashed on this target.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 10.73% (-0.16%) Rfree 12.26% (-0.09%) wE 447.66 (+12.39) | control; R-free holds
0.a   --refinement-------> 1.b     REJ | Rwork 10.70% (-0.19%) Rfree 12.21% (-0.14%) wE 501.89 (+66.63) | wE +12% vs control 1.a
0.a   --refinement-------> 1.c2    ACC | Rwork 10.82% (-0.07%) Rfree 12.26% (-0.09%) wE 466.98 (+31.72) | gap 1.44% vs 1.53% control, R-free same
0.a   --solvent----------> 1.d      v  | Rwork 10.89% (+0.00%) Rfree 12.35% (+0.00%) wE 435.47 (+0.21) |
1.d   --solvent----------> 1.d3    ACC | Rwork 10.66% (-0.23%) Rfree 12.21% (-0.14%) wE 449.71 (+14.24) | R-free held vs 1.a; 1171 fewer waters
0.a   --toolsmith--------> 1.e4     v  | Rwork 10.90% (+0.01%) Rfree 12.25% (-0.10%) wE 435.26 (+0.00) |
1.e4  --toolsmith--------> 1.e6    ACC | Rwork 10.33% (-0.57%) Rfree 11.74% (-0.51%) wE 450.51 (+15.25) | R-free -0.52% vs control 1.a
0.a   --refinement-------> 1.g     ACC | Rwork 10.82% (-0.07%) Rfree 12.34% (-0.01%) wE 386.09 (-49.17) | wE -14% vs control 1.a
1.e6  --refinement-------> 2.c     ACC | Rwork 10.16% (-0.16%) Rfree 11.61% (-0.13%) wE 455.53 (+5.02) | R-free -0.13% vs parent 1.e6
1.e6  --refinement-------> 2.e     ACC | Rwork 10.24% (-0.09%) Rfree 11.66% (-0.08%) wE 421.05 (-29.46) | wE -29, R-free -0.08% vs 1.e6
1.e6  --refinement-------> 2.f     ACC | Rwork 10.08% (-0.25%) Rfree 11.57% (-0.17%) wE 458.71 (+8.20) | control; R-free -0.17% vs 1.e6
1.e6  --solvent----------> 2.b      v  | Rwork 10.33% (+0.00%) Rfree 11.74% (+0.00%) wE 450.54 (+0.03) |
2.b   --solvent----------> 2.b2    ACC | Rwork 10.05% (-0.28%) Rfree 11.57% (-0.17%) wE 453.25 (+2.71) | R-free = control 2.f, 1176 fewer waters
0.a   --rotamer_finder---> 1.f4     v  | Rwork 10.95% (+0.06%) Rfree 12.41% (+0.06%) wE 441.08 (+5.82) |
1.f4  --rotamer_finder---> 1.f5     v  | Rwork 10.90% (-0.05%) Rfree 12.36% (-0.05%) wE 433.24 (-7.84) |
1.f5  --rotamer_finder---> 1.f7     v  | Rwork 10.90% (+0.00%) Rfree 12.35% (-0.00%) wE 437.67 (+4.43) |
1.f7  --rotamer_finder---> 1.f8    REJ | Rwork 10.82% (-0.08%) Rfree 12.33% (-0.03%) wE 436.85 (-0.82) | local geometry worse, R-free equal
2.e   --refinement-------> 3.b     ACC | Rwork 10.20% (-0.04%) Rfree 11.60% (-0.06%) wE 412.49 (-8.56) | wE -10%, gap -0.09% vs control 2.f
2.e   --rotamer_finder---> 3.a      v  | Rwork 10.29% (+0.06%) Rfree 11.67% (+0.01%) wE 424.02 (+2.96) |
3.a   --rotamer_finder---> 3.a3    ACC | Rwork 10.24% (-0.05%) Rfree 11.66% (-0.01%) wE 420.40 (-3.61) | one fewer Rama outlier, rest equal
1.e6  --toolsmith--------> 2.d11    v  | Rwork 10.34% (+0.01%) Rfree 11.75% (+0.01%) wE 450.51 (+0.00) |
2.d11 --toolsmith--------> 2.d12   ACC | Rwork 10.06% (-0.29%) Rfree 11.51% (-0.24%) wE 462.70 (+12.19) | R-free -0.06%, clash -0.4 vs 2.f
3.b   --solvent----------> 4.a      v  | Rwork 10.20% (+0.00%) Rfree 11.60% (+0.00%) wE 412.71 (+0.23) |
4.a   --solvent----------> 4.a2    ACC | Rwork 10.12% (-0.08%) Rfree 11.49% (-0.11%) wE 424.92 (+12.20) | R-free -0.10%, 1186 fewer waters
2.b2  --rotamer_finder---> 3.c      v  | Rwork 10.07% (+0.02%) Rfree 11.60% (+0.04%) wE 466.95 (+13.70) |
3.c   --rotamer_finder---> 3.c3     v  | Rwork 10.00% (-0.07%) Rfree 11.53% (-0.08%) wE 451.93 (-15.02) |
3.c3  --rotamer_finder---> 3.c7    REJ | Rwork 10.00% (-0.01%) Rfree 11.52% (-0.01%) wE 450.85 (-1.08) | equal to worker's own control 3.c2
4.a2  --refinement-------> 5.c     ACC | Rwork 10.07% (-0.06%) Rfree 11.45% (-0.05%) wE 435.10 (+10.19) | control; R-free holds on re-refinement
4.a2  --rotamer_finder---> 5.b     ACC | Rwork 10.12% (-0.00%) Rfree 11.50% (+0.01%) wE 418.98 (-5.94) | rotamer outliers 0.645->0.430%, wE -6
4.a2  --toolsmith--------> 5.a2     v  | Rwork 10.13% (+0.01%) Rfree 11.50% (+0.01%) wE 424.92 (+0.00) |
5.a2  --toolsmith--------> 5.a5    ACC | Rwork 10.09% (-0.04%) Rfree 11.45% (-0.05%) wE 424.35 (-0.56) | wE -11, clash 0.47 vs 0.9, R-free = 5.a4
5.a5  --refinement-------> 6.b     ACC | Rwork 10.05% (-0.04%) Rfree 11.40% (-0.05%) wE 437.40 (+13.05) | R-free holds on re-refinement (11.40%)
5.b   --refinement-------> 6.a     ACC | Rwork 10.07% (-0.05%) Rfree 11.47% (-0.04%) wE 429.63 (+10.66) | control; R-free holds (11.47%)
5.b   --toolsmith--------> 6.c      v  | Rwork 10.13% (+0.01%) Rfree 11.51% (+0.01%) wE 418.98 (+0.00) |
6.c   --toolsmith--------> 6.c2    ACC | Rwork 10.09% (-0.04%) Rfree 11.47% (-0.04%) wE 417.00 (-1.98) | wE -13, clash 0.47 vs 0.88 (6.a)
5.a5  --solvent----------> 6.d3     v  | Rwork 10.09% (+0.00%) Rfree 11.45% (+0.00%) wE 424.35 (+0.00) |
6.d3  --solvent----------> 6.d5    ACC | Rwork 10.06% (-0.03%) Rfree 11.42% (-0.03%) wE 437.86 (+13.51) | R-free = 6.b, 6 fewer waters
5.a5  --solvent----------> 6.e      v  | Rwork 10.50% (+0.41%) Rfree 11.81% (+0.36%) wE 430.56 (+6.21) |
6.e   --solvent----------> 6.e2     v  | Rwork 9.81% (-0.69%) Rfree 11.12% (-0.69%) wE 439.92 (+9.36) |
6.e2  --solvent----------> 6.e3     v  | Rwork 10.35% (+0.54%) Rfree 11.44% (+0.32%) wE 449.68 (+9.77) |
6.e3  --solvent----------> 6.e4     v  | Rwork 9.41% (-0.94%) Rfree 10.75% (-0.69%) wE 449.21 (-0.47) |
6.e4  --solvent----------> 6.e5     v  | Rwork 9.98% (+0.57%) Rfree 11.38% (+0.63%) wE 480.34 (+31.13) |
6.e5  --solvent----------> 6.e7     v  | Rwork 9.05% (-0.93%) Rfree 10.42% (-0.95%) wE 453.24 (-27.11) |
6.e7  --solvent----------> 6.e8     v  | Rwork 9.05% (+0.00%) Rfree 10.42% (-0.00%) wE 453.29 (+0.05) |
6.e8  --solvent----------> 6.e9    ACC | Rwork 8.89% (-0.17%) Rfree 10.37% (-0.05%) wE 453.13 (-0.16) | R-free -1.03% vs control 6.d2
```
