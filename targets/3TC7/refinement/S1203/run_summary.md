# Final model: 5.a

Lineage: 0.a -> 1.b -> 1.b2 -> 2.c -> 3.c -> 4.b2 -> 5.a

| | deposited (0.a) | final |
|---|---|---|
| R-work | 9.48% | 9.43% |
| R-free | 13.60% | 13.56% |
| gap | 4.12% | 4.13% |
| clashscore | 0.08 | 0.16 |

## Coordinator summary

Final model 5.a is the start model refined as a whole with a lower ADP weight and clash weight (wu 6, clash weight 200), then tighter geometry (wc 3.0); a further refinement with no change (6.a: 13.55 %, gap 4.15 %, wE 167) shows it holds, and the hygiene check found no water of near-zero occupancy. Start 0.a → final 5.a: R-free 13.60 % → 13.56 %; gap 4.12 % → 4.13 %; wE 177 → 166; clashscore 0.08 → 0.16; bond/angle RMSZ 0.28/0.57 → 0.24/0.53, rotamer outliers 1.22 % → 1.22 %, flat-mask R-free 15.62 % → 15.54 %. Did not hold: the Untangler reconnection (its flat-mask gain vanished after a third refinement), the per-conformer rotamer and Coot regularisation edits (Lys6, Glu220, Asn161, Leu80, Glu188, Phe81 D, Glu51-Tyr52, Asn164 flip), the ligand reorientation (already at best fit), water sharing and water picking; wu 4 lowers R-free a further 0.1-0.2 % but widens the gap by 0.1-0.15 %.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 9.48% (+0.00%) Rfree 13.61% (+0.01%) wE 176.62 (-0.49) | R-free 13.61% holds; control
0.a   --solvent----------> 1.c2    REJ | Rwork 9.48% (+0.00%) Rfree 13.61% (+0.01%) wE 176.62 (-0.49) | No change; duplicate of control 1.a
0.a   --toolsmith--------> 1.e      v  | Rwork 9.49% (+0.00%) Rfree 13.60% (-0.00%) wE 177.10 (+0.00) |
1.e   --toolsmith--------> 1.e2    ACC | Rwork 9.52% (+0.04%) Rfree 13.60% (+0.00%) wE 176.28 (-0.82) | Gap 4.08% vs 4.12% (control 1.a)
0.a   --connectivity-----> 1.d     ACC | Rwork 10.11% (+0.63%) Rfree 14.22% (+0.62%) wE 872.62 (+695.52) | Candidate; needs run-recipe refinement
0.a   --refinement-------> 1.b      v  | Rwork 9.43% (-0.05%) Rfree 13.57% (-0.03%) wE 175.52 (-1.58) |
1.b   --refinement-------> 1.b2    ACC | Rwork 9.17% (-0.26%) Rfree 13.42% (-0.14%) wE 176.18 (+0.65) | R-free 13.42% vs 13.61% (control 1.a)
0.a   --refinement-------> 1.b     ACC | Rwork 9.43% (-0.05%) Rfree 13.57% (-0.03%) wE 175.52 (-1.58) | R-free 13.57% vs 13.61%, wE 175.5
1.d   --refinement-------> 2.a     ACC | Rwork 9.39% (-0.72%) Rfree 13.58% (-0.64%) wE 205.35 (-667.26) | flat-mask R-free 15.20% vs 15.59% (1.a)
1.a   --refinement-------> 2.d     ACC | Rwork 9.34% (-0.15%) Rfree 13.51% (-0.10%) wE 175.66 (-0.95) | R-free 13.51% vs 13.61% (1.a)
1.b2  --refinement-------> 2.b     ACC | Rwork 9.40% (+0.23%) Rfree 13.53% (+0.11%) wE 177.54 (+1.36) | R-free 13.53% vs 13.61% at equal gap
1.b2  --refinement-------> 2.c     ACC | Rwork 9.11% (-0.06%) Rfree 13.38% (-0.04%) wE 177.43 (+1.25) | R-free 13.38% holds at second wu-4 run
0.a   --rotamer_finder---> 1.f6    REJ | Rwork 9.48% (-0.00%) Rfree 13.60% (+0.00%) wE 177.07 (-0.03) | No change; equals parent 0.a
2.c   --refinement-------> 3.c     ACC | Rwork 9.32% (+0.20%) Rfree 13.49% (+0.11%) wE 178.58 (+1.15) | R-free 13.49%, gap 4.17%
2.a   --refinement-------> 3.a     ACC | Rwork 9.46% (+0.07%) Rfree 13.58% (+0.00%) wE 184.94 (-20.42) | wE 185 (205); R-free holds 13.58%
0.a   --rotamer_finder---> 1.g      v  | Rwork 9.51% (+0.03%) Rfree 13.56% (-0.04%) wE 204.71 (+27.61) |
1.g   --rotamer_finder---> 1.g2     v  | Rwork 9.49% (-0.02%) Rfree 13.59% (+0.02%) wE 176.70 (-28.01) |
1.g2  --rotamer_finder---> 1.g6     v  | Rwork 9.49% (+0.01%) Rfree 13.57% (-0.02%) wE 180.44 (+3.74) |
1.g6  --rotamer_finder---> 1.g7    REJ | Rwork 9.49% (-0.00%) Rfree 13.57% (+0.00%) wE 177.00 (-3.44) | R-free -0.02%, noise; Glu188 F worse
3.a   --refinement-------> 4.a     REJ | Rwork 9.36% (-0.10%) Rfree 13.61% (+0.02%) wE 180.68 (-4.26) | Gap 4.25% (+0.12%), R-free no gain
3.c   --solvent----------> 4.b2    ACC | Rwork 9.30% (-0.02%) Rfree 13.49% (-0.00%) wE 179.37 (+0.79) | R-free 13.49% holds; control of 3.c
2.b   --toolsmith--------> 3.d4    ACC | Rwork 9.45% (+0.05%) Rfree 13.57% (+0.04%) wE 176.56 (-0.98) | Control of 2.b; R-free 13.57% (13.53%)
2.a   --rotamer_finder---> 3.b      v  | Rwork 9.39% (+0.00%) Rfree 13.59% (+0.00%) wE 205.47 (+0.11) |
3.b   --rotamer_finder---> 3.b12    v  | Rwork 9.39% (+0.00%) Rfree 13.59% (-0.00%) wE 205.47 (-0.00) |
3.b12 --rotamer_finder---> 3.b13    v  | Rwork 9.40% (+0.01%) Rfree 13.58% (-0.00%) wE 205.95 (+0.48) |
3.b13 --rotamer_finder---> 3.b14    v  | Rwork 9.64% (+0.24%) Rfree 13.74% (+0.16%) wE 215.35 (+9.40) |
3.b14 --rotamer_finder---> 3.b15   REJ | Rwork 9.39% (-0.25%) Rfree 13.60% (-0.15%) wE 192.18 (-23.17) | wE 192 vs 185 for sibling 3.a
3.a   --refinement-------> 4.e     REJ | Rwork 9.52% (+0.06%) Rfree 13.69% (+0.10%) wE 182.61 (-2.33) | R-free 13.69% (+0.10%), flat +0.21%
3.c   --rotamer_finder---> 4.c4     v  | Rwork 9.35% (+0.03%) Rfree 13.53% (+0.04%) wE 201.58 (+23.00) |
4.c4  --rotamer_finder---> 4.c6    REJ | Rwork 9.32% (-0.02%) Rfree 13.52% (-0.01%) wE 185.68 (-15.90) | wE +7.1, clashscore 0.33
4.b2  --refinement-------> 5.a     ACC | Rwork 9.43% (+0.13%) Rfree 13.56% (+0.07%) wE 166.35 (-13.02) | wE 166 vs 179; R-free 13.56%
3.c   --rotamer_finder---> 4.d9     v  | Rwork 9.32% (+0.00%) Rfree 13.49% (+0.00%) wE 176.95 (-1.63) |
4.d9  --rotamer_finder---> 4.d14   REJ | Rwork 9.32% (+0.00%) Rfree 13.49% (+0.00%) wE 176.66 (-0.29) | No edit; local refinement only
5.a   --refinement-------> 6.a     ACC | Rwork 9.40% (-0.02%) Rfree 13.55% (-0.00%) wE 166.94 (+0.59) | R-free 13.55% holds; wE 167
5.a   --refinement-------> 6.b     REJ | Rwork 9.31% (-0.11%) Rfree 13.53% (-0.03%) wE 166.34 (-0.01) | Gap 4.21% vs 4.15%; R-free within noise
```
