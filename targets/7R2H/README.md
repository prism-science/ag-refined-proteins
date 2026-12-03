# 7R2H — 0.79A resolution structure of DMSO bound Cyclophilin D

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a eight-conformer ensemble with an R-free of 0.0894 on the deposited free set. The re-refined deposited model (S0001) scores 0.1347 with the same scorer, and the deposited model as scored (S0000) 0.1551. **The vault was read on 2026-12-03 at this model** (the operator's read; 2 000 held-out work reflections): R-vault 0.1343 → 0.0910 from S0001 to S1203, against R-free 0.1350 → 0.0908 in the same read.

| | |
|---|---|
| Resolution | 0.79 Å |
| Space group | P 41 21 2 |
| Data | amplitudes (FP,SIGFP); 147 186 reflections in the working files, 139 648 work and 7 538 free |
| Free set | the deposition's own flags, inherited unchanged (5.12 %); select / report halves 3 769 / 3 769 |
| Vault | 2 000 work reflections (1 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | PHENIX |
| Released by the PDB | 2023-02-15 |
| Primary citation | Structure-based design of pyrazole derivatives targeting the human Cyclophilin D binding site (Int.J.Biol.Macromol. 2026), DOI 10.1016/j.ijbiomac.2026.151496 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 5 of the campaign of 2026-11-21, model 8.a; parent S0076 (the release of 2026-11-02) |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept). wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.1551 | 0.1347 | **0.0894** |
| R-vault (read 2026-12-03) |  | 0.1343 | 0.0910 |
| R-work | 0.1445 | 0.1231 | 0.0592 |
| Gap R-free − R-work | 0.0106 | 0.0116 | 0.0302 |
| Clashscore | 0.0 | 4.3 | 0.3 |
| Rotamer outliers | 0.00 % | 0.00 % | 1.02 % |
| Ramachandran outliers / favoured | 0.0 % / 96.3 % | 0.0 % / 96.4 % | 0.1 % / 95.2 % |
| Bond RMSZ / angle RMSZ |  | 0.37 / 0.64 | 0.43 / 0.70 |
| MolProbity score | 0.75 | 1.45 | 0.95 |
| wE |  | 638 | 183 |
| RSCC, mean / share below 0.8 |  | 0.978 / 0.00 % | 0.990 / 0.00 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 8, altlocs ABCDEFGH |
| Atoms (of which H) | 2 850 (1 253) | 2 975 (1 253) | 21 496 (9 880) |
| Waters, occupancy sum | 335, 334 | 460, 324 | 1 664, 554 |
| ANISOU records | 1 258 | 1 258 | 11 614 |

The entry's own header reports R-free 0.1549 and R-work 0.1434 on its own flags.

## What the model is

Eight complete conformers (altlocs A to H), anisotropic ADPs, riding hydrogens, the flat bulk-solvent mask. It starts from
S0076. The gains came from the clash weight (300), longer refinements (20 macro-cycles) and repairs of single residues.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 2 000 held-out work reflections that no refinement and no decision used): R-vault 0.1343 → 0.0910 (-0.0433) from S0001 to S1203, against R-free 0.1350 → 0.0908 (-0.0442) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0302, against 0.0116 for the re-refined model.
- A strong difference peak at Glu23/Lys25 that no ion or water explains stays in the map.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/7R2H_S1203.pdb` | the released model, PDB |
| `model/7R2H_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/7R2H_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/7R2H_S1203_map_coeffs.mtz` | map coefficients from the work reflections only: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/7R2H_data.mtz`, `7R2H_flags.mtz`, `7R2H_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/7R2H.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/7R2H/model/7R2H_S1203.pdb --auto targets/7R2H/maps/7R2H_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/7R2H/model/7R2H_S1203.pdb targets/7R2H/data/7R2H_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
