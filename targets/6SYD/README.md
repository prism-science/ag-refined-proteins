# 6SYD — Crystal structure of the lysozyme in presence of bromophenol blue at pH 5.5

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.2016 on the deposited free set (0.1831 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.2305 with the same scorer, and the deposited model as scored (S0000) 0.2136. **The vault was read on 2026-12-03 at this model** (the operator's read; 900 held-out work reflections): R-vault 0.2324 → 0.1978 from S0001 to S1203, against R-free 0.2312 → 0.1834 in the same read.

| | |
|---|---|
| Resolution | 1.1 Å |
| Space group | P 43 21 2 |
| Data | amplitudes (FP,SIGFP); 46 762 reflections in the working files, 44 425 work and 2 337 free |
| Free set | the deposition's own flags, inherited unchanged (5.00 %); select / report halves 1 169 / 1 168 |
| Vault | 900 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | PHENIX |
| Released by the PDB | 2020-09-09 |
| Primary citation | Lysozyme crystals dyed with bromophenol blue: where has the dye gone? (Acta Crystallogr D Struct Biol 2020), DOI 10.1107/S2059798320008803 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 3 of the campaign of 2026-12-01, model 2.d; parent S0001 (the re-refined deposited model), through a six-copy build |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.2136 | 0.2305 | **0.2016** |
| R-free with the structured solvent field |  |  | 0.1831 |
| R-vault (read 2026-12-03) |  | 0.2324 | 0.1978 |
| R-work | 0.2147 | 0.2081 | 0.1673 |
| Gap R-free − R-work | -0.0011 | 0.0224 | 0.0343 |
| Clashscore | 3.0 | 21.5 | 0.9 |
| Rotamer outliers | 0.00 % | 0.94 % | 0.16 % |
| Ramachandran outliers / favoured | 0.0 % / 99.2 % | 0.0 % / 98.5 % | 0.3 % / 93.3 % |
| Bond RMSZ / angle RMSZ |  | 0.59 / 0.74 | 0.26 / 0.54 |
| MolProbity score | 1.09 | 1.83 | 1.22 |
| wE |  | 1152 | 182 |
| RSCC, mean / share below 0.8 |  | 0.939 / 2.92 % | 0.957 / 0.13 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 2 159 (970) | 2 185 (970) | 12 032 (5 635) |
| Waters, occupancy sum | 155, 154 | 181, 147 | 366, 138 |
| ANISOU records | 1 034 | 1 034 | 6 027 |

The entry's own header reports R-free 0.2324 and R-work 0.2067 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours. The gains came from the ensemble, four chloride sites that the deposited model
does not have, three poses of the ligand LYE 202 (bromophenol blue), and tighter restraint weights. The ligand is one copy
at the occupancy 0.595 in the deposited model. Here it has six copies (altlocs A to F), each at the occupancy 0.17: copies A, D
and E are in the pose of the deposited model, copy C is 1.8 Å from them, and copies F and B are two more poses, each placed with
a bromine on a difference peak of 16 to 18 σ. After the run, 4 water copies with an occupancy below 0.05 were removed with no
refinement.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 900 held-out work reflections that no refinement and no decision used): R-vault 0.2324 → 0.1978 (-0.0346) from S0001 to S1203, against R-free 0.2312 → 0.1834 (-0.0478) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0343, against 0.0224 for the re-refined model.
- The deposited model has R-free 0.2136 below its R-work 0.2147 on these flags: it was refined against its free reflections. S0001 (0.2305 here) is the fair start.
- The occupancies of the six ligand copies are held at the conformer share (1/6 each, bromines too) and are not refined: their sum is 1.0 against 0.595 in the deposited model, and the weight of each pose (4 : 1 : 1) comes from the six-conformer layout, not from a fit. The B-factors of the copies take up the difference (mean 15 to 24 for A, D, E; 29 for C; 32 for F; 51 for B).
- A difference peak of 9 σ stays at the bromine of the third ligand pose (copy B), and copy F has an RSCC of 0.82, among the lowest of the model.
- The species of the four added ions is the decision of the run from the neighbours and from tests against a control.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/6SYD_S1203.pdb` | the released model, PDB |
| `model/6SYD_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/6SYD_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/6SYD_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/6SYD_data.mtz`, `6SYD_flags.mtz`, `6SYD_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/6SYD.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/6SYD/model/6SYD_S1203.pdb --auto targets/6SYD/maps/6SYD_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/6SYD/model/6SYD_S1203.pdb targets/6SYD/data/6SYD_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
