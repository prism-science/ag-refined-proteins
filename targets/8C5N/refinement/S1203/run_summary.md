# Final model: 8.a

Lineage: 0.a -> 1.g -> 1.g2 -> 2.b -> 3.b2 -> 3.b6 -> 4.a -> 5.d -> 5.d2 -> 6.b -> 6.b2 -> 7.a -> 8.a

| | deposited (0.a) | final |
|---|---|---|
| R-work | 6.12% | 5.88% |
| R-free | 8.81% | 8.64% |
| gap | 2.69% | 2.76% |
| clashscore | 0.30 | 0.37 |

## Coordinator summary

Final model 8.a: model 7.a (a no-change whole-model refinement that held the line) with the 100 waters below occupancy 0.02 removed by the hygiene and no refinement after it. Start model 0.a: R-free 8.81 %, gap 2.69 %, wE 164, clashscore 0.30, bond/angle RMSZ 0.45/0.66, rotamer outliers 0.69 %. Final 8.a: R-free 8.64 %, gap 2.76 %, wE 162, clashscore 0.37, bond/angle RMSZ 0.44/0.65, rotamer outliers 0.69 %; flat-mask R-free 8.88 % to 8.74 %. The gains came from:
- the 110 shared waters made one water per conformer (R-free -0.04 % against control 1.a);
- Lys185 conformer E moved onto B's rotamer (RSR of E 0.29 to 0.23);
- Ser210-Gly211 at total occupancy 0.8, the disordered C-terminus (gap -0.04 % against control 5.c);
- the distal side-chain atoms of Lys97, Arg132, Glu155 and Arg173 at occupancy 0.8 (R-free -0.04 % and gap -0.03 % against control 6.a).
Against that, the gap is 0.07 % wider than in 0.a (within the operator's 0.15 % for the unshare) and the clashscore is one clash higher. Untangler, weight changes (wc 0.8, wu 0.35, clash weight 300), water picks and the Coot refits gave no gain. The hygiene worker could not confirm that every remaining water is at or above occupancy 0.02, so check that before release.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 6.05% (-0.06%) Rfree 8.78% (-0.03%) wE 167.40 (+2.95) | R-free 8.78 % holds; control
0.a   --solvent----------> 1.c3    REJ | Rwork 6.05% (-0.06%) Rfree 8.78% (-0.03%) wE 167.40 (+2.95) | No edit; same as control 1.a
0.a   --refinement-------> 1.b     REJ | Rwork 6.12% (+0.01%) Rfree 8.83% (+0.02%) wE 161.76 (-2.69) | R-free +0.05 % vs control 1.a
0.a   --connectivity-----> 1.d     ACC | Rwork 6.56% (+0.45%) Rfree 9.08% (+0.27%) wE 536.26 (+371.81) | Candidate; needs recipe refinement
1.d   --refinement-------> 2.a     REJ | Rwork 6.15% (-0.41%) Rfree 8.80% (-0.28%) wE 181.30 (-354.96) | wE 181 vs 167 for control 1.a
0.a   --toolsmith--------> 1.g      v  | Rwork 6.11% (-0.00%) Rfree 8.81% (+0.00%) wE 165.86 (+1.41) |
1.g   --toolsmith--------> 1.g2    ACC | Rwork 6.01% (-0.10%) Rfree 8.74% (-0.07%) wE 160.41 (-5.45) | R-free 8.74 % vs 8.78 % control 1.a
0.a   --toolsmith--------> 1.g     ACC | Rwork 6.11% (-0.00%) Rfree 8.81% (+0.00%) wE 165.86 (+1.41) | Unrefined parent of accepted 1.g2
0.a   --rotamer_finder---> 1.f      v  | Rwork 6.12% (-0.00%) Rfree 8.80% (-0.01%) wE 164.39 (-0.06) |
1.f   --rotamer_finder---> 1.f5    REJ | Rwork 6.12% (+0.00%) Rfree 8.81% (+0.00%) wE 164.34 (-0.06) | Neutral; residue geometry worse
1.f   --rotamer_finder---> 1.f4    REJ | Rwork 6.14% (+0.03%) Rfree 8.83% (+0.03%) wE 180.38 (+15.98) | wE 180 vs 165; R-free +0.03 %
0.a   --rotamer_finder---> 1.f3    REJ | Rwork 6.11% (-0.00%) Rfree 8.80% (-0.00%) wE 165.69 (+1.24) | Local control only; no edit
1.f   --rotamer_finder---> 1.f2    REJ | Rwork 6.11% (-0.00%) Rfree 8.80% (-0.00%) wE 165.76 (+1.36) | Neutral vs local control 1.f3
0.a   --rotamer_finder---> 1.f     REJ | Rwork 6.12% (-0.00%) Rfree 8.80% (-0.01%) wE 164.39 (-0.06) | Unrefined Coot edit; children no gain
0.a   --rotamer_finder---> 1.e9     v  | Rwork 6.12% (+0.01%) Rfree 8.81% (+0.00%) wE 163.86 (-0.59) |
1.e9  --rotamer_finder---> 1.e10   REJ | Rwork 6.13% (+0.00%) Rfree 8.81% (-0.00%) wE 164.25 (+0.39) | Null: no outlier cured, R-free same
0.a   --rotamer_finder---> 1.e9    REJ | Rwork 6.12% (+0.01%) Rfree 8.81% (+0.00%) wE 163.86 (-0.59) | Unrefined edit; child null
0.a   --rotamer_finder---> 1.e8    REJ | Rwork 6.13% (+0.01%) Rfree 8.82% (+0.01%) wE 164.96 (+0.51) | Local control only
0.a   --rotamer_finder---> 1.e3     v  | Rwork 6.12% (+0.00%) Rfree 8.81% (-0.00%) wE 164.05 (-0.40) |
1.e3  --rotamer_finder---> 1.e6     v  | Rwork 6.18% (+0.07%) Rfree 8.84% (+0.03%) wE 196.28 (+32.23) |
1.e6  --rotamer_finder---> 1.e7    REJ | Rwork 6.13% (-0.05%) Rfree 8.81% (-0.03%) wE 165.22 (-31.06) | No gain vs control 1.e8
1.e3  --rotamer_finder---> 1.e6    REJ | Rwork 6.18% (+0.07%) Rfree 8.84% (+0.03%) wE 196.28 (+32.23) | Unrefined swap; wE 196
0.a   --rotamer_finder---> 1.e3    REJ | Rwork 6.12% (+0.00%) Rfree 8.81% (-0.00%) wE 164.05 (-0.40) | Unrefined Coot edit; no gain
0.a   --rotamer_finder---> 1.e     REJ | Rwork 6.12% (+0.00%) Rfree 8.81% (+0.00%) wE 164.27 (-0.18) | Unrefined Coot edit; no gain
1.g2  --refinement-------> 2.d     REJ | Rwork 6.00% (-0.01%) Rfree 8.74% (-0.00%) wE 163.66 (+3.25) | Gap not narrower; wE +3
1.g2  --solvent----------> 2.c     REJ | Rwork 5.94% (-0.07%) Rfree 8.73% (-0.02%) wE 159.14 (-1.27) | Gap +0.06 %, R-free same
1.g2  --refinement-------> 2.b     ACC | Rwork 5.94% (-0.07%) Rfree 8.73% (-0.02%) wE 159.14 (-1.27) | R-free 8.73 % holds; stability control
2.b   --refinement-------> 3.a     REJ | Rwork 5.91% (-0.03%) Rfree 8.72% (-0.00%) wE 160.60 (+1.45) | Gap +0.02, clash 0.37 vs 0.24
1.g2  --solvent----------> 2.f      v  | Rwork 6.02% (+0.01%) Rfree 8.75% (+0.01%) wE 160.41 (+0.00) |
2.f   --solvent----------> 2.f2    REJ | Rwork 5.94% (-0.07%) Rfree 8.73% (-0.02%) wE 160.71 (+0.30) | Neutral vs control 2.b; wE, clash up
1.g2  --toolsmith--------> 2.g      v  | Rwork 6.05% (+0.03%) Rfree 8.76% (+0.02%) wE 165.85 (+5.44) |
2.g   --toolsmith--------> 2.g2    REJ | Rwork 5.98% (-0.07%) Rfree 8.73% (-0.03%) wE 161.40 (-4.45) | OXT in negative density; RSCC down
1.g2  --toolsmith--------> 2.g3    REJ | Rwork 5.94% (-0.07%) Rfree 8.73% (-0.02%) wE 159.14 (-1.27) | Duplicate of control 2.b
1.g2  --toolsmith--------> 2.g     REJ | Rwork 6.05% (+0.03%) Rfree 8.76% (+0.02%) wE 165.85 (+5.44) | Unrefined OXT edit; no gain
1.g2  --rotamer_finder---> 2.e4     v  | Rwork 6.12% (+0.11%) Rfree 8.83% (+0.09%) wE 159.56 (-0.85) |
2.e4  --rotamer_finder---> 2.e6     v  | Rwork 6.34% (+0.22%) Rfree 8.97% (+0.14%) wE 159.35 (-0.22) |
2.e6  --rotamer_finder---> 2.e7    REJ | Rwork 6.04% (-0.30%) Rfree 8.76% (-0.21%) wE 161.05 (+1.70) | Equal to local control 2.e5; wE +0.3
2.e4  --rotamer_finder---> 2.e6    REJ | Rwork 6.34% (+0.22%) Rfree 8.97% (+0.14%) wE 159.35 (-0.22) | Unrefined; R-free 8.97 %
1.g2  --rotamer_finder---> 2.e5    REJ | Rwork 6.04% (+0.03%) Rfree 8.76% (+0.02%) wE 160.77 (+0.36) | Local control only
1.g2  --rotamer_finder---> 2.e4    REJ | Rwork 6.12% (+0.11%) Rfree 8.83% (+0.09%) wE 159.56 (-0.85) | Unrefined; R-free 8.83 %
1.g2  --rotamer_finder---> 2.e      v  | Rwork 6.01% (+0.00%) Rfree 8.76% (+0.02%) wE 170.35 (+9.94) |
2.e   --rotamer_finder---> 2.e3    REJ | Rwork 6.02% (+0.01%) Rfree 8.76% (-0.00%) wE 162.61 (-7.75) | wE 163 vs 162 local control
1.g2  --rotamer_finder---> 2.e2    REJ | Rwork 6.02% (+0.01%) Rfree 8.75% (+0.01%) wE 161.82 (+1.41) | Local control only
1.g2  --rotamer_finder---> 2.e     REJ | Rwork 6.01% (+0.00%) Rfree 8.76% (+0.02%) wE 170.35 (+9.94) | Unrefined; wE 170
1.g2  --rotamer_finder---> 2.e8    REJ | Rwork 6.01% (+0.00%) Rfree 8.74% (+0.00%) wE 160.41 (+0.00) | No change vs 1.g2
1.g2  --rotamer_finder---> 2.e9    REJ | Rwork 6.03% (+0.02%) Rfree 8.75% (+0.01%) wE 161.42 (+1.01) | Local control only
1.g2  --solvent----------> 2.f     REJ | Rwork 6.02% (+0.01%) Rfree 8.75% (+0.01%) wE 160.41 (+0.00) | Unrefined pick; child no gain
2.b   --rotamer_finder---> 3.b2     v  | Rwork 5.95% (+0.01%) Rfree 8.73% (+0.00%) wE 173.13 (+13.98) |
3.b2  --rotamer_finder---> 3.b6    ACC | Rwork 5.97% (+0.02%) Rfree 8.72% (-0.00%) wE 159.68 (-13.44) | Candidate; RSR of E 0.283 to 0.224
2.b   --rotamer_finder---> 3.b7    REJ | Rwork 5.97% (+0.03%) Rfree 8.73% (-0.00%) wE 161.34 (+2.20) | Local control only
3.b2  --rotamer_finder---> 3.b4     v  | Rwork 5.97% (+0.02%) Rfree 8.75% (+0.02%) wE 198.80 (+25.67) |
3.b4  --rotamer_finder---> 3.b5    REJ | Rwork 5.97% (+0.00%) Rfree 8.72% (-0.02%) wE 161.42 (-37.39) | wE 161 vs 3.b6 160; Ile111 swap no gain
3.b2  --rotamer_finder---> 3.b4    REJ | Rwork 5.97% (+0.02%) Rfree 8.75% (+0.02%) wE 198.80 (+25.67) | Unrefined; wE 199
2.b   --rotamer_finder---> 3.b     REJ | Rwork 5.94% (+0.00%) Rfree 8.73% (-0.00%) wE 159.14 (-0.00) | No change vs 2.b
2.b   --rotamer_finder---> 3.b2    ACC | Rwork 5.95% (+0.01%) Rfree 8.73% (+0.00%) wE 173.13 (+13.98) | Unrefined parent of candidate 3.b6
2.b   --refinement-------> 3.d     ACC | Rwork 5.92% (-0.02%) Rfree 8.71% (-0.01%) wE 161.58 (+2.43) | R-free 8.71 % holds; control
3.b6  --refinement-------> 4.a     ACC | Rwork 5.92% (-0.05%) Rfree 8.70% (-0.02%) wE 162.55 (+2.87) | Lys185 E RSR 0.289->0.229, R-free holds
2.b   --toolsmith--------> 3.c2     v  | Rwork 5.96% (+0.02%) Rfree 8.72% (-0.01%) wE 159.14 (+0.00) |
3.c2  --toolsmith--------> 3.c5    ACC | Rwork 5.92% (-0.04%) Rfree 8.69% (-0.03%) wE 162.48 (+3.33) | FoFc at 210-211 flatter; R-free holds
2.b   --toolsmith--------> 3.c      v  | Rwork 5.95% (+0.01%) Rfree 8.72% (-0.01%) wE 159.14 (+0.00) |
3.c   --toolsmith--------> 3.c4    REJ | Rwork 5.92% (-0.02%) Rfree 8.70% (-0.01%) wE 160.63 (+1.48) | Weaker than 3.c5 (gap 2.78)
2.b   --toolsmith--------> 3.c2    ACC | Rwork 5.96% (+0.02%) Rfree 8.72% (-0.01%) wE 159.14 (+0.00) | Unrefined parent of 3.c5
2.b   --toolsmith--------> 3.c     REJ | Rwork 5.95% (+0.01%) Rfree 8.72% (-0.01%) wE 159.14 (+0.00) | Unrefined; weaker variant
2.b   --toolsmith--------> 3.c3    REJ | Rwork 6.00% (+0.06%) Rfree 8.72% (-0.00%) wE 159.14 (+0.00) | Unrefined; x0.65 no better
4.a   --refinement-------> 5.c     ACC | Rwork 5.88% (-0.04%) Rfree 8.70% (+0.00%) wE 157.92 (-4.63) | R-free 8.70 % holds; control
4.a   --toolsmith--------> 5.d      v  | Rwork 5.93% (+0.02%) Rfree 8.68% (-0.02%) wE 162.55 (+0.00) |
5.d   --toolsmith--------> 5.d2    ACC | Rwork 5.90% (-0.04%) Rfree 8.68% (-0.00%) wE 159.88 (-2.67) | Gap 2.78 vs 2.82 control 5.c
4.a   --toolsmith--------> 5.d     ACC | Rwork 5.93% (+0.02%) Rfree 8.68% (-0.02%) wE 162.55 (+0.00) | Unrefined parent of 5.d2
4.a   --rotamer_finder---> 5.b2     v  | Rwork 5.94% (+0.03%) Rfree 8.72% (+0.02%) wE 186.79 (+24.25) |
5.b2  --rotamer_finder---> 5.b3     v  | Rwork 5.98% (+0.03%) Rfree 8.75% (+0.03%) wE 209.98 (+23.19) |
5.b3  --rotamer_finder---> 5.b4    REJ | Rwork 5.94% (-0.04%) Rfree 8.71% (-0.05%) wE 164.48 (-45.50) | RSCC down at both; wE +1 vs control
5.b2  --rotamer_finder---> 5.b6    REJ | Rwork 5.93% (-0.01%) Rfree 8.71% (-0.01%) wE 164.43 (-22.37) | wE 164.4 vs 163.3 control
4.a   --rotamer_finder---> 5.b5    REJ | Rwork 5.92% (+0.00%) Rfree 8.70% (-0.00%) wE 163.85 (+1.30) | Equal to control 5.b
5.b2  --rotamer_finder---> 5.b3    REJ | Rwork 5.98% (+0.03%) Rfree 8.75% (+0.03%) wE 209.98 (+23.19) | Unrefined swap
4.a   --rotamer_finder---> 5.b2    REJ | Rwork 5.94% (+0.03%) Rfree 8.72% (+0.02%) wE 186.79 (+24.25) | Unrefined swap
4.a   --rotamer_finder---> 5.b     REJ | Rwork 5.93% (+0.02%) Rfree 8.70% (+0.00%) wE 163.34 (+0.79) | Local control only
3.c3  --toolsmith--------> 3.c6    REJ | Rwork 5.95% (-0.05%) Rfree 8.71% (-0.01%) wE 161.12 (+1.97) | x0.65 weaker than x0.8 (3.c5)
5.d2  --refinement-------> 6.a     ACC | Rwork 5.89% (-0.00%) Rfree 8.69% (+0.01%) wE 158.05 (-1.83) | R-free 8.69 % holds; control
5.d2  --toolsmith--------> 6.b      v  | Rwork 5.93% (+0.04%) Rfree 8.64% (-0.03%) wE 159.88 (+0.00) |
6.b   --toolsmith--------> 6.b2    ACC | Rwork 5.88% (-0.05%) Rfree 8.65% (+0.00%) wE 157.54 (-2.34) | R-free 8.65 vs 8.69, gap 2.76 vs 2.79
5.d2  --toolsmith--------> 6.b     ACC | Rwork 5.93% (+0.04%) Rfree 8.64% (-0.03%) wE 159.88 (+0.00) | Unrefined parent of 6.b2
4.a   --rotamer_finder---> 5.a3    REJ | Rwork 5.94% (+0.03%) Rfree 8.71% (+0.01%) wE 162.45 (-0.10) | Local refine only; line moved on
4.a   --rotamer_finder---> 5.a4    REJ | Rwork 6.36% (+0.44%) Rfree 8.95% (+0.24%) wE 181.08 (+18.53) | Unrefined; R-free 8.95 %
4.a   --rotamer_finder---> 5.a5    REJ | Rwork 6.13% (+0.22%) Rfree 8.87% (+0.17%) wE 234.71 (+72.16) | Unrefined jitter; wE 235
5.a4  --rotamer_finder---> 5.a6    REJ | Rwork 5.94% (-0.42%) Rfree 8.71% (-0.24%) wE 162.54 (-18.54) | Clash stays; equal to control
5.a5  --rotamer_finder---> 5.a7    REJ | Rwork 5.94% (-0.19%) Rfree 8.71% (-0.16%) wE 162.48 (-72.23) | Clash stays; equal to control
4.a   --rotamer_finder---> 5.a8    REJ | Rwork 5.94% (+0.03%) Rfree 8.71% (+0.01%) wE 162.17 (-0.38) | Local only; clash not cured
6.b2  --refinement-------> 7.a     ACC | Rwork 5.87% (-0.01%) Rfree 8.62% (-0.02%) wE 161.58 (+4.04) | R-free 8.62 % holds; control
7.a   --solvent----------> 8.a     ACC | Rwork 5.88% (+0.01%) Rfree 8.64% (+0.02%) wE 161.57 (-0.01) | Hygiene; R-free 8.64 % within noise
6.b2  --toolsmith--------> 7.b      v  | Rwork 5.88% (+0.00%) Rfree 8.68% (+0.03%) wE 157.54 (+0.00) |
7.b   --toolsmith--------> 7.b2    REJ | Rwork 5.84% (-0.04%) Rfree 8.64% (-0.04%) wE 156.80 (-0.74) | Gap 2.80 vs 2.75 for control 7.a
6.b2  --toolsmith--------> 7.b     REJ | Rwork 5.88% (+0.00%) Rfree 8.68% (+0.03%) wE 157.54 (+0.00) | Unrefined; child no gain
```
