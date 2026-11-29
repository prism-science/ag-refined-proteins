| Step | Parent | Worker | Tool | Change | R-free | R-work | Clashscore | Verdict |
|---|---|---|---|---|---|---|---|---|
| S0000 |  | preprocessing | fetch | deposited model, anonymised, scored on the run's working data | 0.1659 | 0.1619 | 3.7 | INIT |
| S0001 | S0000 | preprocessing | refine | phenix.refine 10 cycles, sites + ADP + water occupancies, ordered solvent, nqh_flips off, 3 seeds; the median seed | 0.1668 | 0.1629 | 3.4 | INIT |
| S0002 | S0001 | rotamer-finder | split_conformations | 6 copies from sampleworks (12 members), riding H, 20 macro-cycles | 0.1204 | 0.0982 | 10.7 | BUILD |
| S0003 | S0002 | rotamer-finder | ensemble_edit | conformers with side-chain B above 2 x the site median: B to the median, occupancy x (median/B)^1.5, the residue's occupancies renormalised to 1 | 0.1184 | 0.0926 | 11.7 | ACCEPT |
| S0004 | S0003 | refinement | refine_step | nonbonded restraint weight 256 against phenix's default (16 at d_min <= 1.2 A, else 100: phenix/refinement/fsr/preprocess.py) (the clash term alone; wc and wu u | 0.1182 | 0.0916 | 2.3 | REFUSE |
| S0005 | S0003 | rotamer-finder | ensemble_edit | residues B1,B2,B3,B168,B169,A4,A5,A169 back to one conformer at the coordinates of the single model of S0001 (no letter, occupancy 1; the waters within 2.2 A of | 0.1108 | 0.0886 | 9.5 | REFUSE |
| S0006 | S0005 | refinement | refine_step | nonbonded restraint weight 128 against phenix's default (16 at d_min <= 1.2 A, else 100: phenix/refinement/fsr/preprocess.py) (the clash term alone; wc and wu u | 0.1118 | 0.0869 | 2.9 | ACCEPT |
| S0007 | S0006 | solvent | water_addition | waters thinned to conformers at the conformer share (n = round(occupancy x C)) and held | 0.1079 | 0.0849 | 1.7 | ACCEPT |
| S0008 | S0007 | solvent | water_addition | waters at 4.0 sigma, mode single | 0.1047 | 0.0813 | 1.6 | ACCEPT |
| S0009 | S0008 | rotamer-finder | ensemble_edit | conformers with side-chain B above 2 x the site median: B to the median, occupancy x (median/B)^1.5, the residue's occupancies renormalised to 1 | 0.1046 | 0.0798 | 1.8 | ACCEPT |
| S0010 | S0009 | refinement | refine_step | bulk-solvent mask radii optimised (refinement.main.optimize_mask) against the fixed defaults | 0.1041 | 0.0787 | 1.8 | REFUSE |
| S0011 | S0010 | rotamer-finder | ensemble_edit | the side chain of B/4 in conformers AB set to chi from:C (the rotamer under the tallest mFo-DFc peak, which no conformer has) | 0.1043 | 0.0782 | 1.6 | REFUSE |
| S0012 | S0011 | refinement | refine_step | nonbonded restraint weight 256 against 128 (the clash term alone; wc and wu unchanged) | 0.1045 | 0.0782 | 0.8 | REFUSE |
| S0013 | S0012 | rotamer-finder | ensemble_edit | the side chain of A/169 in conformers all set to chi 155,-40 (the rotamer under the tallest mFo-DFc peak, which no conformer has) | 0.1051 | 0.0777 | 0.7 | REFUSE |
| S0014 | S0013 | refinement | refine_step | the side-chain occupancy of each copy of A4,A5,A169,B1,B2 refined on its own, no sum constraint (a hole at one copy where the copies coincide), each group beyon | 0.1047 | 0.0772 | 0.7 | ACCEPT |
| S0015 | S0014 | refinement | refine_step | 20 macro-cycles against 10 | 0.1040 | 0.0773 | 0.6 | ACCEPT |
| S0016 | S0015 | rotamer-finder | ensemble_edit | residues A5 truncated at CB (no density beyond it); no water removed | 0.1051 | 0.0768 | 0.6 | ACCEPT |
| S0017 | S0016 | refinement | refine_step | nonbonded restraint weight 512 against 256 (the clash term alone; wc and wu unchanged) | 0.1053 | 0.0771 | 0.2 | REFUSE |
| S0018 | S0017 | rotamer-finder | ensemble_edit | conformers with side-chain B above 2 x the site median: B to the median, occupancy x (median/B)^1.5, the residue's occupancies renormalised to 1 | 0.1054 | 0.0770 | 0.2 | ACCEPT |
| S0019 | S0018 | refinement | refine_step | 20 macro-cycles against 10 | 0.1048 | 0.0773 | 0.2 | ACCEPT |
