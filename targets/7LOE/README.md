# 7LOE — T4 lysozyme mutant L99A in complex with 1-fluoranylnaphthalene

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.1430 on the deposited free set (0.1318 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.2042 with the same scorer, and the deposited model as scored (S0000) 0.2183. **The vault was read on 2026-12-03 at this model** (the operator's read; 1 960 held-out work reflections): R-vault 0.2029 → 0.1312 from S0001 to S1203, against R-free 0.2042 → 0.1334 in the same read.

| | |
|---|---|
| Resolution | 1.01 Å |
| Space group | P 32 2 1 |
| Data | intensities (IMEAN,SIGIMEAN); 100 967 reflections in the working files, 95 708 work and 5 259 free |
| Free set | the deposition's own flags, inherited unchanged (5.21 %); select / report halves 2 629 / 2 630 |
| Vault | 1 960 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | PHENIX |
| Released by the PDB | 2021-05-19 |
| Primary citation | Energy penalties enhance flexible receptor docking in a model cavity. (Proc.Natl.Acad.Sci.USA 2021), DOI 10.1073/pnas.2106195118 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 3 of the campaign of 2026-12-01, model 2.b3; parent S0001 (the re-refined deposited model), through a six-copy build |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.2183 | 0.2042 | **0.1430** |
| R-free with the structured solvent field |  |  | 0.1318 |
| R-vault (read 2026-12-03) |  | 0.2029 | 0.1312 |
| R-work | 0.2041 | 0.1885 | 0.1196 |
| Gap R-free − R-work | 0.0143 | 0.0157 | 0.0234 |
| Clashscore | 2.6 | 6.6 | 0.5 |
| Rotamer outliers | 1.46 % | 0.73 % | 1.10 % |
| Ramachandran outliers / favoured | 0.0 % / 99.4 % | 0.0 % / 99.4 % | 0.0 % / 97.0 % |
| Bond RMSZ / angle RMSZ |  | 0.30 / 0.52 | 0.34 / 0.58 |
| MolProbity score | 1.17 | 1.37 | 0.88 |
| wE |  | 336 | 144 |
| RSCC, mean / share below 0.8 |  | 0.956 / 0.00 % | 0.977 / 0.00 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 1 468 (0) | 1 560 (0) | 16 717 (8 024) |
| Waters, occupancy sum | 126, 125 | 218, 130 | 817, 240 |
| ANISOU records | 0 | 0 | 7 858 |

The entry's own header reports R-free 0.2188 and R-work 0.2038 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours. The gains came from the ensemble with anisotropic ADPs, a completed side chain of
Asn116, three rounds of water picking (0.014 of R-free), and local repairs of Leu66, Arg96 and the two small ligands. After
the run, 17 water copies with an occupancy below 0.05 were removed with no refinement.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 1 960 held-out work reflections that no refinement and no decision used): R-vault 0.2029 → 0.1312 (-0.0716) from S0001 to S1203, against R-free 0.2042 → 0.1334 (-0.0709) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0234, against 0.0157 for the re-refined model.
- Run 3 was stopped at the end of the 48 hours before it chose its final model: model 2.b3 was scored by the run and chosen afterwards; the models the run had accepted score within 0.0006 of it.
- 10 waters have a B-factor above 100; their removal raised R-free by 0.0006, so they are in the model.
- The best model with one conformer (anisotropic ADPs, the solvent field) scores R-free 0.1796 with the field.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/7LOE_S1203.pdb` | the released model, PDB |
| `model/7LOE_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/7LOE_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/7LOE_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/7LOE_data.mtz`, `7LOE_flags.mtz`, `7LOE_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/7LOE.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/7LOE/model/7LOE_S1203.pdb --auto targets/7LOE/maps/7LOE_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/7LOE/model/7LOE_S1203.pdb targets/7LOE/data/7LOE_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
