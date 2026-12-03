# 8Q0R: every step of run Tb2efb7 (the gate's facts lines)

R-free and R-work are the gate's numbers after the step (the candidate's median seed; for a refused step, the refused candidate). σ is the margin against the parent as written in the facts line; the verdict is against the control.

| step | parent | worker | change | R-free | σ | R-work | gap | clash | waters | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| S0000 | - | preprocessing | deposited model, anonymised, scored on the run's working data | 0.2661 |  | 0.2263 | 0.0398 | 8.5 | - | INIT |
| S0001 | S0000 | preprocessing | phenix.refine 10 cycles, sites + ADP + water occupancies, ordered solvent, nqh_flips off, 3 seeds; the median seed | 0.2632 |  | 0.2214 | 0.0418 | 7.0 | - | INIT |
| S0002 | S0001 | rotamer-finder | 6 copies from shake, riding H, 20 macro-cycles | 0.2658 |  | 0.1747 | 0.0912 | 12.0 | - | BUILD |
