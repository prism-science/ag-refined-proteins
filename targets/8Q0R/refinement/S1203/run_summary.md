# Final model: 5.a

Lineage: 0.a -> 1.a -> 1.a3 -> 1.a8 -> 2.a -> 3.a -> 3.a2 -> 4.a4 -> 4.a7 -> 4.a8 -> 5.a

| | deposited (0.a) | final |
|---|---|---|
| R-work | 18.86% | 18.88% |
| R-free | 24.72% | 24.69% |
| gap | 5.85% | 5.81% |
| clashscore | 0.10 | 0.10 |

## Coordinator summary

Final model 5.a is model 0.a (the final model of r05) with local changes only and no whole-model refinement: the A Gly51-Phe52 peptide flip with regularisation and wc-5 local refinement of A 46-54 (cures A Phe52 Ramachandran outlier in all conformers), local refinement of A 61/71-73, regularisation and refinement of B 25-27 (cures B Ile26 C) and of A 47-49/48-53 (cures A Glu48 C); water hygiene found nothing to remove. Start 0.a to final 5.a: R-free 24.72 % to 24.69 %, R-work 18.86 % to 18.88 %, gap 5.85 % to 5.81 %, wE 299 to 265, clashscore 0.10 to 0.10, rotamer outliers 3.05 % to 3.05 %, Ramachandran outliers 1.95 % to 1.06 %, bond/angle RMSZ 0.43/0.65 to 0.42/0.65. The R-free change is far below the 0.4 % bootstrap sigma of this target, so the gain is geometry (wE -11 %, Ramachandran outliers nearly halved) at a held fit; against it, RSCC fell by 0.01-0.05 at A Glu50, Gly51, Arg53 in the weak loop, and the remaining outliers (A Glu48 A/B, B Asn49, B Phe52 B) and the collapse of 48-50 to one conformer (no gain) are unresolved. The pending worker on further wE terms was not waited for because the run time ended.

## Change log

```
0.a   --toolsmith--------> 1.e2     v  | Rwork 18.86% (-0.00%) Rfree 24.72% (+0.00%) wE 310.73 (+11.96) |
1.e2  --toolsmith--------> 1.e3    REJ | Rwork 18.84% (-0.03%) Rfree 24.73% (+0.01%) wE 313.34 (+2.62) | wE +14.6, R-free flat
0.a   --rotamer_finder---> 1.c7    ACC | Rwork 18.85% (-0.01%) Rfree 24.71% (-0.00%) wE 295.46 (-3.30) | rotamer outliers 3.05 to 2.64 %
0.a   --toolsmith--------> 1.b      v  | Rwork 18.86% (-0.00%) Rfree 24.74% (+0.02%) wE 302.38 (+3.62) |
1.b   --toolsmith--------> 1.b4    ACC | Rwork 18.85% (-0.01%) Rfree 24.75% (+0.01%) wE 303.63 (+1.25) | 88 fewer atoms, R-free within noise
0.a   --rotamer_finder---> 1.a      v  | Rwork 18.87% (+0.01%) Rfree 24.74% (+0.02%) wE 398.30 (+99.53) |
1.a   --rotamer_finder---> 1.a3     v  | Rwork 18.91% (+0.04%) Rfree 24.72% (-0.02%) wE 349.07 (-49.23) |
1.a3  --rotamer_finder---> 1.a8    ACC | Rwork 18.89% (-0.03%) Rfree 24.74% (+0.02%) wE 271.14 (-77.93) | wE -27.6, R-free +0.02 %
1.a8  --refinement-------> 2.a     ACC | Rwork 18.89% (+0.00%) Rfree 24.72% (-0.02%) wE 268.53 (-2.61) | wE 268.5, R-free 24.72 % as 0.a
0.a   --rotamer_finder---> 1.d3     v  | Rwork 18.88% (+0.02%) Rfree 24.72% (+0.00%) wE 299.29 (+0.53) |
1.d3  --rotamer_finder---> 1.d10   ACC | Rwork 18.85% (-0.03%) Rfree 24.72% (-0.00%) wE 298.77 (-0.53) | Rama outlier B Ile26 C cured, R flat
2.a   --rotamer_finder---> 3.a      v  | Rwork 18.91% (+0.02%) Rfree 24.70% (-0.02%) wE 269.21 (+0.68) |
3.a   --rotamer_finder---> 3.a2    ACC | Rwork 18.88% (-0.03%) Rfree 24.69% (-0.01%) wE 268.53 (-0.68) | Rama outliers 1.42 to 1.24 %
2.a   --rotamer_finder---> 3.b     ACC | Rwork 18.87% (-0.01%) Rfree 24.69% (-0.03%) wE 265.29 (-3.23) | wE -3.2, R-free -0.03 %
3.a2  --rotamer_finder---> 4.a4     v  | Rwork 18.89% (+0.01%) Rfree 24.70% (+0.01%) wE 275.92 (+7.40) |
4.a4  --rotamer_finder---> 4.a7     v  | Rwork 18.91% (+0.03%) Rfree 24.69% (-0.01%) wE 290.13 (+14.21) |
4.a7  --rotamer_finder---> 4.a8    ACC | Rwork 18.90% (-0.02%) Rfree 24.67% (-0.01%) wE 264.09 (-26.05) | wE -4.4, gap -0.04 %
4.a8  --refinement-------> 5.a     ACC | Rwork 18.88% (-0.02%) Rfree 24.69% (+0.01%) wE 264.91 (+0.82) | Rama outliers 1.24 to 1.06 %
5.a   --refinement-------> 6.a     ACC | Rwork 18.89% (+0.01%) Rfree 24.68% (-0.01%) wE 263.21 (-1.70) | wE -1.7, R-free flat
1.c7  --rotamer_finder---> 2.b6     v  | Rwork 18.86% (+0.01%) Rfree 24.69% (-0.02%) wE 295.40 (-0.06) |
2.b6  --rotamer_finder---> 2.b11    v  | Rwork 18.86% (+0.00%) Rfree 24.68% (-0.01%) wE 304.14 (+8.73) |
2.b11 --rotamer_finder---> 2.b12   ACC | Rwork 18.85% (-0.01%) Rfree 24.69% (+0.01%) wE 294.09 (-10.05) | rotamer outliers 2.64 to 2.44 %
```
