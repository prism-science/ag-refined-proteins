# Final model: 8.a

Lineage: 0.a -> 1.g -> 1.g2 -> 1.g3 -> 2.b -> 2.b2 -> 3.a -> 4.a -> 5.a2 -> 5.a3 -> 6.c -> 6.c2 -> 7.c -> 8.a

| | deposited (0.a) | final |
|---|---|---|
| R-work | 6.04% | 5.92% |
| R-free | 9.07% | 8.94% |
| gap | 3.03% | 3.02% |
| clashscore | 0.30 | 0.30 |

## Coordinator summary

The final model 8.a has five changes from the start, each followed by a whole-model refinement with the run defaults: a water for conformers B and H at the +21σ peak next to Glu23; six waters next to their own symmetry copy moved onto the axis; Ile117 refit in conformers B, D, E and G; a rigid-body refit of seven DMSO copies; and Asp11 E refit. Then 12 waters of occupancy below 0.02 were removed, with no refinement after it. Start model 0.a → 8.a: R-free 9.07 % → 8.94 % (the campaign's best start was 9.21 %); gap 3.03 % → 3.02 %; wE 202 → 183; clashscore 0.30 → 0.30; rotamer outliers 1.11 % → 1.02 %, bond/angle RMSZ 0.44/0.70 → 0.43/0.70. The line held R-free at 8.94 % over repeated whole-model refinements (6.a, 6.a2, 7.c). Open problems: the gap is still the weakest value; there is a +9.7σ difference peak inside the DMSO copies; the Gly109 E Ramachandran outlier remains; and Lys25 still sits in negative difference density in all eight conformers.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 6.02% (-0.01%) Rfree 9.08% (+0.01%) wE 200.13 (-1.46) | Control: R-free 9.08 vs 9.07%
0.a   --refinement-------> 1.b     REJ | Rwork 6.13% (+0.09%) Rfree 9.07% (-0.00%) wE 211.19 (+9.61) | wE +11 vs control 1.a
0.a   --solvent----------> 1.d2     v  | Rwork 6.06% (+0.02%) Rfree 9.07% (+0.01%) wE 189.97 (-11.61) |
1.d2  --solvent----------> 1.d4    ACC | Rwork 6.02% (-0.04%) Rfree 9.06% (-0.02%) wE 188.44 (-1.53) | wE 188 vs 200 (control 1.a)
0.a   --toolsmith--------> 1.g      v  | Rwork 6.01% (-0.03%) Rfree 9.02% (-0.04%) wE 201.59 (+0.00) |
1.g   --toolsmith--------> 1.g2     v  | Rwork 6.01% (-0.00%) Rfree 9.02% (-0.01%) wE 201.59 (-0.00) |
1.g2  --toolsmith--------> 1.g3    ACC | Rwork 5.97% (-0.04%) Rfree 9.00% (-0.02%) wE 201.74 (+0.15) | R-free 9.00 vs 9.08% (control 1.a)
0.a   --rotamer_finder---> 1.f      v  | Rwork 6.04% (+0.00%) Rfree 9.07% (-0.00%) wE 201.58 (-0.01) |
1.f   --rotamer_finder---> 1.f3     v  | Rwork 6.04% (-0.00%) Rfree 9.07% (+0.00%) wE 201.58 (+0.00) |
1.f3  --rotamer_finder---> 1.f7    REJ | Rwork 6.02% (-0.02%) Rfree 9.06% (-0.01%) wE 201.16 (-0.42) | no gain; local geometry worse
0.a   --rotamer_finder---> 1.h      v  | Rwork 6.06% (+0.02%) Rfree 9.08% (+0.01%) wE 213.73 (+12.14) |
1.h   --rotamer_finder---> 1.h2    ACC | Rwork 6.02% (-0.04%) Rfree 9.04% (-0.03%) wE 202.39 (-11.34) | Ile117 RSCC 0.952→0.957, diff blobs
1.g3  --solvent----------> 2.b      v  | Rwork 5.99% (+0.02%) Rfree 9.01% (+0.01%) wE 190.37 (-11.36) |
2.b   --solvent----------> 2.b2    ACC | Rwork 5.97% (-0.03%) Rfree 9.00% (-0.01%) wE 189.82 (-0.55) | wE 190 vs 202, R-free equal
2.b2  --rotamer_finder---> 3.a     ACC | Rwork 5.95% (-0.02%) Rfree 8.98% (-0.02%) wE 190.53 (+0.71) | candidate: R-free 8.98 vs 9.00%
1.d4  --rotamer_finder---> 2.a      v  | Rwork 6.02% (-0.00%) Rfree 9.06% (+0.00%) wE 188.45 (+0.01) |
2.a   --rotamer_finder---> 2.a2     v  | Rwork 6.02% (+0.00%) Rfree 9.06% (+0.00%) wE 188.74 (+0.29) |
2.a2  --rotamer_finder---> 2.a4     v  | Rwork 6.07% (+0.05%) Rfree 9.07% (+0.02%) wE 189.71 (+0.97) |
2.a4  --rotamer_finder---> 2.a6     v  | Rwork 6.09% (+0.02%) Rfree 9.08% (+0.01%) wE 192.29 (+2.58) |
2.a6  --rotamer_finder---> 2.a9    REJ | Rwork 6.01% (-0.07%) Rfree 9.05% (-0.03%) wE 189.66 (-2.63) | wE +1.2, local geometry worse
2.b2  --refinement-------> 3.b     ACC | Rwork 5.93% (-0.04%) Rfree 8.99% (-0.01%) wE 188.02 (-1.81) | control; R-free holds 8.99%
3.a   --refinement-------> 4.a     ACC | Rwork 5.90% (-0.05%) Rfree 8.97% (-0.01%) wE 186.51 (-4.02) | vs 3.b: R-free -0.02, wE -1.5
0.a   --toolsmith--------> 1.c9     v  | Rwork 6.06% (+0.02%) Rfree 9.07% (+0.00%) wE 207.44 (+5.85) |
1.c9  --toolsmith--------> 1.c10   REJ | Rwork 6.01% (-0.05%) Rfree 9.04% (-0.03%) wE 205.50 (-1.94) | worse than 1.g3 alternative
4.a   --toolsmith--------> 5.a2     v  | Rwork 6.10% (+0.20%) Rfree 9.09% (+0.12%) wE 236.70 (+50.19) |
5.a2  --toolsmith--------> 5.a3    ACC | Rwork 5.89% (-0.20%) Rfree 8.94% (-0.15%) wE 183.53 (-53.17) | wE -3, rot outliers 1.11→0.93%
0.a   --rotamer_finder---> 1.e2     v  | Rwork 6.05% (+0.01%) Rfree 9.08% (+0.01%) wE 213.34 (+11.75) |
1.e2  --rotamer_finder---> 1.e6    REJ | Rwork 6.03% (-0.02%) Rfree 9.06% (-0.01%) wE 201.96 (-11.38) | Lys155 bond RMSZ 0.65→1.26
2.b2  --rotamer_finder---> 3.c      v  | Rwork 6.04% (+0.07%) Rfree 9.07% (+0.07%) wE 215.31 (+25.49) |
3.c   --rotamer_finder---> 3.c2     v  | Rwork 5.96% (-0.08%) Rfree 9.02% (-0.05%) wE 196.97 (-18.35) |
3.c2  --rotamer_finder---> 3.c6     v  | Rwork 6.00% (+0.04%) Rfree 9.05% (+0.03%) wE 203.58 (+6.61) |
3.c6  --rotamer_finder---> 3.c7     v  | Rwork 5.96% (-0.04%) Rfree 9.02% (-0.04%) wE 197.65 (-5.93) |
3.c7  --rotamer_finder---> 3.c8     v  | Rwork 5.98% (+0.02%) Rfree 9.02% (+0.01%) wE 206.59 (+8.95) |
3.c8  --rotamer_finder---> 3.c9    REJ | Rwork 5.96% (-0.02%) Rfree 9.00% (-0.02%) wE 193.59 (-13.00) | wE +3.8, clash +0.15, RSCC down
4.a   --rotamer_finder---> 5.b      v  | Rwork 5.90% (-0.00%) Rfree 8.97% (-0.00%) wE 192.03 (+5.52) |
5.b   --rotamer_finder---> 5.b3     v  | Rwork 5.90% (-0.00%) Rfree 8.97% (+0.00%) wE 192.03 (+0.00) |
5.b3  --rotamer_finder---> 5.b4     v  | Rwork 5.89% (-0.00%) Rfree 8.96% (-0.00%) wE 186.40 (-5.63) |
5.b4  --rotamer_finder---> 5.b6     v  | Rwork 5.90% (+0.01%) Rfree 8.97% (+0.00%) wE 195.50 (+9.10) |
5.b6  --rotamer_finder---> 5.b7    REJ | Rwork 5.89% (-0.01%) Rfree 8.96% (-0.01%) wE 186.44 (-9.06) | no measurable gain vs controls
5.a3  --refinement-------> 6.a      v  | Rwork 5.91% (+0.02%) Rfree 8.95% (+0.01%) wE 183.08 (-0.45) |
6.a   --refinement-------> 6.a2    ACC | Rwork 5.90% (-0.01%) Rfree 8.94% (-0.01%) wE 183.89 (+0.81) | control; R-free holds 8.94%
5.a3  --toolsmith--------> 6.b3     v  | Rwork 5.89% (+0.00%) Rfree 8.94% (-0.00%) wE 199.14 (+15.61) |
6.b3  --toolsmith--------> 6.b4     v  | Rwork 5.90% (+0.01%) Rfree 8.94% (+0.00%) wE 202.38 (+3.24) |
6.b4  --toolsmith--------> 6.b6    REJ | Rwork 5.92% (+0.02%) Rfree 8.96% (+0.02%) wE 183.97 (-18.41) | R-free 8.96 vs 8.94 control
6.a2  --solvent----------> 7.a2     v  | Rwork 5.91% (+0.00%) Rfree 8.95% (+0.00%) wE 183.89 (+0.00) |
7.a2  --solvent----------> 7.a3    REJ | Rwork 5.90% (-0.00%) Rfree 8.94% (-0.00%) wE 194.49 (+10.61) | wE +10.6, R-free equal
6.a2  --solvent----------> 7.b      v  | Rwork 5.91% (+0.00%) Rfree 8.95% (+0.00%) wE 183.89 (+0.00) |
7.b   --solvent----------> 7.b2    ACC | Rwork 5.90% (-0.00%) Rfree 8.97% (+0.02%) wE 189.65 (+5.76) | neutral; R-free +0.02 within noise
5.a3  --rotamer_finder---> 6.c      v  | Rwork 5.90% (+0.01%) Rfree 8.96% (+0.02%) wE 185.89 (+2.36) |
6.c   --rotamer_finder---> 6.c2    ACC | Rwork 5.89% (-0.01%) Rfree 8.94% (-0.02%) wE 181.14 (-4.74) | Asp11 RSCC 0.954→0.961, wE -2.4
6.c2  --refinement-------> 7.c     ACC | Rwork 5.92% (+0.03%) Rfree 8.94% (+0.00%) wE 182.75 (+1.60) | vs 6.a2: gap, wE, clash all lower
7.c   --solvent----------> 8.a     ACC | Rwork 5.92% (+0.00%) Rfree 8.94% (+0.00%) wE 182.75 (+0.00) | all values equal; no zero-occ waters
```
