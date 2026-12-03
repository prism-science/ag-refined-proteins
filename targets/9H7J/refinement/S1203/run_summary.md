# Final model: 6.b4

Lineage: 0.a -> 1.a -> 2.a -> 2.a3 -> 3.a4 -> 4.b -> 4.b3 -> 5.d -> 5.d2 -> 5.d3 -> 6.b2 -> 6.b4

| | deposited (0.a) | final |
|---|---|---|
| R-work | 19.38% | 18.80% |
| R-free | 24.22% | 23.67% |
| gap | 4.84% | 4.87% |
| clashscore | 1.38 | 0.72 |

## Coordinator summary

Final model 6.b4. Start 0.a against final 6.b4: R-free 24.22 % → 23.67 % (with the flat mask: 24.97 % → 24.38 %); gap 4.84 % → 4.87 %; wE 1250 → 1302; clashscore 1.38 → 0.72; bond/angle RMSZ 0.32/0.57 → 0.30/0.54; rotamer outliers 2.60 % → 2.60 %.

The gain came from three changes. (1) The waters: 38 waters below 0.8 sigma were removed, then a pick ladder at 3.5 and 3.0 sigma (each water needs a hydrogen-bond partner) added 97. Against its control the ladder gave -0.26 % R-free and -0.52 % with the flat mask, at a gap 0.05 % wider. The final model has 352 waters, none below occupancy 0.02. (2) Calcium B 202 at occupancy 0.5 instead of 0.8: its difference hole went from -3.4 to -1.3 sigma and its B from 28 to 22.5. The repeated refinements put the real R-free gain near 0.06 %. Sodium at that site fit the density but did not lower R-free. Calcium A 201 at 0.6 and 0.7 did not help, so it stays at 0.8. (3) The solvent field made again from the 353-water model: -0.07 % against a plain refinement.

wE stays high because of the L01 self-overlap across the two-fold axis. Collapsing the ligand to one altloc only moved where it is counted, so it was rejected. The rise of wE against 0.a matches what every refinement of 0.a gave (1.a: 1311).

What failed or was not kept:
- wu 3.
- Waters below 1.0 sigma and the axis cleanup.
- Weak-side-chain copies.
- The Ramachandran-outlier regularisations and flips in both chains: the outliers came back, or the local fit got worse.
- Untangler: it crashed on the ligand hydrogens.
- The Leu12/Leu82 rotamer refits: they held under refinement (6.a: rotamer outliers 2.36 %), but are on a branch without the new waters and were not merged into the final model.

