# MAC1BMC2 — SARS-CoV-2 Nsp3 macrodomain (Mac1), from merged room-temperature data and the sequence

> In development. Built and refined without the deposited structure: the inputs were the sequence and the merged data
> of one dataset. The deposited model of the protein (7KQO) was compared only at the end. The refinement followed the
> procedure of the other targets (Passmore et al. 2026; see the [citation](../../README.md#citation)).

**Status: final model of this line, confirmed by the vault.** The released model is a six-conformer ensemble with an
R-free of 0.1048 on the free set of these data and an R-vault of 0.1071 on 2 000 reflections that no step used
(0.1796 for the re-refined start: the vault confirms the gain, −0.0725 against −0.0620 in R-free). Its blind starting model (S0000) scores 0.1659 and the same model after the common recipe (S0001) 0.1668. The deposited 7KQO,
placed in this cell and refined the same way on these data, scores 0.1144.

| | |
|---|---|
| Protein | SARS-CoV-2 non-structural protein 3, macrodomain 1 (Mac1); two chains in the asymmetric unit |
| Data | merged intensities (IMEAN,SIGIMEAN), room temperature, CHESS, 2025-11-05; dataset `MAC1BMC2` of [prism-science/diffuse-processing-mac1-east-west](https://github.com/prism-science/diffuse-processing-mac1-east-west) (MIT); 120 759 reflections in the working files, 114 640 work and 6 119 free |
| Resolution | 1.10 Å |
| Space group, cell | P 43; 88.434 88.434 39.957 Å |
| Free set | one free set chosen once for the four datasets of the data repository (5.07 %), inherited unchanged; select / report halves 3 060 / 3 059 |
| Vault | 2 000 work reflections removed from every working file at preprocessing and sealed; read by the operator on 2026-11-29 at S0019 and at the baseline S0001 |
| Start | the sequence: Boltz-2 prediction without an MSA, placed by Phaser in the cell of the ALS 2025-10-15 dataset (TFZ 112), rebuilt in the density by ModelCraft with the sequence (335 of 338 residues), then refined as one model on these data |
| Harness | prism-science/agentic-refinement, branch `manzuoni/autostruct-sampleworks-source` with local changes as deployed on the pod (2026-11-22 to 2026-11-25); the vault-read fix of 2026-11-29 is on branch `manzuoni/laya-advisor` |
| Run | handle Ta67568, line `Ta67568_b2o_rev_mask_w256`, step S0019, 2026-11-25 12:16:37 UTC |
| Phenix | 2.1-6048 |
| Gate | ΔR-free ≤ −2σ against the control (σ = 0.00011 from three seeds), gap widened by at most 0.002, gap ≤ 0.0300 or not above the control's, clashscore ≤ 15, rotamer outliers ≤ 1.5 % or not above the control's; the model checks of `docs/METHOD.md` |

## The three models on the same flags

All three are scored by the harness gate: a fresh cctbx fmodel on the working data with every reflection, no outlier
rejection. S0000 is the blind starting model as scored at preprocessing (not a deposited model: no deposited model of
these data exists); S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the
median), the baseline; the release is the model in force. Geometry from phenix.clashscore (hydrogens kept), rotalyze
and ramalyze; the MolProbity score from those three.

| | Blind start as scored (S0000) | Re-refined (S0001) | This release (S0019) |
|---|---|---|---|
| R-free | 0.1659 | 0.1668 | **0.1048** |
| R-work | 0.1619 | 0.1629 | 0.0773 |
| Gap R-free − R-work | 0.0040 | 0.0039 | 0.0275 |
| R-free on the select / report halves | 0.1657 / 0.1661 | 0.1685 / 0.1651 | 0.1033 / 0.1063 |
| R-vault (2 000 reflections no step used) | | 0.1796 | **0.1071** |
| Clashscore (phenix.clashscore, hydrogens kept) | 3.7 | 3.4 | 0.2 |
| Rotamer outliers | 0.36 % | 0.36 % | 1.78 % |
| Ramachandran outliers / favoured | 0.0 % / 100 % | 0.0 % / 100 % | 0.30 % / 93.4 % |
| Bond RMSD / angle RMSD | 0.006 Å / 0.79° | 0.008 Å / 0.90° | 0.010 Å / 1.08° |
| MolProbity score | 1.16 | 1.13 | 1.20 |
| Holton wE | 103 | 114 | 98 (whole model, hydrogens kept); 62 to 84 for each conformer |
| Conformers | 1 | 1 | 6, altlocs ABCDEF |
| Atoms (of which H) | 2 831 (0) | 2 828 (0) | 31 970 (14 916) |
| Waters, occupancy sum | 302, 252 | 299, 170 | 2 191, 381 |
| ANISOU records | 0 | 0 | 14 863 |

The start-independent re-score of the release (a fresh scale search, `validation/rescore.out`) gives R-work 0.0720 and
R-free 0.1014.

## The vault and the deposited structure

**The vault (2026-11-29).** R-vault 0.1071 against R-free 0.1048: +0.0022, inside the sampling noise of 2 000
reflections (about R / √n: 0.0024 for the vault, 0.0013 for the free set). The choices of the run, made against R-free,
did not fit the free set. The baseline (S0001, read at 05:18 UTC): R-vault 0.1796 against R-free 0.1668, +0.0128;
from S0001 to S0019 R-vault falls 0.0725 and R-free 0.0620. The re-refined start reads higher on the vault than on the
free set, and the release reads alike on both: the pattern of 8C5N (+0.0186 at S0001, +0.0087 at its release). One
possible part of the baseline's excess: the free set picked the start among eight and steered the steps before the
harness, and the vault did not. `refinement/FINAL_S0019.json` and `FINAL_S0001.json` are the records. (The first read
of S0001 failed in the start-independent re-score before any output; the harness now keeps the vault score when that
re-score fails, and S0001's record says that it failed again.)

**The deposited 7KQO (`comparison/`).** Fetched only after the vault read. Superposed on the first conformers of the
aligned residues: CA RMSD 0.369 Å (chain A, 166 residues) and 0.337 Å (chain B, 169). For each residue, the closest of
the six conformers to the deposited first conformer: median 0.220 and 0.204 Å; within 0.5 Å for 149 of 166 and 149 of
169 residues. The largest differences are surface side chains (Lys76 4.6 Å, Arg141 3.9 Å, Lys102, Gln107). At the
residues the depositors split into alternate conformations, the six conformers spread more (0.63 against 0.40 Å; the
chance that a split residue spreads more than one that is not: 0.77 and 0.69). 7KQO placed in this cell and refined
with the same recipe on these data (8 macro-cycles, sites and ADP): R-work 0.1073, R-free 0.1144. 7KQO was built against
other data (100 K): a reference, not a contest.

## What the model is

Six complete conformers of both chains (altlocs A to F), each at occupancy 1/6, refined together with riding hydrogens,
anisotropic ADPs on the protein atoms, the bulk-solvent mask radii optimised, the clash term (Phenix's nonbonded weight)
at 512, and water occupancies held at the conformer share. Eight chain-end residues (A4, A5, A169, B1, B2, B3, B168,
B169) are one conformer; the side chain of A5 is truncated at CB (no density beyond it). The ensemble is the
deliverable; it is not merged into one model.

The model came from the blind start in 20 recorded steps (S0000 to S0019) on the lines `Ta67568`, `_b2o`, `_b2o_rev`,
`_b2o_rev_mask` and `_b2o_rev_mask_w256`: the six-conformer build from a Sampleworks ensemble of 12 members (S0002, a
build); conformer B to occupancy (S0003, S0009, S0018); the chain ends back to one conformer (S0005); the clash term at
128, then 256 (S0006, S0012; 512 refused at S0017 and adopted by the Referee); waters thinned to the conformers and held
(S0007); waters at 4σ on work-only difference maps (S0008); the mask (S0010); two rotamers under the tallest difference
peaks (S0011, S0013); the side-chain occupancies of the chain ends (S0014); 20 macro-cycles (S0015, S0019); the A5
truncation (S0016). `refinement/steps.md` lists every step with its verdict, `refinement/DECISIONS.md` and
`refinement/referee.txt` give the reasons, and `refinement/score_history.txt` is the hash-chained record the gate wrote.

## Review, 2026-12-03

Two reviewers read the release and its maps. Their requests ran as judged steps from S0019 on a fork of the run
(`Ta67568_b2o_rev_mask_w256_wat`, water occupancy floor 0.32 set before its first step), each against S0019 refined
the same way (three seeds, σ = 0.00011). Scorecard page with the ensemble in 3D: [Mac1 Ensemble Scorecard](https://claude.ai/artifact/QqoNkr5SyJ1fBpYLcy2Qd9)
(a claude.ai page; the owner shares access).

| Request | Steps | ΔR-free against the control | Gate |
|---|---|---|---|
| Waters: one water for each site, none below 0.32 (waters of one conformer removed) | S0020, S0021, S0022 | +0.0131 to +0.0156 | refused |
| Waters: remove those below 1.0σ or 0.5σ of 2mFo-DFc | S0024, S0025 | +0.0117, +0.0043 | refused |
| Waters: one water for each site, light sites raised to 0.32 | S0029 | +0.0091 | refused |
| A Lys31 (ends at CB since the start): side chain from chain B | S0028 | −0.0004 (−3.7σ) | refused: CD, CE and NZ in no density |
| A Lys31 to CG only | S0030 | −0.0003 (−3.2σ) | **accepted** |
| S0030 with 20 macro-cycles, as S0019 had from S0018 | S0033 | −0.0006 (−5.8σ); R-free 0.1047 against 0.1048 for S0019 | **accepted** |
| Conformers out of density set to the rotamer of the best conformer (30 residues of a scan; Leu A12, Asn A58, A59, A87), then the split of each residue refined | S0026, S0031; S0027, S0032 | within ±2.4σ | refused: no gain |
| Coot rotamer fit under difference peaks of 3.5σ or more | S0023 | no fit kept | — |

The light waters hold solvent density that the free set confirms: removing them, or raising them to 0.32, costs
R-free far beyond the noise. A water at 1/6 occupancy gives about 1/6 of a full peak, so a σ cutoff removes light waters
for their occupancy, not for their fit. The released model stays S0019. S0033 (S0030 finished with 20 cycles) is not released: the vault of this line
is read, and its gain over S0019 (0.0002) is below what 2 000 vault reflections can confirm (about 0.0024).

## Caveats

- **Blind, with one leak that cannot be removed.** No deposited Mac1 coordinates were used before the vault read. The
  predictor's weights were trained on a PDB that contains Mac1. A classical start (a pre-2020 homolog from another
  organism, Phaser, ModelCraft) reached the same single-model R-free and was carried as the control.
- **Two of the final checks fail narrowly.** The clashscore with hydrogens placed again is 5.13 for the whole model
  (0.2 with the model's hydrogens; 1.38 to 2.56 for each conformer); Gly B130 of conformer A is a Ramachandran outlier.
  Leu A169 is a rotamer outlier in all six conformers (chi1 169°, chi2 101°).
- **The gap is 0.0275** against 0.0039 for the re-refined start (the run's cap 0.030).
- **Waters.** 477 of the 2 191 water records have a map correlation below 0.8 (every protein residue is above 0.8; mean
  0.985).
- **Side chains the review found (2026-12-03, work-only maps of S0019).** A Lys31 ends at CB in every conformer, under
  a +5.9σ mFo-DFc peak 1.0 Å from CB (S0030 adds CG). Leu A12: conformers C, D and E at 1.6 to 1.8σ of 2mFo-DFc, with
  mFo-DFc of −3.6 to −4.4σ at their CD1 and CD2 (the ring-shaped negative feature of chain A). Lys A44: CG, CD and CE
  at −3.7 to −4.1σ in five conformers. 32 conformers sit out of density (side-chain mean below 1.0σ where another
  conformer of the residue is at 2.0σ or more), among them Asn A58 (C, E, F), Asn A59 (E) and Asn A87 (E).
- **A larger R-free fall is known but not taken.** A lever sweep from S0019 (2026-11-28, on a fork) found TLS (a group
  for each chain) at −25.5σ against the control (candidate R-free 0.1016); the gate refused it because more residues
  sit in difference density. It is not in this release.
- **The harness code is not a commit.** The run used the branch `manzuoni/autostruct-sampleworks-source` with local
  changes; the scripts that drove it (the autostruct lab) are not in a public repository.

## Files

| Path | Content |
|---|---|
| `model/MAC1BMC2_S0019.pdb` | the released model, PDB, as the gate wrote it |
| `model/MAC1BMC2_S0019.cif` | the same model as mmCIF (gemmi conversion) |
| `model/MAC1BMC2_S0001.pdb` | the blind start after the common recipe (S0001): the baseline of every comparison |
| `maps/MAC1BMC2_S0019_map_coeffs.mtz` | phenix.maps coefficients from the work reflections only: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/MAC1BMC2_data.mtz`, `_flags.mtz`, `_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv` | every step: the facts line, the full metrics, the scorecard row |
| `refinement/steps.md` | the step table |
| `refinement/S0019/`, `S0001/`, `S0000/` | the released step, the baseline and the start as scored: facts lines, change and score records |
| `refinement/FINAL_S0019.json`, `FINAL_S0001.json` | the vault reads of the release and of the baseline |
| `refinement/DECISIONS.md`, `referee.txt`, `heads.json` | the decisions of the run and of its Referee, and the branches |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters and the state of the run (noise floor, standing recipe, the sealed vault's checksums) |
| `validation/MAC1BMC2_*.{clashscore,rotalyze,ramalyze}.log` | phenix.clashscore (hydrogens kept), rotalyze and ramalyze of the release and of the baseline |
| `validation/Ta67568_b2o_rev_mask_w256_S0019/` | the full validation: model_vs_data, each conformer with the MolProbity tools, map correlation, reduce flips, wE |
| `validation/entry.json`, `*.out`, `MAC1BMC2_S0019.png` | the summary of the final measurements, their logs, a picture |
| `comparison/compare.json`, `compare.txt` | the comparison with the deposited 7KQO (fold, residues, conformer spread, content) |
| `comparison/7KQO_refined_on_our_data.STATUS`, `UNBLINDED.txt` | 7KQO refined on these data; when the blind phase ended |

## Reproduce

The harness steps, in the harness checkout on the pod (`docs/POD.md` there), from a run made by its preprocessing with
the blind start as the input model:

```
bash scripts/fork_run.sh /home/dev/runs/hr/Ta67568 /home/dev/runs/hr/Ta67568_b2o            # then the steps of refinement/steps.md
phenix.python tools/score_model.py trajectory --run /home/dev/runs/hr/Ta67568_b2o_rev_mask_w256
```

Each step's command line is in its `change.json` (`refinement/<step>/`) on the pod; `refinement/score_history.jsonl`
has the lever and the parent of every step.
