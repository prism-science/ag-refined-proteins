Values in brackets are relative to 4.d

ID: 5.b
Parent ID: 4.d
Description: Run hygiene on parent 4.d to remove near-zero-occupancy waters and merge same-conformer waters closer than 0.6 A, as the operator requested, with no refinement afterward.
Worker / tool: solvent
R-free: 6.90% (-0.00%)
R-work: 4.92% (-0.00%)
Gap: 1.98% (-0.00%)
wE (per-conformation mean): 139.27 (-0.00)
Clashscore: 0.39 (+0.00)
non-H Bond RMSZ: 0.38 (+0.00)
non-H Angle RMSZ: 0.71 (+0.00)
Mean B-factor: 9.68 (-0.02)
Rota. favored/outlier: 96.572% (+0.000%) / 0.236% (+0.000%)
Rama. favored/outlier (each conformer): 97.305% (+0.000%) / 0.000% (+0.000%)
C-beta deviations: 0 (+0)
RSCC (each conformer of each residue, no waters): mean 0.988 (+0.000); 5 % of the copies are below 0.972 (-0.000); below 0.8: 0.00% (+0.00%); the lowest copies: [A GLU 2 conformer C 0.87; A GLU 2 conformer B 0.88; A GLU 2 conformer A 0.88; A GLU 2 conformer F 0.88; A GLU 2 conformer E 0.89; A GLU 2 conformer D 0.90; A GLU 170 conformer E 0.95; A LYS 29 conformer A 0.95]
Num. water: 2125 (-21)
Bulk solvent: structured field (solvent_field); a model with the flat mask is not scored the same way
Without the field (the flat mask, the view of a validator): R-free 7.03% (-0.00%), R-work 5.14% (-0.00%)
Hard gate: PASS
Summary: At the operator's request, the worker removed 21 waters with occupancy below 0.02 from parent 4.d. It found no same-conformer water pairs closer than 0.6 Å to merge and did not refine afterwards. Because the removed waters had almost no occupancy, the fit and geometry are effectively unchanged, so this is a cleanup of the model rather than an improvement.
Verdict: ACCEPTED (21 empty waters removed, scores same)
