# 9H7J — Human Transthyretin in Complex with 5-methyl-4-phenyl-1H-pyrazol-3-amine

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.2438 on the deposited free set (0.2367 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.2612 with the same scorer, and the deposited model as scored (S0000) 0.2514. **The vault was read on 2026-12-03 at this model** (the operator's read; 1 080 held-out work reflections): R-vault 0.2650 → 0.2542 from S0001 to S1203, against R-free 0.2584 → 0.2312 in the same read.

| | |
|---|---|
| Resolution | 1.3 Å |
| Space group | P 21 21 2 |
| Data | amplitudes (FP,SIGFP); 55 288 reflections in the working files, 52 433 work and 2 855 free |
| Free set | the deposition's own flags, inherited unchanged (5.16 %); select / report halves 1 428 / 1 427 |
| Vault | 1 080 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | REFMAC |
| Released by the PDB | 2025-03-12 |
| Primary citation | Fragment-based drug discovery for transthyretin kinetic stabilisers using a novel capillary zone electrophoresis method. (Plos One 2025), DOI 10.1371/journal.pone.0323816 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 2 of the campaign of 2026-12-01, model 6.b4; parent S0001 (the re-refined deposited model), through a six-copy build |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.2514 | 0.2612 | **0.2438** |
| R-free with the structured solvent field |  |  | 0.2367 |
| R-vault (read 2026-12-03) |  | 0.2650 | 0.2542 |
| R-work | 0.2203 | 0.2295 | 0.1984 |
| Gap R-free − R-work | 0.0310 | 0.0317 | 0.0454 |
| Clashscore | 2.0 | 2.0 | 0.7 |
| Rotamer outliers | 0.69 % | 1.39 % | 2.60 % |
| Ramachandran outliers / favoured | 0.0 % / 97.6 % | 0.0 % / 97.7 % | 1.0 % / 92.8 % |
| Bond RMSZ / angle RMSZ |  | 0.36 / 0.55 | 0.30 / 0.54 |
| MolProbity score | 1.05 | 1.15 | 1.50 |
| wE |  | 1502 | 1302 |
| RSCC, mean / share below 0.8 |  | 0.937 / 0.00 % | 0.955 / 0.00 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 1 623 (0) | 1 718 (0) | 18 515 (8 838) |
| Waters, occupancy sum | 42, 42 | 137, 101 | 351, 88 |
| ANISOU records | 1 623 | 1 622 | 0 |

The entry's own header reports R-free 0.2602 and R-work 0.2253 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), one isotropic B-factor for each atom (the anisotropic ADPs of the deposited
model were worse with six conformers), riding hydrogens, a structured solvent field. The model was built from the deposited
model in 48 hours. The gains came from the ensemble, water picks at 3.5 and 3.0 σ and the occupancy of one calcium ion.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 1 080 held-out work reflections that no refinement and no decision used): R-vault 0.2650 → 0.2542 (-0.0108) from S0001 to S1203, against R-free 0.2584 → 0.2312 (-0.0272) in the same read. The gain on the vault is less than half of the gain on the free set.
- The gap between R-free and R-work is 0.0454, against 0.0317 for the re-refined model.
- The intensity statistics of the data are not normal (L-test Z 5.0) and the space group has no twin law: an R-free near 0.23 is probably the floor of these data.
- The ligand L01 sits on a two-fold axis at the occupancy 0.5, which keeps the weighted geometry energy high.
- The run after this one did not give a better model.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/9H7J_S1203.pdb` | the released model, PDB |
| `model/9H7J_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/9H7J_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/9H7J_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/9H7J_data.mtz`, `9H7J_flags.mtz`, `9H7J_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/9H7J.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/9H7J/model/9H7J_S1203.pdb --auto targets/9H7J/maps/9H7J_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/9H7J/model/9H7J_S1203.pdb targets/9H7J/data/9H7J_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
