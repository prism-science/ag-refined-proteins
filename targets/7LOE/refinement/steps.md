# 7LOE: every step of run Ta95134 (the gate's facts lines)

R-free and R-work are the gate's numbers after the step (the candidate's median seed; for a refused step, the refused candidate). σ is the margin against the parent as written in the facts line; the verdict is against the control.

| step | parent | worker | change | R-free | σ | R-work | gap | clash | waters | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| S0000 | - | preprocessing | deposited model, anonymised, scored on the run's working data | 0.2183 |  | 0.2041 | 0.0143 | 2.6 | - | INIT |
| S0001 | S0000 | preprocessing | phenix.refine 10 cycles, sites + ADP + water occupancies, ordered solvent, nqh_flips off, 3 seeds; the median seed | 0.2044 |  | 0.1893 | 0.0151 | 6.6 | - | INIT |
| S0002 | S0001 | rotamer-finder | 6 copies from shake, riding H, 20 macro-cycles | 0.1555 |  | 0.1346 | 0.0208 | 12.7 | - | BUILD |
