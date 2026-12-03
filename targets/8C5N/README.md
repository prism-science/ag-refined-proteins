# 8C5N — Sub-atomic resolution structure of the chitin-binding protein D (CbpD) from Pseudomonas aeruginosa

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.0874 on the deposited free set (0.0864 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.1288 with the same scorer, and the deposited model as scored (S0000) 0.1571. **The vault was read on 2026-12-03 at this model** (the operator's read; 2 000 held-out work reflections): R-vault 0.1471 → 0.0961 from S0001 to S1203, against R-free 0.1290 → 0.0861 in the same read.

| | |
|---|---|
| Resolution | 0.75 Å |
| Space group | P 1 21 1 |
| Data | intensities (IMEAN,SIGIMEAN); 195 643 reflections in the working files, 185 719 work and 9 924 free |
| Free set | the deposition's own flags, inherited unchanged (5.07 %); select / report halves 4 960 / 4 964 |
| Vault | 2 000 work reflections (1 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | SHELXL, PHENIX |
| Released by the PDB | 2023-06-28 |
| Primary citation | Immunization with lytic polysaccharide monooxygenase CbpD induces protective immunity against Pseudomonas aeruginosa pneumonia. (Proc.Natl.Acad.Sci.USA 2023), DOI 10.1073/pnas.2301538120 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 7 of the campaign of 2026-11-21, model 8.a; parent S0074 (the release of 2026-11-05) |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.1571 | 0.1288 | **0.0874** |
| R-free with the structured solvent field |  |  | 0.0864 |
| R-vault (read 2026-12-03) |  | 0.1471 | 0.0961 |
| R-work | 0.1480 | 0.1239 | 0.0596 |
| Gap R-free − R-work | 0.0092 | 0.0049 | 0.0278 |
| Clashscore | 7.0 | 4.8 | 0.4 |
| Rotamer outliers | 2.34 % | 1.75 % | 0.69 % |
| Ramachandran outliers / favoured | 0.0 % / 99.5 % | 0.0 % / 99.2 % | 0.0 % / 97.6 % |
| Bond RMSZ / angle RMSZ |  | 0.36 / 0.57 | 0.44 / 0.65 |
| MolProbity score | 1.67 | 1.44 | 0.73 |
| wE |  | 667 | 162 |
| RSCC, mean / share below 0.8 |  | 0.970 / 0.47 % | 0.988 / 0.00 % |
| Conformers | 1 (altlocs ABC on some residues) | 1 (altlocs ABC on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 2 433 (665) | 2 676 (665) | 19 030 (7 932) |
| Waters, occupancy sum | 161, 161 | 404, 253 | 2 631, 526 |
| ANISOU records | 1 768 | 1 763 | 11 096 |

The entry's own header reports R-free 0.1634 and R-work 0.1537 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. It starts from
S0074. The gains came from one water for each conformer in place of the shared waters, a side chain of Lys185 moved onto the
rotamer of a sibling conformer, and occupancies of 0.8 for parts with negative difference density (Ser210-Gly211 and the ends of
Lys97, Arg132, Glu155 and Arg173).

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 2 000 held-out work reflections that no refinement and no decision used): R-vault 0.1471 → 0.0961 (-0.0510) from S0001 to S1203, against R-free 0.1290 → 0.0861 (-0.0430) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0278, against 0.0049 for the re-refined model.
- 26 atoms have conformer occupancies that add to about 0.8: the disordered parts named above. It is a decision of the run, tested against a control.
- 168 water copies have an occupancy between 0.02 and 0.05.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/8C5N_S1203.pdb` | the released model, PDB |
| `model/8C5N_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/8C5N_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/8C5N_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/8C5N_data.mtz`, `8C5N_flags.mtz`, `8C5N_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/8C5N.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/8C5N/model/8C5N_S1203.pdb --auto targets/8C5N/maps/8C5N_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/8C5N/model/8C5N_S1203.pdb targets/8C5N/data/8C5N_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
