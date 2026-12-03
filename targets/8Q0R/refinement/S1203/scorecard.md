Values in brackets are relative to 4.a8

ID: 5.a
Parent ID: 4.a8
Description: refine_residues on chain A residues 48-53 with wc 5 and other settings default, repeating accepted step 3.b on the line model to lower wE locally.
Worker / tool: refinement
R-free: 24.69% (+0.01%)
R-work: 18.88% (-0.02%)
Gap: 5.81% (+0.03%)
wE (per-conformation mean): 264.91 (+0.82)
Clashscore: 0.10 (+0.00)
non-H Bond RMSZ: 0.42 (+0.00)
non-H Angle RMSZ: 0.65 (-0.00)
Mean B-factor: 32.50 (+0.00)
Rota. favored/outlier: 90.447% (-0.203%) / 3.049% (+0.000%)
Rama. favored/outlier (each conformer): 91.844% (+0.000%) / 1.064% (-0.177%) [A GLU 48 conformer A; A GLU 48 conformer B; B ASN 49 conformer A; B ASN 49 conformer B; B ASN 49 conformer C; B PHE 52 conformer B]
C-beta deviations: 0 (+0)
RSCC (each conformer of each residue, no waters): mean 0.916 (+0.000); 5 % of the copies are below 0.607 (+0.000); below 0.8: 7.59% (+0.00%) [B ASN 49 conformer B 0.33; B ASN 49 conformer C 0.33; B ASN 49 conformer A 0.34; A ASN 49 conformer A 0.43; B GLU 50 conformer A 0.43; A ASN 49 conformer B 0.43; B GLU 50 conformer C 0.44; B GLU 50 conformer B 0.45; A ASN 49 conformer C 0.45; B GLU 54 conformer B 0.48; B GLU 54 conformer A 0.49; A GLU 50 conformer A 0.49]; the lowest copies: [B ASN 49 conformer B 0.33; B ASN 49 conformer C 0.33; B ASN 49 conformer A 0.34; A ASN 49 conformer A 0.43; B GLU 50 conformer A 0.43; A ASN 49 conformer B 0.43; B GLU 50 conformer C 0.44; B GLU 50 conformer B 0.45]
Num. water: 365 (+0)
Hard gate: PASS
Summary: Chain A residues 48-53 were refined locally on 4.a8 (refine_residues, weight 5, other settings default) to repeat the wE reduction that step 3.b achieved on 2.a. It did not repeat: wE rose, R-free and the gap rose slightly, and local fit got worse, with RSCC falling at Asn49 through Arg53 and higher RMSZ at Glu48 and Asn49, so the step did not meet its stated goal. The only gains were one fewer Ramachandran outlier and a small RSCC rise at Glu48. Flag: the worker says Arg53 got worse in bond, angle and planarity RMSZ, but the residue memory shows Arg53 improved on all three (and Glu50's angle RMSZ also improved); Arg53's only loss was RSCC.
Verdict: ACCEPTED (Rama outliers 1.24 to 1.06 %)

Residue memory - Rejected A-Glu48 5.a:
  metric                                    5.a  stored (A48#3)  improved?
  mean B                                  58.42           58.42  no
  bond RMSZ (worst conformer)             0.368           0.232  no
  angle RMSZ (worst conformer)            0.604           0.565  no
  planarity RMSZ (worst conformer)        0.195           0.080  no
  RSCC (whole residue)                    0.581           0.570  yes

Residue memory - Rejected A-Asn49 5.a:
  metric                                    5.a  stored (0.a)  improved?
  mean B                                  90.87         90.87  no
  bond RMSZ (worst conformer)             0.537         0.248  no
  angle RMSZ (worst conformer)            0.915         0.668  no
  planarity RMSZ (worst conformer)        0.246         0.086  no
  RSCC (whole residue)                    0.285         0.288  no

Residue memory - Rejected A-Glu50 5.a:
  metric                                    5.a  stored (A50#1)  improved?
  mean B                                  84.58           84.58  no
  bond RMSZ (worst conformer)             0.545           0.367  no
  angle RMSZ (worst conformer)            0.759           0.773  yes
  planarity RMSZ (worst conformer)        0.170           0.116  no
  RSCC (whole residue)                    0.349           0.397  no

Residue memory - Rejected A-Gly51 5.a:
  metric                                    5.a  stored (0.a)  improved?
  mean B                                  83.63         83.63  no
  bond RMSZ (worst conformer)             0.263         0.303  yes
  angle RMSZ (worst conformer)            0.554         0.885  yes
  planarity RMSZ (worst conformer)        0.187         0.072  no
  RSCC (whole residue)                    0.334         0.351  no

Residue memory - Rejected A-Phe52 5.a:
  metric                                    5.a  stored (A52#3)  improved?
  mean B                                 100.78          100.78  no
  bond RMSZ (worst conformer)             0.258           0.267  yes
  angle RMSZ (worst conformer)            0.646           0.633  no
  planarity RMSZ (worst conformer)        0.191           0.205  yes
  RSCC (whole residue)                    0.289           0.291  no

Residue memory - Rejected A-Arg53 5.a:
  metric                                    5.a  stored (A53#1)  improved?
  mean B                                  85.99           85.99  no
  bond RMSZ (worst conformer)             0.384           0.421  yes
  angle RMSZ (worst conformer)            0.682           0.909  yes
  planarity RMSZ (worst conformer)        0.102           0.131  yes
  RSCC (whole residue)                    0.351           0.374  no
