Values in brackets are relative to 5.d3

ID: 6.b4
Parent ID: 6.b2
Description: Final hygiene on the chosen solvent-field refinement to remove waters below occupancy 0.02, with no refinement after it.
Worker / tool: solvent
R-free: 23.67% (-0.26%)
R-work: 18.80% (-0.38%)
Gap: 4.87% (+0.12%)
wE (per-conformation mean): 1301.72 (-11.04)
Clashscore: 0.72 (-0.39)
non-H Bond RMSZ: 0.30 (-0.01)
non-H Angle RMSZ: 0.54 (-0.01)
Mean B-factor: 8.68 (+0.83)
Rota. favored/outlier: 91.253% (+0.236%) / 2.600% (-0.119%)
Rama. favored/outlier (each conformer): 92.778% (+0.000%) / 1.032% (+0.080%) [A PRO 11 conformer E; A VAL 14 conformer B; A PHE 44 conformer A; A PHE 44 conformer D; A PRO 86 conformer E; A HIS 90 conformer C; A HIS 90 conformer F; A ARG 104 conformer B; B ASP 39 conformer C; B ASP 39 conformer E; B ASP 39 conformer F; B VAL 65 conformer E; B VAL 93 conformer F]
C-beta deviations: 0 (+0)
RSCC (each conformer of each residue, no waters): mean 0.955 (-0.000); 5 % of the copies are below 0.911 (-0.000); below 0.8: 0.00% (+0.00%); the lowest copies: [A LYS 35 conformer F 0.83; B CA 202 0.83; A LYS 35 conformer C 0.84; A GLU 62 conformer E 0.84; B GLU 92 conformer E 0.85; A LYS 35 conformer A 0.85; A GLU 62 conformer F 0.86; A LYS 35 conformer B 0.86]
Num. water: 352 (-1)
Bulk solvent: structured field (solvent_field); a model with the flat mask is not scored the same way
Without the field (the flat mask, the view of a validator): R-free 24.38% (-0.13%), R-work 19.84% (-0.31%)
Hard gate: PASS
Summary: 5.d3 was refined with the structured bulk-solvent model (solvent_field, ignore_waters option on; the worker did not describe what that option does) and, as a control, with water refinement under the standard model. The worker chose the solvent-field result because its R-free was 0.07% lower and its R-free/R-work gap narrower, which clears the worker's 0.05% threshold. The worker then removed one water with occupancy below 0.02 and ran no refinement afterwards, so this step otherwise changed only the bulk-solvent model and atomic parameters, not the atoms in the model. Under the flat bulk-solvent mask that a validator would use, the R-free improvement is about half as large as with the structured solvent model.
Verdict: ACCEPTED (R-free 23.67 % vs 23.74 % control)
