# 3AKQ — Crystal structure of xylanase from Trichoderma longibrachiatum

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.1143 on the deposited free set (0.1037 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.1810 with the same scorer, and the deposited model as scored (S0000) 0.1940. **The vault was read on 2026-12-03 at this model** (the operator's read; 2 000 held-out work reflections): R-vault 0.1842 → 0.1095 from S0001 to S1203, against R-free 0.1809 → 0.1032 in the same read.

| | |
|---|---|
| Resolution | 0.97 Å |
| Space group | P 21 21 21 |
| Data | amplitudes (FP,SIGFP); 114 534 reflections in the working files, 108 667 work and 5 867 free |
| Free set | the deposition's own flags, inherited unchanged (5.12 %); select / report halves 2 934 / 2 933 |
| Vault | 2 000 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | CNS |
| Released by the PDB | 2011-06-01 |
| Primary citation | Packing Space Expansion of Protein Crystallization Screening with Synthetic Zeolite as a Heteroepitaxic Nucleant (Cryst.Growth Des. 2011), DOI 10.1021/cg100987g |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 1 of the campaign of 2026-12-01, model 6.e9; parent S0001 (the re-refined deposited model), through a six-copy build |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.1940 | 0.1810 | **0.1143** |
| R-free with the structured solvent field |  |  | 0.1037 |
| R-vault (read 2026-12-03) |  | 0.1842 | 0.1095 |
| R-work | 0.1878 | 0.1749 | 0.1014 |
| Gap R-free − R-work | 0.0062 | 0.0061 | 0.0129 |
| Clashscore | 4.2 | 3.5 | 0.5 |
| Rotamer outliers | 0.00 % | 0.00 % | 0.75 % |
| Ramachandran outliers / favoured | 0.0 % / 97.3 % | 0.0 % / 98.9 % | 0.0 % / 95.9 % |
| Bond RMSZ / angle RMSZ |  | 0.31 / 0.55 | 0.30 / 0.63 |
| MolProbity score | 1.33 | 1.14 | 0.96 |
| wE |  | 818 | 453 |
| RSCC, mean / share below 0.8 |  | 0.957 / 0.51 % | 0.984 / 0.00 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 1 849 (0) | 1 794 (0) | 17 891 (8 100) |
| Waters, occupancy sum | 361, 361 | 306, 161 | 904, 248 |
| ANISOU records | 0 | 0 | 8 887 |

The entry's own header reports R-free 0.2040 and R-work 0.2000 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours: six copies of the re-refined model, then one run of the harness. The gains came
from the ensemble with anisotropic ADPs, the occupancies of four zinc ions and two chloride ions near His144, and three rounds
of water picking (peaks at 4.5, 3.5 and 3.0 σ with a hydrogen-bond partner, each round refined: 0.010 of R-free). After the
run, 16 water copies with an occupancy below 0.05 were removed with no refinement.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 2 000 held-out work reflections that no refinement and no decision used): R-vault 0.1842 → 0.1095 (-0.0747) from S0001 to S1203, against R-free 0.1809 → 0.1032 (-0.0777) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0129, against 0.0061 for the re-refined model.
- Difference peaks of 10 to 15 σ stay in the zinc and chloride cluster near His144; CL 196 is 2.06 Å from ZN 194, and its identity and occupancy are not certain.
- The best model with one conformer (anisotropic ADPs, the same recipe and solvent field) scores R-free 0.1427 with the field: a part of the gain over S0001 is the ADP model and the recipe, not the ensemble.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/3AKQ_S1203.pdb` | the released model, PDB |
| `model/3AKQ_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/3AKQ_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/3AKQ_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/3AKQ_data.mtz`, `3AKQ_flags.mtz`, `3AKQ_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/3AKQ.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/3AKQ/model/3AKQ_S1203.pdb --auto targets/3AKQ/maps/3AKQ_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/3AKQ/model/3AKQ_S1203.pdb targets/3AKQ/data/3AKQ_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