The gap (about 4.9 %) is still the weakest measure. The operator found non-normal intensity statistics in the data (L-test), so an R-free near 23–24 % may be the floor. The ion change at B 202 is an occupancy change only: no species changed.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 19.23% (-0.15%) Rfree 24.15% (-0.06%) wE 1311.24 (+61.22) | Control; R-free held
0.a   --refinement-------> 1.b     REJ | Rwork 19.58% (+0.20%) Rfree 24.40% (+0.18%) wE 1321.70 (+71.67) | R-free +0.25 % vs control 1.a
0.a   --solvent----------> 1.c3    REJ | Rwork 19.23% (-0.15%) Rfree 24.15% (-0.06%) wE 1311.24 (+61.22) | No change; duplicate of control 1.a
0.a   --toolsmith--------> 1.e      v  | Rwork 19.82% (+0.44%) Rfree 24.58% (+0.36%) wE 598.25 (-651.78) |
1.e   --toolsmith--------> 1.e2    REJ | Rwork 19.31% (-0.51%) Rfree 24.18% (-0.40%) wE 500.50 (-97.75) | wE fall is a counting artefact
0.a   --toolsmith--------> 1.d3     v  | Rwork 19.40% (+0.02%) Rfree 24.21% (-0.01%) wE 1250.02 (-0.00) |
1.d3  --toolsmith--------> 1.d4     v  | Rwork 19.41% (+0.01%) Rfree 24.25% (+0.04%) wE 1251.65 (+1.63) |
1.d4  --toolsmith--------> 1.d5     v  | Rwork 19.41% (+0.00%) Rfree 24.26% (+0.01%) wE 1251.65 (-0.00) |
1.d5  --toolsmith--------> 1.d6    REJ | Rwork 19.45% (+0.04%) Rfree 24.33% (+0.08%) wE 1312.15 (+60.50) | R-free +0.18 % vs control 1.a
0.a   --rotamer_finder---> 1.h      v  | Rwork 19.42% (+0.04%) Rfree 24.25% (+0.03%) wE 1267.24 (+17.21) |
1.h   --rotamer_finder---> 1.h2     v  | Rwork 19.50% (+0.08%) Rfree 24.23% (-0.02%) wE 1305.95 (+38.72) |
1.h2  --rotamer_finder---> 1.h3     v  | Rwork 19.46% (-0.04%) Rfree 24.22% (-0.01%) wE 1282.53 (-23.42) |
1.h3  --rotamer_finder---> 1.h5    ACC | Rwork 19.39% (-0.07%) Rfree 24.22% (+0.00%) wE 1242.35 (-40.18) | Rotamer outliers 2.60 to 2.01 %
1.a   --solvent----------> 2.a      v  | Rwork 19.40% (+0.17%) Rfree 24.02% (-0.13%) wE 1311.05 (-0.19) |
2.a   --solvent----------> 2.a3    ACC | Rwork 19.41% (+0.01%) Rfree 24.06% (+0.04%) wE 1318.63 (+7.58) | Gap 4.66 vs 4.92 %, R-free held
1.h5  --refinement-------> 2.b     ACC | Rwork 19.44% (+0.05%) Rfree 24.25% (+0.03%) wE 1306.45 (+64.10) | Rotamer outliers 2.25 vs 2.60 % (1.a)
0.a   --rotamer_finder---> 1.g2     v  | Rwork 19.39% (+0.01%) Rfree 24.23% (+0.01%) wE 1251.75 (+1.72) |
1.g2  --rotamer_finder---> 1.g3     v  | Rwork 19.40% (+0.01%) Rfree 24.25% (+0.02%) wE 1253.04 (+1.29) |
1.g3  --rotamer_finder---> 1.g4     v  | Rwork 19.44% (+0.04%) Rfree 24.27% (+0.02%) wE 1253.39 (+0.35) |
1.g4  --rotamer_finder---> 1.g7    REJ | Rwork 19.36% (-0.07%) Rfree 24.20% (-0.07%) wE 1249.93 (-3.46) | No outlier cured; local geometry worse
0.a   --rotamer_finder---> 1.f2     v  | Rwork 19.40% (+0.02%) Rfree 24.23% (+0.01%) wE 1251.68 (+1.66) |
1.f2  --rotamer_finder---> 1.f4     v  | Rwork 19.43% (+0.03%) Rfree 24.25% (+0.02%) wE 1251.75 (+0.07) |
1.f4  --rotamer_finder---> 1.f5     v  | Rwork 19.43% (-0.00%) Rfree 24.25% (+0.00%) wE 1251.75 (+0.00) |
1.f5  --rotamer_finder---> 1.f6     v  | Rwork 19.47% (+0.04%) Rfree 24.25% (+0.01%) wE 1252.90 (+1.15) |
1.f6  --rotamer_finder---> 1.f8     v  | Rwork 19.48% (+0.01%) Rfree 24.22% (-0.04%) wE 1287.48 (+34.58) |
1.f8  --rotamer_finder---> 1.f10   REJ | Rwork 19.38% (-0.11%) Rfree 24.20% (-0.02%) wE 1251.06 (-36.42) | Local fit and geometry worse at 37-40
2.b   --solvent----------> 3.b      v  | Rwork 19.63% (+0.19%) Rfree 24.15% (-0.11%) wE 1306.50 (+0.05) |
3.b   --solvent----------> 3.b2    ACC | Rwork 19.51% (-0.11%) Rfree 24.19% (+0.04%) wE 1305.60 (-0.90) | Gap 4.68 vs 4.81 % (parent 2.b)
2.a3  --solvent----------> 3.a4    ACC | Rwork 19.53% (+0.12%) Rfree 24.24% (+0.17%) wE 1303.89 (-14.74) | Re-refinement control of 2.a3
2.a3  --refinement-------> 3.d     REJ | Rwork 19.53% (+0.12%) Rfree 24.24% (+0.17%) wE 1303.89 (-14.74) | Duplicate of 3.a4
3.a4  --toolsmith--------> 4.b      v  | Rwork 19.52% (-0.01%) Rfree 24.19% (-0.05%) wE 1303.89 (+0.00) |
4.b   --toolsmith--------> 4.b3    ACC | Rwork 19.44% (-0.08%) Rfree 24.08% (-0.10%) wE 1311.79 (+7.90) | Ion density hole -3.4 to -1.3 sigma
2.a3  --rotamer_finder---> 3.c7     v  | Rwork 19.43% (+0.03%) Rfree 24.05% (-0.01%) wE 1318.64 (+0.00) |
3.c7  --rotamer_finder---> 3.c9    REJ | Rwork 19.38% (-0.06%) Rfree 24.11% (+0.06%) wE 1318.95 (+0.32) | Gap +0.08 %, B34 RSCC lower
4.b3  --solvent----------> 5.c2    ACC | Rwork 19.49% (+0.05%) Rfree 24.19% (+0.10%) wE 1302.24 (-9.56) | Control of 4.b3; wE -10
4.b3  --toolsmith--------> 5.a2    REJ | Rwork 19.49% (+0.05%) Rfree 24.19% (+0.10%) wE 1302.24 (-9.56) | Duplicate of control 5.c2
4.b3  --rotamer_finder---> 5.b      v  | Rwork 19.48% (+0.05%) Rfree 24.08% (+0.00%) wE 1326.60 (+14.80) |
5.b   --rotamer_finder---> 5.b3    ACC | Rwork 19.44% (-0.04%) Rfree 24.07% (-0.02%) wE 1307.42 (-19.18) | Rotamer outliers 2.72 to 2.36 %
4.b3  --solvent----------> 5.d      v  | Rwork 19.43% (-0.01%) Rfree 24.31% (+0.22%) wE 1315.02 (+3.23) |
5.d   --solvent----------> 5.d2     v  | Rwork 19.27% (-0.16%) Rfree 24.09% (-0.21%) wE 1303.63 (-11.39) |
5.d2  --solvent----------> 5.d3    ACC | Rwork 19.18% (-0.09%) Rfree 23.93% (-0.17%) wE 1312.77 (+9.13) | R-free 23.93 vs 24.19 % (5.c2)
5.b3  --refinement-------> 6.a     ACC | Rwork 19.46% (+0.02%) Rfree 24.19% (+0.12%) wE 1299.29 (-8.13) | Rotamer outliers 2.36 vs 2.72 %
5.d3  --solvent----------> 6.b2     v  | Rwork 18.80% (-0.38%) Rfree 23.67% (-0.26%) wE 1301.67 (-11.10) |
6.b2  --solvent----------> 6.b4    ACC | Rwork 18.80% (+0.00%) Rfree 23.67% (+0.00%) wE 1301.72 (+0.06) | R-free 23.67 % vs 23.74 % control
```
