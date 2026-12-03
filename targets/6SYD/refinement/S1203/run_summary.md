# Final model: 2.d

Lineage: 0.a -> 1.e11 -> 1.e12 -> 2.d

| | deposited (0.a) | final |
|---|---|---|
| R-work | 15.22% | 14.94% |
| R-free | 18.51% | 18.31% |
| gap | 3.29% | 3.37% |
| clashscore | 0.86 | 0.94 |

## Coordinator summary

Start 0.a: R-free 18.51%, gap 3.29%, wE 181, clashscore 0.86, bond/angle RMSZ 0.25/0.53, rotamer outliers 0.16%, Rama outliers Asp101 B and Cys127 A, flat-mask R-free 20.55%. Final 2.d: R-free 18.31%, gap 3.37%, wE 182, clashscore 0.94, bond/angle RMSZ 0.26/0.54, rotamer outliers 0.16%, the same two Rama outliers, flat-mask R-free 20.16%. The one gain was a third pose of LYE 202, placed in conformer B with BR3 on the +16.4 sigma linker peak (whole-model refined; -0.19% R-free against the control 1.a and -0.45% flat-mask R-free). Its re-refinement 2.b held R-free at 18.39% (gap 3.55%), and hygiene then removed three zero-occupancy waters. The following failed against controls: wu 3.0, prune_waters before refinement, water picks at 4.0 and 3.0 sigma (the 3.0 sigma pick failed the gap gate), a duplicated third pose, and a local Cys127 regularisation. prune_waters as the last step raised R-free and R-work by more than 0.02%, so it is not in the final model. A +9 sigma peak at BR3 remains (probably a partly occupied bromine). The deadline stopped the run at generation 3.

## Change log

```
0.a   --refinement-------> 1.a     ACC | Rwork 15.15% (-0.07%) Rfree 18.50% (-0.01%) wE 178.12 (-2.74) | R-free held on re-refinement
0.a   --toolsmith--------> 1.c      v  | Rwork 15.29% (+0.07%) Rfree 18.52% (+0.02%) wE 178.44 (-2.41) |
1.c   --toolsmith--------> 1.c2    REJ | Rwork 15.51% (+0.21%) Rfree 18.72% (+0.20%) wE 177.79 (-0.65) | R-free +0.22% vs control 1.a
0.a   --refinement-------> 1.b     REJ | Rwork 15.39% (+0.17%) Rfree 18.62% (+0.11%) wE 182.50 (+1.64) | R-free +0.12% vs control, wE worse
0.a   --solvent----------> 1.d3    REJ | Rwork 15.15% (-0.07%) Rfree 18.50% (-0.01%) wE 178.12 (-2.74) | No change; duplicate of control 1.a
0.a   --toolsmith--------> 1.e11    v  | Rwork 15.36% (+0.14%) Rfree 18.52% (+0.01%) wE 220.88 (+40.03) |
1.e11 --toolsmith--------> 1.e12   ACC | Rwork 14.94% (-0.42%) Rfree 18.31% (-0.21%) wE 181.88 (-39.00) | R-free -0.19% vs control 1.e13/1.a
0.a   --rotamer_finder---> 1.f4     v  | Rwork 15.23% (+0.01%) Rfree 18.48% (-0.03%) wE 181.15 (+0.30) |
1.f4  --rotamer_finder---> 1.f6    REJ | Rwork 15.22% (-0.01%) Rfree 18.50% (+0.02%) wE 181.35 (+0.20) | Fix did not hold; local geometry worse
1.e12 --solvent----------> 2.a      v  | Rwork 14.80% (-0.14%) Rfree 18.68% (+0.37%) wE 191.25 (+9.38) |
2.a   --solvent----------> 2.a2    REJ | Rwork 14.33% (-0.47%) Rfree 18.55% (-0.14%) wE 182.33 (-8.93) | Hard gate: gap 4.21%
1.e12 --toolsmith--------> 2.c      v  | Rwork 15.73% (+0.79%) Rfree 19.23% (+0.92%) wE 212.48 (+30.61) |
2.c   --toolsmith--------> 2.c2    REJ | Rwork 14.90% (-0.83%) Rfree 18.67% (-0.56%) wE 200.41 (-12.08) | R-free +0.37%, wE +19, gap +0.41%
1.e12 --solvent----------> 2.d     ACC | Rwork 14.94% (+0.00%) Rfree 18.31% (+0.00%) wE 181.88 (+0.00) | Scores unchanged; no zero-occ waters
1.e12 --refinement-------> 2.b     ACC | Rwork 14.85% (-0.10%) Rfree 18.39% (+0.08%) wE 179.37 (-2.51) | R-free held within ~2 sigma
2.d   --toolsmith--------> 3.a     REJ | Rwork 15.03% (+0.09%) Rfree 18.36% (+0.05%) wE 179.65 (-2.23) | R-free +0.05%, R-work +0.09% (>0.02%)
```
