Values in brackets are relative to 5.a5

ID: 6.e9
Parent ID: 6.e8
Description: Solvent field on the hygiene model with ignore_waters true, at the line settings, to compare with a plain refine_waters of the same model.
Worker / tool: solvent
R-free: 10.37% (-1.08%)
R-work: 8.89% (-1.21%)
Gap: 1.48% (+0.13%)
wE (per-conformation mean): 453.13 (+28.78)
Clashscore: 0.53 (+0.06)
non-H Bond RMSZ: 0.30 (+0.01)
non-H Angle RMSZ: 0.63 (+0.01)
Mean B-factor: 8.76 (-0.73)
Rota. favored/outlier: 95.269% (-0.430%) / 0.753% (+0.000%)
Rama. favored/outlier (each conformer): 95.900% (-0.535%) / 0.000% (-0.178%)
C-beta deviations: 0 (+0)
RSCC (each conformer of each residue, no waters): mean 0.984 (+0.002); 5 % of the copies are below 0.966 (+0.007); below 0.8: 0.00% (+0.00%); the lowest copies: [A CL 196 0.91; A ARG 122 conformer A 0.92; A ASN 69 conformer A 0.93; A ASN 69 conformer F 0.93; A ASN 69 conformer D 0.93; A ARG 122 conformer E 0.93; A GLN 161 conformer E 0.93; A ARG 122 conformer C 0.93]
Num. water: 920 (+270)
Bulk solvent: structured field (solvent_field); a model with the flat mask is not scored the same way
Without the field (the flat mask, the view of a validator): R-free 11.43% (-1.18%), R-work 10.14% (-1.32%)
Hard gate: PASS
Summary: Starting from 5.a5, waters were added over three rounds of difference-map peak picking at 4.5, 3.5 and 3.0 sigma. Each round kept only peaks with a hydrogen-bond partner and was followed by refinement at the line settings. Next, 33 near-zero-occupancy waters were removed, which left 920 waters (+270 net). The model was then refined with a structured bulk-solvent model that ignores the explicit waters. In a control on the same model, plain water refinement gave R-free 10.43% against 10.37% here, so the solvent model's benefit is within noise. Most of the R-free drop comes from the added waters, and it largely holds with the flat mask (11.43%). The costs are that the R-work/R-free gap widened by about 0.18% over the ladder (about 0.11% of that in this final step), wE rose, and rotamer and Ramachandran favoured fractions fell. The 3.0 sigma round went close to the noise level, so some of the added waters may be weakly supported.
Verdict: ACCEPTED (R-free -1.03% vs control 6.d2)
