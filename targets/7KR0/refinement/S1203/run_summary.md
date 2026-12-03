# Final model: 5.b

Lineage: 0.a -> 1.a -> 2.a -> 3.b3 -> 3.b5 -> 4.d -> 5.b

| | deposited (0.a) | final |
|---|---|---|
| R-work | 4.92% | 4.92% |
| R-free | 6.90% | 6.90% |
| gap | 1.97% | 1.98% |
| clashscore | 0.52 | 0.39 |

## Coordinator summary

Final model 5.b. How it was made: three whole-model refinements of the start line with the run defaults (wc 0.8, wu 0.6, clash weight 240, riding hydrogens, 10 macro-cycles); a Coot refit of Val151 conformer A that cured its rotamer outlier; one more whole-model refinement (4.d); hygiene that removed 21 waters below occupancy 0.02, with no refinement of the water occupancies after it.

Start (0.a): R-free 6.90%, gap 1.97%, wE 153, clashscore 0.52, bond/angle RMSZ 0.39/0.71, rotamer outliers 0.36%.
Final (5.b): R-free 6.90%, gap 1.98%, wE 139, clashscore 0.39, bond/angle RMSZ 0.38/0.71, rotamer outliers 0.24%, 0 Ramachandran outliers, flat-mask R-free 7.03%.

There is no gain of R-free over the final model of r08 that holds on the reader: 5.b reads 6.977% against 6.992%, which is within the reader's scatter, and the geometry is equal to r08 (wE 139 against 135, clashscore 0.39, rotamer outliers 0.24%). Against the model: a stability refinement (6.a) moved R-free to 6.94% with the geometry held, the same settling of 0.03 to 0.04% seen on the 3.a line. What did not work: a second Untangler loop (the reader gave 6.957% with wE 169, then R-free 6.91% after one more refinement), tighter wc/wu, local fits of the low-RSCC termini, the remaining protein clashes, and the Leu122 outlier.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 4.92% (+0.00%) Rfree 6.90% (+0.00%) wE 148.35 (-4.30) | wE -4.3, clash -0.13, R-free same
0.a   --solvent----------> 1.d3    REJ | Rwork 4.92% (+0.00%) Rfree 6.90% (+0.00%) wE 148.35 (-4.30) | duplicate of 1.a, no water edit
1.a   --refinement-------> 2.a     ACC | Rwork 4.92% (-0.00%) Rfree 6.89% (-0.01%) wE 144.34 (-4.01) | wE -4.0, R-free holds
0.a   --connectivity-----> 1.c      v  | Rwork 4.93% (+0.01%) Rfree 6.87% (-0.02%) wE 436.89 (+284.24) |
1.c   --connectivity-----> 1.c2    ACC | Rwork 4.93% (-0.00%) Rfree 6.88% (+0.01%) wE 425.93 (-10.96) | candidate; needs whole-model refine
0.a   --rotamer_finder---> 1.e4     v  | Rwork 5.04% (+0.12%) Rfree 6.96% (+0.06%) wE 156.50 (+3.85) |
1.e4  --rotamer_finder---> 1.e5    REJ | Rwork 4.93% (-0.11%) Rfree 6.90% (-0.05%) wE 151.70 (-4.80) | same as control 1.e2; outlier back
2.a   --refinement-------> 3.a     ACC | Rwork 4.92% (-0.00%) Rfree 6.90% (+0.01%) wE 140.71 (-3.63) | wE -3.6, clash 0.32, R-free 6.90
1.c2  --refinement-------> 2.b     ACC | Rwork 4.92% (-0.00%) Rfree 6.85% (-0.03%) wE 169.05 (-256.89) | R-free 6.85 vs 6.90 control; wE worse
0.a   --rotamer_finder---> 1.f9    REJ | Rwork 4.91% (-0.01%) Rfree 6.88% (-0.01%) wE 152.81 (+0.16) | no edit; local RMSZ worse
0.a   --refinement-------> 1.b4    REJ | Rwork 4.98% (+0.06%) Rfree 6.93% (+0.03%) wE 140.22 (-12.44) | 3.a: same wE, R-free 0.03% lower
3.a   --refinement-------> 4.a     REJ | Rwork 4.95% (+0.03%) Rfree 6.94% (+0.04%) wE 141.61 (+0.90) | R-free +0.04%, wE +0.9
2.b   --refinement-------> 3.c     REJ | Rwork 4.92% (-0.01%) Rfree 6.91% (+0.06%) wE 156.91 (-12.14) | R-free +0.06%, wE 157 > 3.a 141
2.a   --rotamer_finder---> 3.b3     v  | Rwork 4.97% (+0.05%) Rfree 6.92% (+0.03%) wE 144.82 (+0.48) |
3.b3  --rotamer_finder---> 3.b5    ACC | Rwork 4.93% (-0.04%) Rfree 6.89% (-0.03%) wE 143.35 (-1.47) | rota outliers 0.355->0.236%, R-free same
3.a   --rotamer_finder---> 4.b3     v  | Rwork 4.97% (+0.05%) Rfree 6.93% (+0.03%) wE 143.44 (+2.73) |
4.b3  --rotamer_finder---> 4.b4    REJ | Rwork 4.92% (-0.04%) Rfree 6.90% (-0.03%) wE 140.38 (-3.06) | outlier returned; = control
3.a   --rotamer_finder---> 4.c7    REJ | Rwork 4.92% (-0.00%) Rfree 6.90% (+0.00%) wE 140.38 (-0.33) | no clash removed; noise-level change
3.a   --solvent----------> 4.e     ACC | Rwork 4.92% (-0.00%) Rfree 6.90% (-0.00%) wE 140.71 (-0.00) | 21 empty waters removed, scores same
3.b5  --refinement-------> 4.d     ACC | Rwork 4.92% (-0.00%) Rfree 6.91% (+0.01%) wE 139.27 (-4.08) | rota outliers 0.236 vs 0.355 in 3.a
4.d   --solvent----------> 5.b     ACC | Rwork 4.92% (-0.00%) Rfree 6.90% (-0.00%) wE 139.27 (-0.00) | 21 empty waters removed, scores same
4.e   --refinement-------> 5.a     ACC | Rwork 4.96% (+0.04%) Rfree 6.93% (+0.04%) wE 140.31 (-0.40) | stability check: R-free +0.04%
5.b   --refinement-------> 6.a     ACC | Rwork 4.96% (+0.04%) Rfree 6.94% (+0.03%) wE 139.09 (-0.18) | stability check: R-free +0.03%
```
