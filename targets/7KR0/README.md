# 7KR0 — Crystal structure of SARS-CoV-2 NSP3 macrodomain (C2 crystal form, 100 K)

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.0703 on the deposited free set (0.0690 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.1087 with the same scorer, and the deposited model as scored (S0000) 0.1175. **The vault was read on 2026-12-03 at this model** (the operator's read; 3 400 held-out work reflections): R-vault 0.1049 → 0.0688 from S0001 to S1203, against R-free 0.1084 → 0.0698 in the same read.

| | |
|---|---|
| Resolution | 0.77 Å |
| Space group | C 1 2 1 |
| Data | amplitudes (FP,SIGFP); 174 924 reflections in the working files, 166 212 work and 8 712 free |
| Free set | the deposition's own flags, inherited unchanged (4.98 %); select / report halves 4 356 / 4 356 |
| Vault | 3 400 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | PHENIX |
| Released by the PDB | 2020-12-09 |
| Primary citation | Fragment binding to the Nsp3 macrodomain of SARS-CoV-2 identified through crystallographic screening and computational docking. (Sci Adv 2021), DOI 10.1126/sciadv.abf8711 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 10 of the campaign of 2026-11-21, model 5.b; parent S0144 (the release of 2026-11-05) |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.1175 | 0.1087 | **0.0703** |
| R-free with the structured solvent field |  |  | 0.0690 |
| R-vault (read 2026-12-03) |  | 0.1049 | 0.0688 |
| R-work | 0.1104 | 0.0995 | 0.0514 |
| Gap R-free − R-work | 0.0071 | 0.0092 | 0.0189 |
| Clashscore | 4.3 | 5.3 | 0.4 |
| Rotamer outliers | 0.89 % | 1.33 % | 0.24 % |
| Ramachandran outliers / favoured | 0.0 % / 99.4 % | 0.0 % / 98.7 % | 0.0 % / 97.3 % |
| Bond RMSZ / angle RMSZ |  | 0.40 / 0.66 | 0.38 / 0.71 |
| MolProbity score | 1.21 | 1.38 | 0.77 |
| wE |  | 751 | 139 |
| RSCC, mean / share below 0.8 |  | 0.976 / 0.76 % | 0.988 / 0.00 % |
| Conformers | 1 (altlocs ABCD on some residues) | 1 (altlocs ABCD on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 4 300 (1 990) | 4 391 (1 990) | 17 539 (7 722) |
| Waters, occupancy sum | 316, 309 | 407, 298 | 2 125, 441 |
| ANISOU records | 2 310 | 2 269 | 9 755 |

The entry's own header reports R-free 0.1172 and R-work 0.1099 on its own flags.

## What the model is

Six complete conformers of the protein (altlocs A to F) with anisotropic ADPs, riding hydrogens, one water copy for each
conformer and a structured solvent field in place of the flat bulk-solvent mask. It starts from S0144 and went through ten
runs of the harness. The gains over S0144 came from the clash weight (240) with tighter restraint weights, the solvent field,
water picks with a hydrogen-bond partner, and repairs of single conformers.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 3 400 held-out work reflections that no refinement and no decision used): R-vault 0.1049 → 0.0688 (-0.0361) from S0001 to S1203, against R-free 0.1084 → 0.0698 (-0.0386) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0189, against 0.0092 for the re-refined model.
- Looser restraints do not help: the loosest setting tested gives 0.0010 of R-free and makes wE and the clash count two times larger. Beyond 0.9 Å the model fits to within the measurement error of the data.
- PDB 44PS, the reference model of these data, scored R-free 0.0657 on the same free set with the scorer of the earlier campaign.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/7KR0_S1203.pdb` | the released model, PDB |
| `model/7KR0_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/7KR0_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/7KR0_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/7KR0_data.mtz`, `7KR0_flags.mtz`, `7KR0_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/7KR0.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/7KR0/model/7KR0_S1203.pdb --auto targets/7KR0/maps/7KR0_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/7KR0/model/7KR0_S1203.pdb targets/7KR0/data/7KR0_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
